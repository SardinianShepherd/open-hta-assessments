# Handling inconsistencies in G-BA assessments

[Workflow](workflow.md) · [Field guide](data-dictionary.md) · [Validator](../scripts/inconsistencies.py)

**Policy 1.0** applies to new German review drafts under method 2026.2. The approved pilot retains its original schema and status.

## Where did the difference arise?

An independent reviewer reads the relevant pages before looking at the extraction. Match the procedure, subgroup, treatment, comparator, analysis set, endpoint definition, data cut and cost period. Different populations or service dates can explain a difference. Where both statements are compatible, keep their context.

* If the draft misquotes, omits or mislinks a source, record an **extraction error**. Correct the field, record the before and after values and recheck dependent claims. An unresolved extraction error blocks release.
* If the G-BA documents disagree, give the **source inconsistency** a level below. Record the competing passages and physical PDF pages, including the cover. The decision and applicable amendments control the official population, rating and published costs. Written reasons explain the assessment. A trial paper or manufacturer estimate cannot override the G-BA.
* Keep external publication differences in the publication audit. If a G-BA amendment and a missed citation occur together, link the correction log to the note. Count the agency amendment once.

## Which action applies?

| Level | Evidence and response | Workflow |
| --- | --- | --- |
| 1 · Audit | A spelling, formatting or register variation is unambiguous from the controlling text. Keep the original variant and the supported presentation. A changed study number alone is insufficient. | `audit` · documented or previously verified |
| 2 · Official amendment | Check the latest applicable correction against the original. Cite both decisions. Identify each replacement field and verify that its value matches the amendment. Preserve the superseded figures and any later withdrawal. | `applied_amendment` · verified against source |
| 3 · Warning | Figures, dates, definitions or statistical summaries differ, but the official interpretation or usable finding is clear. Display the conflict with the assessment. Keep printed figures and published totals. Leave unsupported derived values absent. | `warning` · documented |
| 4 · Manual review | A conflict could change which patients, arms, endpoint, time point or direction a claim describes, or the benefit conclusion is uncertain. Name the affected claim and what would resolve it. Exclude it from inference and hold the record from release. | `hold` · open |

A confidence interval crossing one alongside a nominally significant p-value usually warrants a warning. Keep both numbers and the agency's interpretation. Opposite signs for the same change score require a hold if the source does not identify the correct sign. Never infer a corrected percentage, reverse a risk ratio or substitute a reconstructed price.

## Handoff and audit

The coordinator assigns one stable note ID per reported issue and stores the evidence behind each choice. A writer uses the corrected fields for level 2, carries level 3 qualifications into relevant summaries and omits level 4 claims from inference. The independent claim reviewer checks these choices. One correction is allowed before unresolved items are set aside. Continue processing unrelated records. Human source verification and publication approval remain separate steps.

The private register maps each note ID to `input_sha256`, `level`, `scope`, `handling` and optionally more precise `field_paths`. Use `fingerprint(doc)` from the validator on the original unannotated JSON object including its source hashes. Store the original draft and register together. The separate review handoff still hashes the exact file bytes.

* For level 2, supply `applied_values` keyed by JSON Pointer and cite both `decision` and the applicable `amendment` or numbered amendment. Use `additional_references` for supplementary citations. Use `fixed_references` and `citation_change` for an erroneous link. This creates a separate before/after log.
* A new or stale ruling defaults to a hold. Reassess it against the current documents. Never assign by category alone or propagate a decision across indications.
* Keep full, annotated drafts for audit. The precise claim in `scope` limits a hold when a JSON Pointer identifies a collection containing other results. A disputed estimate already omitted from a collection stays absent. Check the flags before further analysis.

Run the following from the repository root. Keep original and annotated files separate.

```sh
python3 scripts/inconsistencies.py /work/original.json --rulings /work/rulings.json > /work/annotated.json
python3 scripts/inconsistencies.py /work/annotated.json
```

Validation returns exit code 2 for held claims or unresolved extraction errors, 1 for invalid data and 0 for a consistent handoff with no holds. A zero result confers no approval. Run the [full source review](../.agents/skills/hta-source-review/SKILL.md) on the exact annotated draft.
