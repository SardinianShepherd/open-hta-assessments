"""Offline G-BA source review. No model calls, approval changes or publishing.

A packet is scoped to a single procedure. Human or AI readers supply judgments.
The checks below test specific warning signs and the provenance of the handoff.
"""
from collections import Counter
from datetime import date
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlparse

from catalog import check, require, walk, PAGES, source_label

VERSION = "2026.2"
MONTHS = "Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split()


def norm(text):
    return re.sub(r"\W", "", text.casefold())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True,
                             allow_nan=False, separators=(",", ":")).encode())


def snapshot(doc):
    """Re-review whenever the draft, method or source version changes."""
    return {"record_id": doc["record_id"], "method": VERSION,
            "draft_digest": fingerprint(doc),
            "sources": {k: v["sha256"] for k, v in doc["sources"].items()}}


def load_pages(doc, source_root):
    """Read original files every run. Never trust a previous text extraction."""
    src = doc["sources"]
    url = urlparse(src["procedure"]["url"])
    match = re.fullmatch(r"/bewertungsverfahren/nutzenbewertung/(\d+)/", url.path)
    require(match and url.hostname == "www.g-ba.de", "unknown G-BA procedure")
    folder = Path(source_root) / match[1]
    proc = doc["assessment"]["procedure"]
    require(doc["record_id"] == "DE-GBA-" + proc, "mismatched procedure")
    meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
    require(meta["procedure"]["vorgangsnummer"] == proc, "wrong source folder")
    register = (folder / "procedure.html").read_text(encoding="utf-8")
    result = {}
    for key, data in src.items():
        require(source_label(key) or key == "procedure", "unsupported source")
        require(data == meta["sources"][key], "source version mismatch")
        u = urlparse(data["url"])
        require(u.scheme == "https" and u.hostname == "www.g-ba.de", "unofficial source")
        if key in ("decision", "reasons"):
            code = proc.split("-D-")[-1]
            # D-547 is a joint Annex IX/XII decision. Its file names omit the D code.
            joint = (proc == "2020-07-01-D-547" and match[1] == "565"
                     and doc["assessment"]["decision_url"] == "https://www.g-ba.de/beschluesse/4448/"
                     and "/beschluesse/4448/" in register and u.path in register
                     and "2020-09-03_AM-RL-IX-XII_Kombinationen-Glucocorticoide_G1S3_" in u.path)
            require(joint or re.search(r"D-" + re.escape(code) + r"(?!\d)", u.path),
                    "check PDF procedure identifier")
        path = folder / (key + (".html" if key == "procedure" else ".pdf"))
        require(digest(path.read_bytes()) == data["sha256"], f"source changed: {path}")
        if key == "procedure":
            require(proc in register, "procedure missing from register")
            continue
        text = subprocess.check_output(["pdftotext", "-layout", str(path), "-"]).decode()
        pages = text.split("\f")
        require(not pages[-1].strip() and len(pages)-1 == data["pages"], "PDF pagination")
        result[key] = [""] + pages[:-1]  # physical pages including cover
    return result


def cited(books, refs, include=None):
    return " ".join(books[ref["source"]][p] for ref in refs
                    if include is None or ref["source"] in include
                    for p in ref["pdf_pages"])


def evidence(books, item):
    """An excerpt match establishes location only. The reviewer checks meaning."""
    p, key = item["page"], item["source"]
    require(key in books and type(p) is int and 1 <= p < len(books[key]), "bad review page")
    token = norm(item["anchor"])
    require(len(token) >= 9 and token in norm(books[key][p]), "review excerpt missing on page")


def price_dates(books):
    """Inventory Lauer-Taxe and EBM mentions. Exclude launch history and websites."""
    mentions = []
    for key, pages in books.items():
        for pg, text in enumerate(pages[1:], 1):
            clean = " ".join(text.split())
            for m in re.finditer(r"Lauer[- ]?Taxe\s*(?:,?\s*\(?Stand\s*:?|vom|:)\s*"
                                 r"(\d{1,2})\.\s*(\w+)\s*(20\d\d)", clean, re.I):
                day, month, year = m.groups()
                if month in MONTHS:
                    number = MONTHS.index(month) + 1
                elif month.isdigit() and 1 <= int(month) <= 12:
                    number = int(month)
                else:
                    continue
                stamp = date(int(year), number, int(day)).isoformat()
                mentions.append({"source": key, "page": pg, "date": stamp, "kind": "Lauer-Taxe",
                                 "anchor": m[0]})
            for m in re.finditer(r"\bEBM\s+(20\d\d/Q[1-4])", clean):
                mentions.append({"source": key, "page": pg, "date": m[1], "kind": "EBM",
                                 "anchor": m[0]})
    return mentions


