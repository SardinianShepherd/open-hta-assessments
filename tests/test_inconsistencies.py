"""Regression tests for source handling. All clinical values here are synthetic."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from inconsistencies import apply, controls, fingerprint, validate


def ref(name):
    return {"source": name, "pdf_pages": [2]}


def draft():
    return {
        "record_id": "example", "value": 15,
        "sources": {key: {"url": "https://www.g-ba.de/" + key, "sha256": "a"*64, "pages": 3}
                    for key in ["decision", "reasons", "amendment2"]},
        "source_inconsistencies": [{
            "id": "A", "issue": "Endpoint", "note": "Sources differ.", "status": "open",
            "handling": "Check pages.", "field_paths": ["/value"], "references": [ref("decision")]}],
        "review_status": "draft_pending_human_verification",
        "publication_check": {"released": False}, "summary": {"source_inconsistencies": 1}}


def rule(doc, level, **kwargs):
    return {"A": dict(level=level, input_sha256=fingerprint(doc), scope="Threshold",
                      handling="Retain both descriptions.", **kwargs)}


class InconsistencyTests(unittest.TestCase):
    def test_warning_stays_visible_without_hold(self):
        d = draft()
        apply(d, rule(d, 3))
        state = validate(d)
        self.assertEqual(state["warning_ids"], ["A"])
        self.assertEqual(state["held_fields"], [])
        self.assertEqual(d["value"], 15)
        self.assertEqual(d["source_inconsistencies"][0]["previous_status"], "open")
        d["publication_check"]["warning_ids"] = []
        with self.assertRaisesRegex(ValueError, "stale"):
            validate(d)

    def test_audit_preserves_original(self):
        d = draft()
        apply(d, rule(d, 1))
        self.assertFalse(validate(d)["warning_ids"])
        self.assertEqual(d["source_inconsistencies"][0]["note"], "Sources differ.")
        with self.assertRaises(ValueError):
            apply(d, {})

    def test_amendment_requires_both_sources_and_matching_data(self):
        for refs in ([ref("decision")], [ref("amendment2")], [ref("decision"), ref("reasons")]):
            d = draft()
            d["source_inconsistencies"][0]["references"] = refs
            with self.assertRaisesRegex(ValueError, "amending"):
                apply(d, rule(d, 2, applied_values={"/value": 15}))
        d = draft()
        apply(d, rule(d, 2, applied_values={"/value": 15}, additional_references=[ref("amendment2")]))
        self.assertFalse(validate(d)["held_fields"])
        d["value"] = 16
        with self.assertRaisesRegex(ValueError, "amendment differs"):
            validate(d)

    def test_changed_or_unclassified_falls_back_to_hold(self):
        for change in ("source", "missing", "clinical"):
            d = draft()
            rules = rule(d, 1)
            if change == "source":
                d["sources"]["decision"]["sha256"] = "b"*64
            elif change == "clinical":
                d["value"] = 16
            else:
                rules.clear()
            apply(d, rules)
            self.assertEqual(validate(d)["held_fields"][0]["path"], "/value")
            self.assertEqual(d["summary"]["review_flags"], 1)
            d["review_status"] = "approved_for_publication"
            with self.assertRaisesRegex(ValueError, "blocked"):
                validate(d)

    def test_wrong_page_or_path_fails(self):
        for path, page in [("/value", 4), ("/absent", 1), ("/value", 0)]:
            d = draft()
            d["source_inconsistencies"][0]["references"][0]["pdf_pages"] = [page]
            with self.assertRaises((ValueError, KeyError)):
                apply(d, rule(d, 3, field_paths=[path]))

    def test_citation_correction_separate_from_agency_issue(self):
        d = draft()
        apply(d, rule(d, 2, applied_values={"/value": 15}, citation_change="Add amendment.",
                      fixed_references=[ref("decision"), ref("amendment2")]))
        self.assertEqual(len(d["source_inconsistencies"]), 1)
        e, = d["extraction_errors"]
        self.assertEqual(e["status"], "corrected")
        self.assertFalse(validate(d)["open_error_ids"])
        self.assertEqual(next(iter(e["before"].values())), [ref("decision")])
        e["status"] = "open"
        d["publication_check"].update(controls(d))
        self.assertEqual(validate(d)["open_error_ids"], [e["id"]])
        self.assertEqual(d["summary"]["review_flags"], 0)
        d["publication_check"]["released"] = True
        with self.assertRaisesRegex(ValueError, "blocked"):
            validate(d)

    def test_no_automatic_approval(self):
        d = draft()
        d["review_status"] = "approved_for_publication"
        with self.assertRaises(ValueError):
            apply(d, rule(d, 1))
