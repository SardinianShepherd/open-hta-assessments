"""Source review checks use small synthetic passages. No network access."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from source_review import amount_on_page, corroborate, evidence, price_dates, snapshot


class SourceTests(unittest.TestCase):
    def test_cost_formats(self):
        for text in ("20.459,59 €", "20 459,59 €", "20459,59 €", "20\u202f459,59 €"):
            self.assertTrue(amount_on_page(text, 20459.59))
        self.assertFalse(amount_on_page("120459,59", 20459.59))
        self.assertFalse(amount_on_page("20.459,59", 459.59))
        self.assertFalse(amount_on_page("20 459,58", 20459.59))
        self.assertFalse(amount_on_page("20\n459,59", 20459.59))

    def test_price_components(self):
        books = {"reasons": ["", "Lauer-Taxe (Stand: 15. September 2026)",
                             "Lauer-Taxe vom 15. September 2025, EBM 2025/Q3"]}
        self.assertEqual([(x["page"], x["date"]) for x in price_dates(books)],
                         [(1, "2026-09-15"), (2, "2025-09-15"), (2, "2025/Q3")])

    def test_anchor_requires_correct_document_and_page(self):
        books = {"decision": ["", "Ein Zusatznutzen ist nicht belegt.", "Lebensqualität"]}
        row = {"source": "decision", "page": 1, "anchor": "Ein Zusatznutzen ist nicht belegt"}
        evidence(books, row)
        for change in (dict(page=0), dict(page=2), dict(page=3), dict(source="reasons"),
                       dict(anchor="Beleg")):
            with self.assertRaises(ValueError):
                evidence(books, {**row, **change})

    def test_snapshot_invalidated_on_edit(self):
        doc = {"record_id": "example", "sources": {"decision": {"sha256": "1" * 64}}}
        saved = snapshot(doc)
        self.assertNotEqual(saved, snapshot({**doc, "population": "adults"}))
        doc["sources"]["decision"]["sha256"] = "2" * 64
        self.assertNotEqual(saved, snapshot(doc))

    def test_reviewer_order_and_certainty(self):
        group = {"extent": "minor", "certainty_grade": "hint", "rating_de": "gering"}
        second = {**group, "extent": "considerable", "rating_de": "beträchtlich"}
        doc = {"patient_groups": [{"hta_conclusion": x} for x in (group, second)]}
        corroborate(doc, {"groups": [group, second]})
        for groups in ([second, group], [group], [group, {**second, "certainty_grade": "proof"}]):
            with self.assertRaises(ValueError):
                corroborate(doc, {"groups": groups})
