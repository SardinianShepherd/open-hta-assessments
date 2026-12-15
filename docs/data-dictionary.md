# Reading an assessment

[Overview](../README.md) · [Index](../data/index.json) · [Methods](workflow.md) · [Source register](source-inconsistencies.md)

## Units and identifiers

Each JSON file represents one assessed indication in a specific procedure. All 2020–2025 assessments and 50 from 2026 use `0.4-gba-evidence`. The other 52 from 2026 use `0.3-gba-pilot`, including the ten revised pilot files. Study and patient-group lists can contain multiple entries. Never join records on brand name alone.

- Use `record_id` to identify a procedure. Keep later reassessments separately.
- Use `group_id` to join a patient group to its economic evidence in the same record.
- Resolve `trial_ids` and `lead_trial_ids` within the record. A lead study is selected for its role in the agency’s assessment. Its phase alone is insufficient.
- Use a record’s `checked_on` for the extraction snapshot and `assessment.decision_date` for the agency decision. The date in a German procedure identifier marks procedure initiation.

## Main fields

| Location | Meaning |
|---|---|
| `summary` | Short display label, benefit magnitude, confidence and counts of source notes and open flags. Use group conclusions for analysis. |
| `review_status` | `approved_for_publication` means the maintainer reviewed the summary and approved publication. A draft awaiting approval uses `draft_pending_human_verification`. |
| `product` | Brand name, active substance in German and company identified by the procedure. |
| `indication` | Disease, eligibility, biomarker, stage, treatment setting and authorised wording. The assessed scope may cover only part of the authorised use. |
| `assessment` | Jurisdiction, agency, procedure identifier, type of assessment, dates and decision link. |
| `patient_groups[].agency_comparators` | G-BA comparator strategy and rationale. It may include several acceptable alternatives. |
| `patient_groups[].estimated_eligible_population` | Approximate German statutory health insurance population. Trial sizes appear in the study objects. |
| `patient_groups[].agency_critique` | Strengths, limitations, concise decision drivers and an English explanation. Paragraphs are separated by a blank line. |
| `patient_groups[].hta_conclusion` | Exact German rating, magnitude, certainty, comparator and findings by outcome category. |
| `trials[]` | Role, design, trial control arms, endpoints, results, safety, patient-reported outcomes and bibliographic links. The trial control can differ from the G-BA comparator. |
| `economic_evidence[]` | Costs by group and alternative, with currency, time unit, price date and assumptions. Individual rows may contain age ranges, subsequent years or additional treatments. |
| `reimbursement` | Separate funding or coverage decision. These decisions were outside the review scope. |
| `source_inconsistencies[]` | Differences across documents, editorial handling, affected fields and source pages. |
| `publication_check` | Open questions, maintainer approval date (`publication_approved_on`) and independent human review of source documents (`human_source_verification`). The index exposes both fields. |
| `sources` | Official procedure URL, final decision, reasons, SHA-256 hashes and PDF lengths. The index separately gives a hash of each JSON file. |

The `released` flag is reserved for inclusion in a release that has undergone independent human source verification. It remains `false` for all current public records. The approval date is separate from the extraction date and the G-BA decision date.

## Reading the two JSON formats

The year in the [directory](assessments.md) is the G-BA decision year. `assessment.historical_only` identifies a historical decision. Read `related_procedures` and `amendment_summary` where provided. The index lists each record’s `schema_version` and `historical_only` status.

* Start with `patient_groups` and the group's `hta_conclusion`. A summary of `see_patient_groups` means the conclusions are recorded individually.
* Look up study evidence in `trials` and `additional_evidence`. In version 0.4, the German `decision_results` tables provide context, including supplementary estimates. Presence in the tables does not establish that a result drove the decision.
* In version 0.3, filter `economic_evidence` by `group_id` and check each comparator or stratum separately. Read amounts from `intervention` and `comparator_cost`. Where present, `price_basis_references` gives the source pages for pricing dates.
* In version 0.4, find the matching group in `economic_evidence`. The intervention and comparator each have an `options` list. Its zero-based `line_index` points into `cost_lines`. A single headline value may be absent when the G-BA presents several options. Check `row_source`, `row_page`, `unit`, `period_de` and the population. Keep `service_rows` and `reported_consumption` separate. `superseded_rows` preserve the earlier amounts for audit.
* When an official amendment changes a group heading, `comparison_heading_de` reflects the correction and `original_comparison_heading_de` retains the earlier wording. See [Mounjaro group d1](../data/DE/assessments/DE-GBA-2023-11-15-D-987-mounjaro.json). Treatment arms, clinical results and benefit ratings remain separate.
* Where the G-BA reports population estimates by susceptibility to different variants, see `population_estimates_by_variant`. Each scenario has its own eligibility conditions.
* For every warning ID, read the matching entry in `source_inconsistencies` before using the affected figure. Source links and corrections accompany the data. The `extraction_errors` log records corrections made by the project.

