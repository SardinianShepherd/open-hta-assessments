# Contributing to Open HTA Assessments

To suggest a correction, open an issue with the record ID, affected population, JSON field, official document URL and PDF page. Describe the difference and the proposed interpretation. For a new indication, include the official procedure link, assessment date and exact population. Keep patient-level details and confidential or paywalled documents out of the repository.

## Evidence rules

- Start with a final agency decision and its written reasons. Record separate indications and reassessments independently. Preserve every group the agency defines.
- Record the agency’s comparator, the trial control and the costed alternatives separately. Retain native-language ratings. Separate added benefit from reimbursement.
- For each decision driver, identify the relevant endpoint, analysis set, result, timing, uncertainty and agency interpretation. Keep the English rationale and the compact driver list together.
- Explain rejected evidence. Leave comparative results empty when the required comparison is missing. Link to the paper where available and label the access level.
- Log conflicting source statements, the chosen value and the relevant pages. Keep the published headline costs.
- Start new assessments as drafts. Record the maintainer’s publication approval and date only for the summaries they reviewed. Keep independent human verification of the source documents separate.

## Local checks

Use Python 3.10 or later and Node.js 18 or later from the repository root. These scripts use only the standard library and make no network requests.

```sh
python scripts/catalog.py
python scripts/check_rationales.py
python -m unittest discover -s tests
node tests/test_source_review.cjs
```

After changing a record, run `python scripts/catalog.py --write` to regenerate the index and the source register. Check the resulting diff and update the overview when coverage changes. The scripts implement the German assessment formats. Propose new country-specific rules before applying a German rating convention elsewhere.

## Review a proposed change

Compare the source page with the field, including the population, units and direction of effect. Check that a later paper has not replaced the analysis available to the committee at the time. Describe the validation performed and any unresolved uncertainty. Do not publish source PDFs, personal data, private working notes or access credentials.

## Publishing a reviewed batch

Keep the approved file list, working drafts, private review logs and source PDFs outside the repository. After the maintainer approves a specific set of summaries, prepare a private JSON list with one object per approved draft. Include `record_id`, `file` relative to the list, the SHA-256 of those exact bytes in `sha256` and the approval date in `publication_approved_on`. Run `python scripts/publication.py /work/approvals.json` from the project root. This exports new records in either supported format. For a revision, check the existing file hash and procedure ID before replacing the file at the same path. The command refuses to overwrite existing records. It checks the recorded approval, scope and [inconsistency policy](docs/inconsistency-handling.md) and leaves held records out of publication by rejecting a list that includes them.

Regenerate the catalogue, compare the public files against the approved inputs and run the checks above before committing. Include the directory, index and register together. Leave human source verification pending until it has been independently completed.
