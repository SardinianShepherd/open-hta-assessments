"""Check the boundary between approved summaries and private review packets."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from inconsistencies import controls
from publication import prepare, public_summary
from source_review import amount_on_page


class PublicationTests(unittest.TestCase):
    def setUp(self):
        self.path = next((ROOT / "data/DE/assessments").glob("*-D-849-*.json"))
        self.doc = json.loads(self.path.read_bytes())
        self.approval = {"record_id": self.doc["record_id"],
                         "publication_approved_on": self.doc["publication_check"]["publication_approved_on"]}
        self.doc["review_status"] = "draft_pending_human_verification"
        self.doc["schema_version"] = "0.4-gba-evidence-draft"
        self.doc["publication_check"]["publication_approved_on"] = None

    def test_export_excludes_private_data_and_keeps_warnings(self):
        self.doc["original_extract_notes"] = "private"
        self.doc["publication_audit"] = {"private": True}
        result = public_summary(self.doc, self.approval)
        self.assertEqual(result, json.loads(self.path.read_bytes()))
        self.assertTrue(result["publication_check"]["warning_ids"])
        self.assertEqual(self.doc["review_status"], "draft_pending_human_verification")
        self.assertFalse(result["publication_check"]["released"])

    def test_record_with_mixed_levels_stays_private(self):
        note = dict(self.doc["source_inconsistencies"][0], id="hold", level=4,
                    action="hold", status="open")
        self.doc["source_inconsistencies"].append(note)
        self.doc["publication_check"].update(controls(self.doc))
        self.doc["summary"].update(source_inconsistencies=2, review_flags=1)
        with self.assertRaisesRegex(ValueError, "unresolved holds"):
            public_summary(self.doc, self.approval)

    def test_pilot_export_preserves_the_approved_revision(self):
        path = next((ROOT / "data/DE/assessments").glob("*-D-1328-*.json"))
        expected = json.loads(path.read_bytes())
        draft = json.loads(path.read_bytes())
        draft["review_status"] = "draft_pending_human_verification"
        approval = {"record_id": draft["record_id"],
                    "publication_approved_on": draft["publication_check"].pop("publication_approved_on")}
        draft["run"] = {"status": "review_draft"}
        self.assertEqual(public_summary(draft, approval), expected)
        draft["schema_version"] = "unknown"
        with self.assertRaisesRegex(ValueError, "unknown draft schema"):
            public_summary(draft, approval)

    def test_mismatched_approval_or_revision(self):
        with self.assertRaisesRegex(ValueError, "unapproved revision"):
            prepare(self.path, dict(self.approval, sha256="0"*64))
        with self.assertRaisesRegex(ValueError, "different record"):
            public_summary(self.doc, dict(self.approval, record_id="other"))

    def test_scope(self):
        self.doc["eligibility"]["biosimilar"] = True
        with self.assertRaisesRegex(ValueError, "product scope"):
            public_summary(self.doc, self.approval)

    def test_whole_euro_ranges(self):
        self.assertTrue(amount_on_page("426 020 – 852 040 €", 426020))
        self.assertTrue(amount_on_page("1.200, 45 €", 1200.45))
        self.assertTrue(amount_on_page("4 333 ,71 €", 4333.71))
        self.assertFalse(amount_on_page("4 333\n,71 €", 4333.71))
        self.assertFalse(amount_on_page("1.200,45 €", 1200))

    def test_amended_intervention_and_original_heading(self):
        path = next((ROOT / "data/DE/assessments").glob("*-D-987-*.json"))
        record = json.loads(path.read_bytes())
        group = next(g for g in record["patient_groups"] if g["label"] == "d1")
        self.assertIn("Tirzepatid + Insulin lispro", group["original_comparison_heading_de"])
        self.assertIn("Tirzepatid + Insulin glargin", group["comparison_heading_de"])
        self.assertIn({"source": "amendment1", "pdf_pages": [5]}, group["references"])
        self.assertEqual(group["hta_conclusion"]["extent"], "minor")
        self.assertTrue(any(n["level"] == 2 for n in record["source_inconsistencies"]))

    def test_variant_specific_population_is_preserved(self):
        path = next((ROOT / "data/DE/assessments").glob("*-D-881-*.json"))
        estimates = json.loads(path.read_bytes())["population_estimates_by_variant"]
        self.doc["population_estimates_by_variant"] = estimates
        result = public_summary(self.doc, self.approval)
        self.assertEqual(len({x["variant_susceptibility"] for x in estimates}), 2)
        self.assertEqual(result["population_estimates_by_variant"], estimates)