def corroborate(doc, review):
    groups = doc["patient_groups"]
    require(len(groups) == len(review["groups"]), "independent group count")
    for g, original in zip(groups, review["groups"]):
        h = g["hta_conclusion"]
        require(h["extent"] == original["extent"]
                and h["certainty_grade"] == original.get("certainty", original.get("certainty_grade"))
                and norm(h["rating_de"]) == norm(original["rating_de"]),
                "independent assessment differs")


def amount_on_page(primary, value):
    """Match German currency tokens while keeping adjacent table cells separate."""
    whole, cents = f"{value:.2f}".split(".")
    groups = re.sub(r"(?<=\d)(?=(?:\d{3})+$)", "|", whole).split("|")
    token = r"[. \u00a0\u202f]?".join(groups)
    # Some G-BA tables place a space on either side of the decimal comma.
    decimal = token + r"[ \t]*,[ \t]*" + cents + r"(?!\d)"
    if re.search(r"(?<![\d.])" + decimal, primary):
        return True
    if cents != "00":
        return False
    # Some tables print whole euros or a single currency symbol after a range.
    suffix = r"(?:[ \t]*[–-][ \t]*\d[.\d \u00a0\u202f]*)?\s*€"
    return bool(re.search(r"(?<![\d.,])" + token + suffix, primary))


def check_cost_lines(doc, books, totals):
    """Check each price on its own controlling page, including partial amendments."""
    for key in ("cost_lines", "service_rows"):
        for i, line in enumerate(doc[key]):
            if key == "cost_lines":
                require(line["line_index"] == i, "cost line index")
            for label in ("amount", "low", "high"):
                value = line.get(label)
                if value is not None:
                    primary = books[line["row_source"]][line["row_page"]]
                    require(amount_on_page(primary, value), f"{key}/{i} amount {value} off cited page")
                    totals["cost_values"] += 1
    for row in doc["economic_evidence"]:
        for side in (row["intervention"], row["comparator_cost"]):
            for option in side["options"]:
                line = doc["cost_lines"][option["line_index"]]
                require(row["group_id"] in line["group_ids"], "cost assigned to another group")
                for field in ("amount", "low", "high", "unit"):
                    require(option[field] == line[field], "cost detail differs from published line")
            for field in ("amount", "low", "high"):
                if side.get(field) is not None:
                    line = doc["cost_lines"][side["headline_line_index"]]
                    require(side[field] == line[field], "headline cost differs from line")


