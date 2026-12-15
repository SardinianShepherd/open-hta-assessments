"""Validate public assessment files and regenerate the catalogues without network access."""
from collections import Counter
from datetime import date
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit
import argparse
import json
import re

import inconsistencies
from check_rationales import validate

ROOT = Path(__file__).resolve().parents[1]
PAGES = {"decision": "Decision", "reasons": "Reasons",
         "amendment": "Amendment", "amendment_reasons": "Amendment reasons",
         "suspension": "Partial suspension", "suspension_reasons": "Suspension reasons"}


def source_label(key):
    if key in PAGES:
        return PAGES[key]
    match = re.fullmatch(r"amendment(\d+)(_reasons)?", key)
    if match:
        return f"Amendment {match[1]}" + (" reasons" if match[2] else "")
    return None


def require(ok, message):
    if not ok:
        raise ValueError(message)


def walk(node):
    if isinstance(node, dict):
        yield node
        for child in node.values():
            yield from walk(child)
    elif isinstance(node, list):
        for child in node:
            yield from walk(child)


def pointer(doc, path):
    require(path.startswith("/"), "invalid JSON Pointer")
    current = doc
    for part in path[1:].split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        current = current[int(part)] if isinstance(current, list) else current[part]
    return current


def check(doc):
    """Check the public format. This cannot validate the meaning of a source."""
    groups = doc["patient_groups"]
    assessment = doc["assessment"]
    require(doc["record_id"] == "DE-GBA-" + assessment["procedure"], "procedure ID mismatch")
    require(assessment["jurisdiction"] == "DE", "this validator covers Germany")
    review = doc["publication_check"]
    approved_on = review.get("publication_approved_on")
    if doc["review_status"] == "approved_for_publication":
        require(isinstance(approved_on, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", approved_on),
                "publication approval date required")
        require(date.fromisoformat(approved_on) >= date.fromisoformat(doc["checked_on"]),
                "publication approval predates the extraction check")
    else:
        require(doc["review_status"] == "draft_pending_human_verification" and approved_on is None,
                "unexpected pilot status or approval date")
    require(review["released"] is False and review["human_source_verification"] == "pending",
            "publication approval alone cannot establish source verification")
    require(doc["reimbursement"]["status"] is None, "coverage was not evaluated")
    for key in ("procedure", "decision", "reasons"):
        source = doc["sources"][key]
        u = urlsplit(source["url"])
        require(u.scheme == "https" and u.hostname == "www.g-ba.de", "unexpected agency URL")
        require(re.fullmatch("[a-f0-9]{64}", source["sha256"]), "invalid source digest")
    for obj in walk(doc):
        for ref in obj.get("references") or []:
            pages = ref["pdf_pages"]
            key = ref["source"]
            require(source_label(key) and pages and all(1 <= p <= doc["sources"][key]["pages"] for p in pages),
                    "invalid G-BA page reference")
    trials = {trial["trial_id"]: trial for trial in doc["trials"]}
    require(len(trials) == len(doc["trials"]), "duplicate trial ID")
    for trial in trials.values():
        if trial["evidence_status"] == "excluded":
            require(not any(trial.get(k) for k in ("results", "safety", "patient_reported_outcomes",
                                                    "comparative_effect")), "result from excluded study")
    group_ids = {group["group_id"] for group in groups}
    require(groups and len(group_ids) == len(groups), "missing or duplicate patient group")
    for group in groups:
        require(set(group["lead_trial_ids"]) <= set(group["trial_ids"]) <= set(trials),
                "invalid study link")
        require(all(trials[t]["evidence_status"] != "excluded" for t in group["lead_trial_ids"]),
                "excluded lead study")
        conclusion = group["hta_conclusion"]
        require(conclusion["rating_de"] and conclusion["references"], "untraceable finding")
        if len(groups) == 1:
            require(doc["summary"]["added_benefit"] == conclusion["extent"]
                    and doc["summary"]["certainty"] == conclusion["certainty_grade"],
                    "summary disagrees with patient group")
    for row in doc["economic_evidence"]:
        require(row["group_id"] in group_ids and row["currency"] == "EUR", "cost scope")
        for amount in walk([row["intervention"], row["comparator_cost"]]):
            if amount.get("low") is not None and amount.get("high") is not None:
                require(0 <= amount["low"] <= amount["high"], "invalid cost range")
    notes = doc["source_inconsistencies"]
    require(len({note["id"] for note in notes}) == len(notes), "duplicate source note")
    for note in notes:
        require(note["status"] in ("documented", "verified_against_source", "open"), "note status")
        require(note["references"] and note["note"], "untraceable note")
        if note["status"] != "open":
            require(note["handling"] and note["field_paths"], "missing editorial choice")
        for path in note["field_paths"]:
            pointer(doc, path)
    pending = [n for n in notes if n["status"] == "open"]
    require(review["review_flags"] == pending and len(pending) == doc["summary"]["review_flags"]
            and len(notes) == doc["summary"]["source_inconsistencies"], "review count mismatch")
    if ("inconsistency_policy" in doc or "extraction_errors" in doc or "held_fields" in review
            or any("level" in n or "origin" in n for n in notes)):
        inconsistencies.validate(doc)
    return validate(doc)


def source_links(doc, note):
    for ref in note["references"]:
        source = ref["source"]
        for page in ref["pdf_pages"]:
            url = doc["sources"][source]["url"]
            yield f"[{source_label(source)} p. {page}]({url}#page={page})"
    if "confirmation_source" in note:
        url = note["confirmation_source"]["url"]
        yield f"[Confirmation]({url}#page={note['confirmation_pdf_page']})"


def directory(entries):
    """Derive the human-readable directory from the exact files in the JSON index."""
    def cell(value):
        return " ".join(value.split()).replace("|", r"\|").replace("[", r"\[").replace("]", r"\]")

    years = sorted({e["decision_date"][:4] for e in entries}, reverse=True)
    links = " · ".join(f"[{y}](#year-{y})" for y in years)
    lines = ["# German assessments by decision year", "",
             "[Overview](../README.md) · [JSON index](../data/index.json) · "
             "[Source notes](source-inconsistencies.md)", "", links, "",
             "Open a medicine for its JSON or a date for the official G-BA decision. "
             "Group counts refer to populations within that procedure. Historical records may "
             "have been replaced. Check the source notes and follow-up decisions before analysis.", ""]
    for year in years:
        items = [e for e in entries if e["decision_date"].startswith(year)]
        items.sort(key=lambda e: (e["product"].casefold(), e["decision_date"], e["record_id"]))
        lines.extend([f"## Year {year}", "", f"{len(items)} procedures · "
                      f"{sum(len(e['groups']) for e in items)} patient groups", "",
                      "| Medicine and JSON | G-BA decision | Population | Groups | Notes |",
                      "| --- | --- | --- | ---: | --- |"])
        for e in items:
            flags = []
            if e["historical_only"]:
                flags.append("Historical")
            if e.get("warning_ids"):
                flags.append(f"L3 warnings ({len(e['warning_ids'])})")
            elif e["source_inconsistencies"]:
                flags.append(f"Source notes ({e['source_inconsistencies']})")
            lines.append(f"| [{cell(e['product'])}](../{e['path']}) | "
                         f"[{e['decision_date']}]({e['decision_url']}) | {cell(e['indication'])} | "
                         f"{len(e['groups'])} | {' · '.join(flags) or '—'} |")
        lines.append("")
    return "\n".join(lines)


def catalogs():
    catalog, entries, seen = [], [], set()
    paragraphs = 0
    for path in sorted((ROOT / "data").glob("*/assessments/*.json")):
        payload = path.read_bytes()
        doc = json.loads(payload)
        record = doc["record_id"]
        require(record not in seen and path.stem.startswith(record + "-"), "record ID mismatch")
        seen.add(record)
        try:
            paragraphs += check(doc)
        except (KeyError, TypeError, ValueError, IndexError) as exc:
            raise ValueError(f"{path.name} — {exc}") from exc
        require(doc["review_status"] == "approved_for_publication" and not doc["publication_check"]["review_flags"],
                f"Cannot index an unapproved or held record: {record}")
        require(doc["schema_version"] == "0.3-gba-pilot" or
                (doc["schema_version"] == "0.4-gba-evidence" and "inconsistency_policy" in doc),
                "unrecognised public schema")
        relative = path.relative_to(ROOT).as_posix()
        summary = doc["summary"]
        catalog.append({
            "record_id": record, "path": relative, "sha256": sha256(payload).hexdigest(),
            "schema_version": doc["schema_version"],
            "historical_only": doc["assessment"].get("historical_only"),
            "product": summary["product"], "indication": summary["indication"],
            "jurisdiction": doc["assessment"]["jurisdiction"],
            "decision_date": doc["assessment"]["decision_date"],
            "decision_url": doc["assessment"]["decision_url"],
            "review_status": doc["review_status"],
            "publication_approved_on": doc["publication_check"].get("publication_approved_on"),
            "human_source_verification": doc["publication_check"]["human_source_verification"],
            "groups": [{k: group["hta_conclusion"][k] for k in ("extent", "certainty_grade")}
                       | {"group_id": group["group_id"]} for group in doc["patient_groups"]],
            "source_inconsistencies": len(doc["source_inconsistencies"]),
        })
        if "inconsistency_policy" in doc:
            catalog[-1].update(inconsistency_policy=doc["inconsistency_policy"],
                               warning_ids=doc["publication_check"]["warning_ids"],
                               held_fields=doc["publication_check"]["held_fields"],
                               extraction_errors=len(doc["extraction_errors"]))
        for note in doc["source_inconsistencies"]:
            entries.append((doc, relative, note))
    require(catalog, "no indication files found")
    counts = Counter(note["status"] for _, _, note in entries)
    verified = ("notes verified against primary documents" if any("level" in n for _, _, n in entries)
                else "dates verified against primary documents")
    lines = ["# Source inconsistencies", "",
             f"{counts['documented']} documented choices · {counts['verified_against_source']} {verified} · {counts['open']} open questions", "",
             "The entries below come from the indication files. A documented choice records how the project handled a difference. Only the agency can confirm the cause or issue a correction. Economic quantities are costing assumptions.", ""]
    categories = {"clinical": "Clinical definitions", "scope": "Population wording",
                  "cost": "Published costs", "date": "Dates"}
    for key in sorted({n["category"] for _, _, n in entries} - categories.keys()):
        categories[key] = key.replace("_", " ").capitalize()
    if any("level" in note for _, _, note in entries):
        levels = Counter(note.get("level") for _, _, note in entries)
        legacy = f"The {levels[None]} pilot notes predate these levels. " if levels[None] else ""
        lines.extend(["[Handling policy](inconsistency-handling.md) · [All assessments](assessments.md)", "",
                      f"Policy 1.0 covers {levels[1]} audit notes, {levels[2]} official amendments and "
                      f"{levels[3]} warnings in the public data. {legacy}"
                      "Procedures held for manual review are excluded.", ""])
    for category, title in categories.items():
        lines.extend([f"## {title}", ""])
        for doc, relative, note in entries:
            if note["category"] != category:
                continue
            label = doc["summary"]["product"] + " · " + doc["summary"]["indication"]
            if "level" in note:
                label += f" · L{note['level']} · {note['action'].replace('_', ' ')} · {note['scope']}"
            lines.extend([f"### {label}", "", f"**{note['issue']}**", "", note["note"], "",
                          note["handling"] or "Awaiting review.", "",
                          f"[JSON](../{relative}) · " + " · ".join(source_links(doc, note)), ""])
    print(f"{len(catalog)} records, {paragraphs} rationale paragraphs, {len(entries)} source notes")
    return {ROOT / "docs/assessments.md": directory(catalog),
            ROOT / "data/index.json": json.dumps(catalog, ensure_ascii=False, indent=2) + "\n",
            ROOT / "docs/source-inconsistencies.md": "\n".join(lines)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="refresh derived files")
    args = parser.parse_args()
    for output, text in catalogs().items():
        if args.write:
            output.write_text(text, encoding="utf-8")
        else:
            require(output.read_text(encoding="utf-8") == text,
                    f"Stale {output.name}. Run python scripts/catalog.py --write")
