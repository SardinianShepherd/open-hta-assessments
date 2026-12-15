"""Regression cases from the initial German pilot. No source documents required."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from catalog import check, catalogs, pointer


def sample(number):
    file = next((ROOT / "data/DE/assessments").glob(f"*-D-{number}-*.json"))
    return json.loads(file.read_text(encoding="utf-8"))


class PilotTests(unittest.TestCase):
    def test_catalog_matches_data(self):
        for output, text in catalogs().items():
            self.assertEqual(output.read_text(encoding="utf-8"), text)

    def test_publication_approval_is_separate_from_source_verification(self):
        doc = sample(1328)
        review = doc["publication_check"]
        self.assertEqual(doc["review_status"], "approved_for_publication")
        self.assertEqual(review["publication_approved_on"], "2026-12-15")
        self.assertEqual(review["human_source_verification"], "pending")
        self.assertFalse(review["released"])
        review["released"] = True
        with self.assertRaisesRegex(ValueError, "source verification"):
            check(doc)

    def test_draft_and_approval_dates(self):
        doc = sample(1328)
        review = doc["publication_check"]
        review["publication_approved_on"] = "2026-12-01"
        with self.assertRaisesRegex(ValueError, "predates"):
            check(doc)
        del review["publication_approved_on"]
        with self.assertRaisesRegex(ValueError, "approval date required"):
            check(doc)
        doc["review_status"] = "draft_pending_human_verification"
        check(doc)
        review["publication_approved_on"] = "2026-12-15"
        with self.assertRaisesRegex(ValueError, "approval date"):
            check(doc)

    def test_distinct_blincytos(self):
        child = sample(1327)
        adult = sample(1328)
        self.assertNotEqual(child["record_id"], adult["record_id"])
        self.assertEqual(child["summary"]["added_benefit"], "major")
        self.assertEqual(adult["summary"]["added_benefit"], "considerable")
        self.assertEqual(child["economic_evidence"][0]["unit"], "per_patient_per_consolidation_cycle")
        self.assertEqual({row["unit"] for row in adult["economic_evidence"]},
                         {"per_patient_per_consolidation_phase"})

    def test_survival_result_is_linked(self):
        doc = sample(1328)
        evidence = doc["patient_groups"][0]["agency_critique"]["rationale_evidence"][1]
        result = pointer(doc, evidence["evidence_paths"][0])
        self.assertEqual(result["endpoint"], "Overall survival")
        self.assertEqual(result["effect"]["estimate"], 0.47)
        result["effect"]["estimate"] = 0.74
        with self.assertRaises(ValueError):
            check(doc)

    def test_orphan_and_unproven(self):
        self.assertEqual(sample(1322)["summary"]["added_benefit"], "non_quantifiable")
        self.assertEqual(sample(1330)["summary"]["added_benefit"], "added_benefit_not_proven")

    def test_keep_distinct_haemophilia_comparators(self):
        self.assertEqual(sample(1333)["economic_evidence"][0]["comparator"], "Emicizumab")
        self.assertEqual(len(sample(1334)["economic_evidence"]), 9)
        self.assertEqual(sample(1333)["trials"], [])
        self.assertEqual(sample(1334)["trials"][0]["evidence_status"], "excluded")

    def test_headline_cost_and_qualifiers(self):
        doc = sample(1328)
        cost = doc["economic_evidence"][0]["comparator_cost"]
        self.assertEqual((cost["low"], cost["high"]), (20670.81, 33000.81))
        threshold = doc["trials"][0]["results"][1]["marrow_blast_threshold"]
        self.assertEqual((threshold["operator"], threshold["value"]), (">", 5))
        self.assertEqual(doc["trials"][0]["safety"][0]["minimum_ctcae_grade"], 3)
        self.assertEqual(sample(1345)["trials"][0]["safety"][0]["severe_event_minimum_ctcae_grade"], 3)

    def test_rejected_trial_cannot_supply_results(self):
        doc = sample(1335)
        doc["trials"][0]["results"].append({"endpoint": "Unsupported"})
        with self.assertRaisesRegex(ValueError, "excluded study"):
            check(doc)

    def test_source_page_bounds(self):
        doc = sample(1345)
        doc["indication"]["references"][0]["pdf_pages"] = [999]
        with self.assertRaisesRegex(ValueError, "page reference"):
            check(doc)

    def test_note_status(self):
        doc = sample(1336)
        self.assertTrue(doc["source_inconsistencies"])
        self.assertFalse(doc["publication_check"]["review_flags"])
        doc["source_inconsistencies"][0]["status"] = "open"
        with self.assertRaisesRegex(ValueError, "review count"):
            check(doc)


if __name__ == "__main__":
    unittest.main()