def inspect(doc, books):
    """Deterministic screen, followed by a separate reading of context."""
    count = check(doc)
    alerts = []
    def flag(control, path, why):
        alerts.append({"control": control, "path": path, "reason": why})
    totals = Counter(groups=len(doc["patient_groups"]), paragraphs=count, trials=len(doc["trials"]))
    groups = {g["group_id"]: g for g in doc["patient_groups"]}
    require(set(groups) == {x["group_id"] for x in doc["economic_evidence"]}, "missing cost group")
    for j, g in enumerate(groups.values()):
        require(g["group_id"].startswith(doc["record_id"] + "-"), "foreign patient group")
        h = g["hta_conclusion"]
        require(norm(h["rating_de"]) in norm(cited(books, h["references"])), "rating off cited page")
        c = g["agency_critique"]
        where = f"/patient_groups/{j}/agency_critique/decision_rationale"
        for paragraph, link in zip(c["decision_rationale"].split("\n\n"), c["rationale_evidence"]):
            page = " ".join(cited(books, link["references"]).split()).casefold()
            if re.search(r"exercise and symptom outcomes|protocols or measurements differed", paragraph, re.I):
                flag("endpoints", where, "State each endpoint and exclusion reason separately.")
            if re.search(r"(unequal observation|observation differed|different observation times)", paragraph, re.I):
                if not re.search(r"unterschied\w* (?:mediane\w* )?beobacht|beobacht\w*.{0,70}unterschied", page):
                    flag("observation", where, "Check arm-specific observation and cause.")
            if "step 3 assignment" in paragraph.casefold() and "randomisierung" in page:
                flag("methods", where, "Check time origin separately from allocation.")
    for i, trial in enumerate(doc["trials"]):
        base = f"/trials/{i}"
        study = " ".join(cited(books, trial["references"]).split()).casefold()
        if trial.get("secondary_endpoints") and not re.search(r"sekundär\w* (?:studien)?endpunkt", study):
            flag("endpoints", base + "/secondary_endpoints", "Verify formal secondary status.")
        if trial["design"].get("treated_n") is not None:
            flag("methods", base + "/design/treated_n", "Confirm exposure separately from analysis N.")
        for component in ("results", "safety", "patient_reported_outcomes"):
            for j, result in enumerate(trial[component]):
                totals[component] += 1
                loc = base + f"/{component}/{j}"
                ids = result.get("group_ids") or ([result["group_id"]] if "group_id" in result else [])
                require(ids or len(groups) == 1, "missing outcome population")
                require(all(k in groups and trial["trial_id"] in groups[k]["trial_ids"] for k in ids),
                        "trial result linked to foreign group")
                if result.get("group_id"):
                    require(result["group_id"] in ids, "contradictory group assignment")
                context = " ".join(cited(books, result["references"]).split()).casefold()
                timing = str(result.get("timing")).casefold()
                if re.search(r"unequal observation|differing follow.up|unequal follow.up", timing):
                    flag("observation", loc+"/timing", "Locate the arm-specific observation windows.")
                if "cox" in str(result.get("contrast")).casefold() and "cox" not in context:
                    flag("methods", loc+"/contrast", "Cox model absent from cited pages.")
                if re.search("received at least one|protocol dose|treated (children|patients)",
                             str(result.get("population")), re.I):
                    flag("methods", loc+"/population", "Check the exposure definition.")
                if "assignment" in timing and "randomisierung" in context:
                    flag("methods", loc+"/timing", "Verify the endpoint time origin.")
    dates = price_dates(books)
    if len({m["date"] for m in dates if m["kind"]=="Lauer-Taxe"}) > 1 or any(m["kind"]=="EBM" for m in dates):
        flag("price_dates", "/economic_evidence", "Separate medicine and service pricing bases.")
    if "cost_lines" in doc:
        check_cost_lines(doc, books, totals)
    reason = " ".join(" ".join(books["reasons"]).split())
    for i, row in enumerate(doc["economic_evidence"]):
        totals["cost_rows"] += 1
        path = f"/economic_evidence/{i}"
        if re.search(r"mutually exclusive|cannot be combined|never (?:used|given) together", row["basis"], re.I):
            flag("comparators", path+"/basis", "Blanket exclusivity is not a cost assumption.")
        if row["unit"] == "per_patient_per_year" and re.search(
                r"rechnerisch nicht ein Jahr|kein Jahr (?:angenommen|zugrunde)|nicht auf ein Jahr", reason, re.I):
            flag("period", path+"/unit", "Reasons specify a calculation shorter than one year.")
        if "cost_lines" in doc:
            keys = {ref["source"] for ref in row["references"]}
            if row.get("price_date") and row["price_date"] not in {m["date"] for m in dates if m["source"] in keys}:
                flag("price_dates", path+"/price_date", "Price date not located in controlling table.")
            continue
        authority = "amendment" if any(x["source"] == "amendment" for x in row["references"]) else "decision"
        primary = cited(books, row["references"], {authority})
        if row.get("price_date") not in {x["date"] for x in dates if x["source"]==authority}:
            flag("price_dates",path+"/price_date","Price date not located in controlling table.")
        for amount in walk([row["intervention"],row["comparator_cost"]]):
            for label in ("amount","low","high"):
                value = amount.get(label)
                if value is not None:
                    totals["cost_values"] += 1
                    token = f"{value:.2f}".replace(".", ",")
                    require(amount_on_page(primary, value),
                            f"{doc['record_id']} {path} amount {token} missing on cited pages")
    return {"counts":dict(totals),"alerts":alerts,"pricing_mentions":dates}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("records", type=Path, nargs="+")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    seen = set()
    prompts = 0
    failed = False
    for file in args.records:
        try:
            doc = json.loads(file.read_text(encoding="utf-8"))
            books = load_pages(doc, args.sources)
            ident = doc["record_id"]
            require(ident not in seen and (file.stem == ident or file.name.startswith(ident+"-")), "duplicate or misnamed file")
            seen.add(ident)
            result = inspect(doc, books)
            prompts += len(result["alerts"])
            packet = {"snapshot":snapshot(doc), **result, "state":"requires_review"}
            (args.output/(ident+".json")).write_text(json.dumps(packet,ensure_ascii=False,indent=2)+"\n")
        except (ValueError, KeyError, IndexError, TypeError, OSError, subprocess.SubprocessError) as exc:
            failed = True
            print(f"{file.name} held: {exc}")
    if failed:
        raise SystemExit(1)
    print(f"{len(seen)} packets, {prompts} review prompts. Clinical and costing checks still required.")


if __name__ == "__main__":
    main()
