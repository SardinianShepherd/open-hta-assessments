"""Source discrepancy policy. This module cannot grant approval or change a clinical field."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

VERSION = "1.0"
ACTIONS = {1: "audit", 2: "applied_amendment", 3: "warning", 4: "hold"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def fingerprint(value):
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(raw.encode()).hexdigest()


def at(doc, path):
    require(isinstance(path, str) and path.startswith("/") and not re.search("~(?![01])", path),
            "invalid JSON Pointer")
    value = doc
    for item in path[1:].split("/"):
        key = item.replace("~1", "/").replace("~0", "~")
        if isinstance(value, list):
            require(re.fullmatch("0|[1-9][0-9]*", key), "invalid list index")
            key = int(key)
        value = value[key]
    return value


def evidence(doc, entry):
    require(entry["references"] and entry["field_paths"] and entry["handling"].strip(),
            "missing evidence, field or handling")
    for path in entry["field_paths"]:
        at(doc, path)
    sources = set()
    for ref in entry["references"]:
        key = ref["source"]
        require(re.fullmatch(r"(?:decision|reasons|(?:amendment\d*|suspension)(?:_reasons)?)", key),
                "unsupported source key")
        source = doc["sources"][key]
        url = urlsplit(source["url"])
        require(url.scheme == "https" and url.hostname == "www.g-ba.de"
                and re.fullmatch("[a-f0-9]{64}", source["sha256"]), "unverified source metadata")
        pages = ref["pdf_pages"]
        require(pages and all(type(p) is int and 1 <= p <= source["pages"] for p in pages),
                "invalid source page")
        sources.add(key)
    return sources


def controls(doc):
    notes = doc["source_inconsistencies"]
    held = [n for n in notes if n["level"] == 4]
    errors = [e for e in doc["extraction_errors"] if e["status"] == "open"]
    fields = [{"id": n["id"], "path": p, "scope": n["scope"]}
              for n in held + errors for p in n["field_paths"]]
    return {"review_flags": held, "held_fields": fields,
            "warning_ids": [n["id"] for n in notes if n["level"] == 3],
            "open_error_ids": [e["id"] for e in errors]}


def validate(doc):
    """Validate a policy-aware draft or handoff. Fail closed on missing information."""
    require(doc["inconsistency_policy"] == VERSION, "unknown inconsistency policy")
    require(isinstance(doc["source_inconsistencies"], list) and isinstance(doc["extraction_errors"], list),
            "source notes and extraction errors must be lists")
    ids = set()
    for n in doc["source_inconsistencies"]:
        level = n["level"]
        require(n["id"] and n["id"] not in ids and n["note"].strip(), "duplicate or empty note")
        ids.add(n["id"])
        require(n["origin"] == "source_inconsistency" and type(level) is int
                and level in ACTIONS and n["action"] == ACTIONS[level], "incorrect source handling")
        expected = {1: {"documented", "verified_against_source"}, 2: {"verified_against_source"},
                    3: {"documented"}, 4: {"open"}}
        require(n["status"] in expected[level] and n["scope"].strip(), "incorrect status or missing scope")
        keys = evidence(doc, n)
        if level == 2:
            require("decision" in keys and any(re.fullmatch(r"amendment\d*", k) for k in keys),
                    "need original and amending decisions")
            require(set(n["applied_values"]) == set(n["field_paths"]), "missing amendment target")
            for path, value in n["applied_values"].items():
                require(at(doc, path) == value, "amendment differs from current record")
        else:
            require("applied_values" not in n, "unexpected amendment")
    for e in doc["extraction_errors"]:
        require(e["origin"] == "extraction_error" and "level" not in e
                and e["id"] and e["id"] not in ids and e["scope"].strip(), "incorrect error log")
        ids.add(e["id"])
        require(e["status"] in {"open", "corrected"}, "invalid correction status")
        evidence(doc, e)
        require(set(e["before"]) == set(e["field_paths"]), "missing original value")
        if e["status"] == "corrected":
            require(set(e["after"]) == set(e["field_paths"]) and e["after"] != e["before"],
                    "missing change")
            for path, value in e["after"].items():
                require(at(doc, path) == value, "correction no longer matches draft")
    expected = controls(doc)
    require(all(doc["publication_check"][k] == v for k, v in expected.items()), "stale review queue")
    require(doc["summary"]["review_flags"] == len(expected["review_flags"])
            and doc["summary"]["source_inconsistencies"] == len(doc["source_inconsistencies"]),
            "inconsistent source counts")
    if expected["held_fields"]:
        require(doc["review_status"] == "draft_pending_human_verification"
                and doc["publication_check"]["released"] is False
                and not doc["publication_check"].get("publication_approved_on"), "blocked record")
    return expected


def apply(doc, rulings):
    """Apply case-specific notes once to a pristine draft. Never infer severity from a category."""
    require(doc["review_status"] == "draft_pending_human_verification"
            and not doc["publication_check"]["released"]
            and not doc["publication_check"].get("publication_approved_on")
            and "inconsistency_policy" not in doc
            and not doc.get("extraction_errors"), "use an unannotated, unapproved draft")
    original = fingerprint(doc)
    doc.update(inconsistency_policy=VERSION, extraction_errors=[])
    for index, n in enumerate(doc["source_inconsistencies"]):
        rule = rulings.get(n["id"])
        if not rule or rule["input_sha256"] != original:
            rule = dict(level=4, scope=n["issue"],
                        handling="New or changed evidence. Check the original pages and assign a fresh ruling.")
        level = rule["level"]
        n["previous_status"] = n["status"]
        n["previous_handling"] = n["handling"]
        n["previous_field_paths"] = n["field_paths"]
        n.update(origin="source_inconsistency", level=level, action=ACTIONS[level],
                 scope=rule["scope"], handling=rule["handling"], input_sha256=original,
                 status={1: "documented", 2: "verified_against_source", 3: "documented", 4: "open"}[level])
        if level == 1 and n["previous_status"] == "verified_against_source":
            n["status"] = n["previous_status"]
        if "field_paths" in rule:
            n["field_paths"] = rule["field_paths"]
        if "applied_values" in rule:
            n["applied_values"] = rule["applied_values"]
        if "additional_references" in rule:
            n["original_references"] = n["references"]
            n["references"] = n["references"] + rule["additional_references"]
        if "fixed_references" in rule:
            key = f"/source_inconsistencies/{index}/references"
            refs = rule["fixed_references"]
            doc["extraction_errors"].append(dict(
                id=n["id"] + "-citation", origin="extraction_error", status="corrected",
                scope="Source note citation", handling=rule["citation_change"], field_paths=[key],
                before={key: n["references"]}, after={key: refs}, references=refs))
            n["references"] = refs
    state = controls(doc)
    doc["publication_check"].update(state)
    doc["summary"]["review_flags"] = len(state["review_flags"])
    validate(doc)
    return doc


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path, nargs="?", help="JSON file, defaults to stdin")
    parser.add_argument("--rulings", type=Path, help="apply rulings to a fresh draft and emit JSON")
    args = parser.parse_args()
    try:
        data = json.loads(args.draft.read_bytes()) if args.draft else json.load(sys.stdin)
        if args.rulings:
            data = apply(data, json.loads(args.rulings.read_bytes()))
            print(json.dumps(data, indent=2, ensure_ascii=False))
        else:
            result = validate(data)
            print(json.dumps({k: len(v) for k, v in result.items()}))
            if result["held_fields"]:
                sys.exit(2)
    except (ValueError, KeyError, IndexError, TypeError, AttributeError) as exc:
        sys.exit(f"Invalid review data: {exc}")