## Benefit and evidence

| Value | Interpretation |
|---|---|
| `minor` | Gering |
| `less` | Lower benefit than the comparator |
| `extent: null` | In the current data, benefit is established by law and its extent was not assessed. Check `statutory_finding`. |
| `certainty_grade: proof` | Beleg |
| `major` | Erheblich |
| `considerable` | Beträchtlich |
| `non_quantifiable` | Nicht quantifizierbar. The G-BA could not quantify the extent of benefit. |
| `added_benefit_not_proven` | Zusatznutzen nicht belegt |
| `certainty_grade: indication` | Hinweis. Here “indication” describes confidence, distinct from the treatment indication. |
| `certainty_grade: hint` | Anhaltspunkt |
| `certainty_grade: null` | No separate positive certainty grade recorded. |

A trial’s `evidence_status` records whether it was accepted for direct comparison, accepted for an indirect comparison, descriptive, supplementary or excluded. A valid comparator at study level does not guarantee that every endpoint was usable. Check the role of each result and the group’s endpoint status.

Where available, `effect` supplies the measure, estimate, confidence interval, p-value and comparison operator. Some results remain text. Check denominators, cut-offs, control arms and observation windows before comparing estimates. A patient-reported symptom score and a quality-of-life score measure different outcomes.

## Missing values and costs

- `null` indicates that the field has no recorded value. An empty list indicates that no items were retained. The accompanying reason, role or availability field explains what is known. Neither means zero.
- Read `amount` for a point estimate and `low` and `high` for a range. Check `age_strata`, `subsequent_year`, `optional_add_on` and `required_add_on` where present.
- Verify the calculation period even when the table heading refers to annual costs. Paediatric Blincyto covers a single consolidation cycle. **Adult Blincyto D-1328 covers the consolidation phase.** The revised record uses `per_patient_per_consolidation_phase` following the [G-BA calculation on pp. 16–17](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=16). Preserve the published amounts.
- Keep medicine prices, ancillary service prices and fee schedules separate. For Myqorzo check [reasons pp. 10–13](https://www.g-ba.de/downloads/40-268-13109/2026-11-19_AM-RL-XII_Aficamten_D-1321_TrG.pdf#page=10). Page 13 alone cannot establish the medicine price date.
- Verify eligibility restrictions and required background treatment in the decision. A separate row alone establishes no eligibility rule.
- The intervention may repeat for each alternative. Do not sum alternatives or add a repeated intervention cost. The adult Blincyto figure covers the blinatumomab component. Preparation fees appear separately.
- Published treatment costs and reported consumption are distinct fields. A cost table alone provides no estimate of cost effectiveness or budget impact.

## Following the source

The `rationale_evidence` list uses a one-based paragraph number. The `evidence_paths` and source-note `field_paths` are JSON Pointers with zero-based array indices. For example, `/trials/0/results/0` points to the first result in the first trial. Match each reference’s `source` to the same key under `sources` and open the indicated PDF pages. Page numbering includes the cover.

Source-note status is independent of the clinical finding. Both formats use [inconsistency policy 1.0](inconsistency-handling.md).

| Field | Use |
| --- | --- |
| `inconsistency_policy` | Version of the handling rules used for a draft. |
| `source_inconsistencies[].origin`, `level`, `action`, `scope` | Agency discrepancy, numerical level, required action and specific claim. Original note text, earlier status, handling and paths remain available. |
| `publication_check.warning_ids` | Level 3 source notes to display with the record. |
| `publication_check.review_flags` | Open source notes only. Each is level 4 in new drafts. |
| `publication_check.held_fields` | ID, JSON Pointer and precise claim for each hold or open extraction error. Exclude that claim from analysis pending review. |
| `extraction_errors[]`, `publication_check.open_error_ids` | Our own errors and unresolved IDs. Keep before and after values for corrections. Count separately from source notes. |

| Status | Interpretation |
|---|---|
| `open` | Requires a decision and appears in the review queue. |
| `documented` | The project chose how to represent the discrepancy. The original difference remains visible. |
| `verified_against_source` | An additional primary document resolved the detail, such as a publication or hearing date. |

An empty review queue does not establish human verification of a record. See [the worked example](workflow.md#worked-example) for a complete source trace.
