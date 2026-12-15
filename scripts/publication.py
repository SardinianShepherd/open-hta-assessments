"""Export only explicitly approved G-BA summaries. Never overwrite an existing record."""
import argparse
from copy import deepcopy
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import re
import unicodedata

from catalog import ROOT, check, require
from inconsistencies import validate


# Keep assessment data, official labels, source links and corrected numbers. Raw
# PDF page dumps, reviewer scratch work and intermediate extracts stay private.
PUBLIC_FIELDS = """
record_id schema_version method_revision review_status checked_on summary population_estimates_by_variant
product indication assessment eligibility patient_groups trials additional_evidence
economic_evidence cost_lines service_rows reported_consumption pricing cost_period
price_basis_references other_population_cost_rows
reimbursement decision_results trial_source_variants clinical_amendments
amendments applied_replacements superseded_rows replacement_within_decision
inconsistency_policy source_inconsistencies extraction_errors publication_check sources
""".split()


def public_summary(draft, approval):
    """Prepare an approved copy without modifying the reviewed draft."""
    require(draft["record_id"] == approval["record_id"], "approval for different record")
    require(draft["review_status"] == "draft_pending_human_verification", "expected a draft")
    schemas = {"0.3-gba-pilot": "0.3-gba-pilot",
               "0.4-gba-evidence-draft": "0.4-gba-evidence"}
    require(draft["schema_version"] in schemas, "unknown draft schema")
    require(date.fromisoformat(approval["publication_approved_on"]) >= date.fromisoformat(draft["checked_on"]),
            "approval predates draft")
    require(not validate(draft)["held_fields"], "record has unresolved holds")
    require(all(draft["eligibility"][k] is False for k in ("generic", "biosimilar")), "product scope")
    check(draft)
    data = {k: deepcopy(draft[k]) for k in PUBLIC_FIELDS if k in draft}
    data["review_status"] = "approved_for_publication"
    data["schema_version"] = schemas[draft["schema_version"]]
    data["publication_check"]["publication_approved_on"] = approval["publication_approved_on"]
    if data["schema_version"] == "0.4-gba-evidence":
        table = data["decision_results"]
        table.pop("status", None)
        for section in table["sections"]:
            section.pop("excerpts", None)
            for amendment in section.get("amendments", []):
                amendment.pop("excerpts", None)
    else:
        require("decision_results" not in data and "cost_lines" not in data,
                "unexpected evidence tables in pilot schema")
    for amendment in data.get("amendments", []):
        amendment.pop("calculation_sections", None)
        amendment.pop("cost_tables", None)
    check(data)
    return data


def prepare(path, approval):
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == approval["sha256"], "unapproved revision")
    record = public_summary(json.loads(raw), approval)
    name = unicodedata.normalize("NFKD", record["product"]["brand"]).encode("ascii", "ignore").decode()
    slug = re.sub("[^a-z0-9]+", "-", name.lower()).strip("-") or "assessment"
    target = ROOT / "data/DE/assessments" / (record["record_id"] + "-" + slug + ".json")
    return target, json.dumps(record, ensure_ascii=False, allow_nan=False, indent=2) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="Private JSON list of approved file revisions")
    args = parser.parse_args()
    seen = {json.loads(p.read_bytes())["record_id"] for p in (ROOT / "data/DE/assessments").glob("*.json")}
    pending = {}
    for row in json.loads(args.manifest.read_bytes()):
        require(row["record_id"] not in seen, "duplicate approval or existing procedure")
        seen.add(row["record_id"])
        path, payload = prepare(args.manifest.parent / row["file"], row)
        require(not path.exists() and path not in pending, "existing file")
        pending[path] = payload
    require(pending, "no approvals")
    for path, payload in pending.items():
        with path.open("x", encoding="utf-8") as out:
            out.write(payload)
    print(f"Exported {len(pending)} approved summaries")


if __name__ == "__main__":
    main()
