---
name: hta-source-review
description: Prepare, independently review or validate one German G-BA assessment and its patient groups, with clinical and economic evidence tied to the official decision.
---

# Source review for a German assessment

Read [the workflow and six controls](../../../docs/workflow.md) and [field guide](../../../docs/data-dictionary.md). Use method `2026.2`. Begin with one procedure and the assigned role. Keep the source packet, draft and handoff outside the public dataset during testing.

## Work in order

1. Record the procedure identifier, original URLs, any amendments, one-based PDF page counts and SHA-256 of the original bytes. Open the pages. Check that the procedure and patient groups match the record. Make separate working notes for each group.
2. Give the extractor and independent source reviewer the same originals in separate contexts. The independent reviewer must finish a source account before seeing the draft. Keep publication comparisons separate. Assign the economics reviewer both the tables and the calculation section.
3. Reconcile the German ratings, comparators, study roles, analysis sets and costs. Copy adopted agency values exactly. Refer conflicting values back to both passages. Leave unsupported fields empty. Apply [inconsistency policy 1.0](../../../docs/inconsistency-handling.md) to each difference. Separate extraction errors from conflicting G-BA passages. Record a case-specific ruling backed by the exact input and page anchors. Never reuse stale rulings.
4. Give the writer reconciled claims with citations and visible level 3 cautions. Withhold level 4 claims and unresolved extraction errors from analysis and release. Explain the agency's reasoning using the exact endpoint, comparator, analysis population, time point, estimate, uncertainty and agency interpretation where available. Name relevant harms and the metric used. Link each paragraph to the specific result or evidence gap. Explain uncertainty without inventing a motive.
5. A separate claim reviewer opens the sources, then checks the final prose and fields. Check every group against all six controls. Confirm that each short German anchor actually occurs on the page and supports the claim. Review tables visually when text extraction loses arm headings. Identify the affected JSON Pointer and suggested correction for each problem.
6. Run validation. Save the original, each change, source versions and the result. Recheck any affected group after one correction. Hold unresolved items and continue the batch. Submit eligible records to human review. Never infer approval from a completed review or a successful command.

## Private handoff

Provide the [checker](../../../scripts/source_review.cjs) a separate JSON object for each draft. Use distinct identifiers for the five independent passes. The reviewer records the draft and PDF hashes before validation. Hash the exact file bytes, including any trailing newline.

| Key | Required value |
| --- | --- |
| `method`, `record_id`, `revision` | `2026.2`, the complete record ID and 0 for first review or 1 after correction |
| `draft_sha256`, `source_sha256` | Lowercase draft digest and an object mapping `decision`, `reasons` and each `amendment*` source key to PDF digests |
| `extractor`, `source_reviewer`, `economics_reviewer`, `writer`, `claim_reviewer` | Five distinct pass identifiers. Record who performed them in the private run log |
| `checks` | One object for every combination of patient group and control. Include a reason and supporting page even when a control is inapplicable |

Each check has `group_id`, `control`, `outcome`, `note` and an `evidence` array. Use the exact group ID. The six control keys in workflow order are `endpoint`, `observation`, `pricing`, `population`, `period` and `comparator`. Allowed outcomes are `supported`, `inapplicable`, `revise` and `hold`. Each evidence item contains `source`, `page` and `anchor`. Include all relevant pages. Include the affected field paths and handling in the note for revisions or holds.

## Commands

From the project root with Python 3.10+ and Node.js 18+ installed, use these commands. Replace the example working paths with the actual private files. Put each PDF in the procedure directory as its source key followed by `.pdf`.

```sh
python scripts/catalog.py
python -m unittest discover -s tests
node tests/test_source_review.cjs
python scripts/check_rationales.py /work/draft.json
python3 scripts/inconsistencies.py /work/draft.json
node scripts/source_review.cjs /work/draft.json /work/handoff.json /work/pdfs
```

For an initial scan without a review file, run `node scripts/source_review.cjs --screen data/DE/assessments/*.json`. The scan returns exit code 1 if a known pattern needs attention. The regression tests include examples from the original pilot. A scan that finds nothing leaves every claim subject to source review.

The full handoff check reports `incomplete`, `revise`, `hold` or `awaiting_human_review`. Only the last exits successfully. Software checks the reported pass IDs, matching bytes, group coverage, page bounds and presence of anchors. It cannot prove reviewer independence, read the German passages or approve a release.

## PDF checks for edited summaries

Use [the offline PDF scanner](../../../scripts/source_review.py) with Python 3.10 or later and Poppler's `pdftotext`. This scanner checks the paired cost rows and linked outcomes of the edited German summaries. It does not accept raw source extracts with unpaired price lines.

```sh
python scripts/source_review.py --sources /work/sources --output /work/screens data/DE/assessments/*.json
```

Organise the source directory by the final number of the G-BA **procedure URL**. For example, the adult Blincyto procedure uses folder `1354` and code `D-1328`. Inside each folder keep `procedure.html`, `decision.pdf`, `reasons.pdf`, any applicable `amendment.pdf` and `amendment_reasons.pdf`, and `meta.json`. The metadata must contain the saved procedure number under `procedure.vorgangsnummer` and the original `sources` object. Acquire and hash the files before extraction. Preserve the original versions, as the live procedure page can change.

The scanner compares the stored hashes with the original bytes, re-extracts PDF pages, checks group scope and looks for German ratings and printed cost amounts on cited pages. An amount can appear in the wrong column. Review the row, currency and period manually. Each output lists review prompts and pricing mentions. A successful run means all packets could be checked. Every packet still requires review. The scanner's canonical JSON fingerprint helps compare record content. The separate handoff checker above requires the SHA-256 of the exact draft file bytes.
