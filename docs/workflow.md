# How the assessments are produced

[Overview](../README.md) · [Field guide](data-dictionary.md) · [Source register](source-inconsistencies.md)

**Method 2026.2 · Germany · 15 December 2026**

A record answers one question per G-BA patient group. Against which comparator did the agency assess the medicine, which results influenced its judgment and how certain was that judgment?

## Agent architecture

```mermaid
flowchart TD
    A["Collector · procedure ID and versioned G-BA files"] --> B["Clinical extraction by group"]
    A --> C["Independent source reviewer · no draft"]
    A --> D["Economic reviewer · table and calculation period"]
    A --> E["Publication reviewer · separate study log"]
    B --> F["Coordinator · reconcile groups and results"]
    C --> F
    D --> F
    E -. "Flag external differences only" .-> F
    F --> Q{"Coordinator · identify discrepancy origin"}
    Q -->|Extraction error| K
    Q -->|Source discrepancy| R["Audit, apply amendment, warn or hold"]
    Q -->|Consistent| G["Rationale writer · cited findings only"]
    R -->|Levels 1 to 3| G
    R -->|Level 4| L
    K --> F
    G --> H["Independent claim reviewer · six checks"]
    H --> I{"Software · review complete and sources match?"}
    I -->|No| J{"One correction available?"}
    J -->|Yes| K["Revise affected fields and recheck"]
    J -->|No| L["Hold this record and continue the batch"]
    I -->|Yes| M["Human verification against original pages"]
    M --> N["Maintainer checks exact revision and approves publication"]
```

This diagram specifies the process for new drafts. The original pilot followed an earlier sequence. The coordinator checks handoffs. It cannot supply a missing clinical fact. A source-first assessment and a subsequent review of the draft serve separate purposes. The first lets the reviewer form a judgment before seeing the draft. The second can catch unsupported wording introduced during summarisation.

| Role | Receives | Returns |
| --- | --- | --- |
| Collector | One G-BA procedure number and date | Procedure page, decision, reasons and applicable amendments with URLs, page counts and SHA-256 hashes |
| Clinical extractor | A fresh packet for one indication | Groups, agency comparators, study roles, actual controls, populations, estimates, timing and source pages |
| Independent source reviewer | The same originals without the draft or another agent's answers | Separate account of groups, accepted evidence, comparator, original rating, magnitude, certainty and reasons |
| Economic reviewer | Cost table plus the calculation section and amendments | Headline amounts, costing period, actual course, components, date and fee schedule for each component |
| Publication reviewer | Registry and paper IDs, matching cohorts, dates and analyses | Separate access and discrepancy log. No journal-only replacements in the assessment |
| Coordinator | Independent accounts and document versions | Reconciled facts, unresolved differences and the original and proposed values of changed fields |
| Rationale writer | Reconciled facts for one group | Short drivers and prose linked to endpoint objects, result estimates and physical PDF pages |
| Claim reviewer | Original pages first, then the exact draft | Review of the six controls below, with evidence, JSON paths and corrections or holds. The author cannot sign off their own draft |
| Validation software | Draft, versioned evidence and reviewer outputs | Missing or stale handoffs, broken links, inconsistent values, review queue and counts |
| Human reviewer and maintainer | Draft, change history and source pages | Independent verification of each assertion, then separate dated permission for the exact revision |

## Six controls before sign-off

1. **Endpoint interpretation.** Check each endpoint, trial, domain and observation time separately. Distinguish an uncollected outcome, an unusable comparison, an excluded analysis, a supplementary result and a statistically inconclusive effect. Only label an endpoint primary or secondary if the source explicitly assigns the role. For [Myqorzo](https://www.g-ba.de/downloads/40-268-13109/2026-11-19_AM-RL-XII_Aficamten_D-1321_TrG.pdf#page=7), maximum exercise time had different protocols. SEQUOIA-HCM lacked HCMSQ, symptom PGIC, PGIS and Borg exertion. Its general-health PGIC measured a different concept.
2. **Observation and isolation.** Use a fresh context per procedure, with a separate group identifier for every outcome. Confirm follow-up, cut-off, exposure and ascertainment for each arm. A hazard ratio alone cannot explain why the model was used. Paediatric Blincyto uses treatment start to treatment end plus 30 days. The adult medians of 8.9 and 5.3 months belong to D-1328.
3. **Pricing dates.** Compare the decision, calculation text, drug table, additional services and amendments. Retain separate medicine, service pack and fee schedule dates. A difference between components is context. A conflict within a component needs a source note with both pages. For Myqorzo the September 2026 drug basis differs from the September 2025 and Q3 2025 service inputs.
4. **Methods and populations.** Require explicit support for models, stratification, time origin and exposure definitions. Keep enrolled, randomised, treated, analysed and endpoint-specific counts separate. In adult Blincyto the safety denominators are 147 and 128. Their sum cannot establish a dose criterion. Record the survival definition from randomisation and the allocation exception separately.
5. **Cost period.** Check the table heading against the actual calculation. Preserve a finite course within an annual estimate when the agency explicitly uses one course per year. Where the agency explicitly excludes annualisation, use its actual period. The adult Blincyto result covers a consolidation phase, the paediatric one a single consolidation cycle. Do not rescale agency amounts.
6. **Comparator interpretation.** Keep agency strategy, trial controls, cost rows and required background treatments separate. Record price components and actual eligibility constraints. Do not infer mutual exclusivity. Do not add repeated intervention costs across rows. In haemophilia B the G-BA requires access to on-demand treatment for bleeds regardless of the selected strategy.

## Which sources control each field?

| Field | Controlling evidence |
| --- | --- |
| Scope, comparators, German rating and headline figures | Final G-BA decision and any applicable amendment. Retain the date, effect and scope of the amendment |
| Evidence selection, interpretation and costing assumptions | Written reasons with the matching decision tables and footnotes |
| Administrative metadata | Official procedure register. Resolve conflicting dates with the dated original where available |
| External analysis | Publication or registry in the separate study audit. Record the level of access |

Include a manufacturer's claim only where the G-BA expressly adopts or uses it. For rejected studies retain the reason for rejection and leave comparative estimates empty. Never manufacture a reason, exposure count, grade threshold or cost assumption to complete a field. Keep reimbursement separate from added benefit.

## Corrections and publication

Preserve the input, the method revision, the source hashes and the original field values. Route an unsupported extraction to a correction log. Route inconsistent official statements to `source_inconsistencies`, including the competing statements, both pages, affected paths and proposed handling. Apply [inconsistency policy 1.0](inconsistency-handling.md) to each note separately. Display warnings in the reader, retain amended fields and hold unresolved claims from analysis. Every open extraction error or manual hold blocks release of the record. Track a journal discrepancy separately. Do not count a flag twice.

On the first failed check, return only the affected record for correction. Recheck its group, related results, narrative, cost entries and notes. Hold unresolved cases after that correction and continue the remaining records. Changed content requires a new review. An empty queue, matching model outputs or a successful script cannot grant human verification or publication approval.

## Worked example

For [adult Blincyto](../data/DE/assessments/DE-GBA-2026-06-01-D-1328-blincyto.json), follow the underlying evidence from the G-BA.

- [Reasons pp. 9–11](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=9) describe some non-random assignments and define overall and relapse-free survival from randomisation. The exact handling of the non-randomised subset's time origin is unspecified.
- [Decision p. 5](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=5) reports 30/152 versus 53/134 deaths, HR 0.47, 95% CI 0.30–0.74, p < 0.001. The ratio and the event proportions are different measures.
- [Decision pp. 6–7](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=6) reports severe neurological toxicity in 42/147 versus 14/128, RR 2.65, 95% CI 1.52–4.62, p < 0.001. The G-BA weighed this disadvantage against better survival and fewer relapses or deaths and found a hint of considerable added benefit.
- [Reasons pp. 16–17](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=16) describe one to four blinatumomab cycles, excluding later phases. Retain the official amounts and identify the calculation period.

## Running a batch

Use the date of the final G-BA decision for the reporting year. For new batches, order final procedures by descending decision date and then descending numeric procedure code. Keep ten indications per batch and preserve the last partial batch. Retain any existing batch assignments and log later additions separately. Count groups within an indication. Distinguish reassessments from duplicates and attach corrections to the procedure they modify. Exclude generics and biosimilars, retain originator biologics and flag unclear product status for review.

Record each candidate, inclusion decision, exclusion reason and held item. Compare the count of eligible procedures with the distinct drafts, list missing IDs and report the cutoff. Recheck the reference examples when the extraction instructions, model or source layout changes. Use fresh contexts and record versions. A recurring error should lead to a new regression example and a review of affected records.

## Publication history

The 2026 collection covers decisions through 15 December 2026. The maintainer approved 102 of 120 assessments for publication on that date. The update adds 92 assessments and revises the ten pilot files at their existing URLs. The published records include 11 audit notes, five official amendments and 70 warnings. The remaining 18 assessments have 20 unresolved level 4 issues.

The [Tavneos assessment](../data/DE/assessments/DE-GBA-2025-09-15-D-1232-tavneos.json) remains in the 2026 decision history. The [G-BA revoked it on 17 September 2026](https://www.g-ba.de/beschluesse/8021/). Exclude records with `historical_only` set to `true` when analysing current decisions.

On 15 December 2026 the maintainer also authorised publication of the 2023–2025 summaries. Each procedure with an open level 4 claim remains private, including any other groups in that procedure.

| Decision year | Inventory | Published | Held | Published patient groups |
| --- | ---: | ---: | ---: | ---: |
| 2025 | 132 | 126 | 6 | 198 |
| 2024 | 115 | 97 | 18 | 135 |
| 2023 | 119 | 109 | 10 | 157 |
| **Total** | **366** | **332** | **34** | **490** |

These 38 batches had 302 source notes. The 332 public summaries contain 13 audit notes, one applied amendment and 203 warnings. For [Mounjaro group d1](../data/DE/assessments/DE-GBA-2023-11-15-D-987-mounjaro.json), the [G-BA amendment on page 5](https://www.g-ba.de/downloads/39-261-6794/2024-09-10_AM-RL-XII_Tirzepatid_D-987_BAnz.pdf#page=5) corrected the intervention heading to tirzepatide plus insulin glargine. Both versions are retained. Three separate corrections to page links appear in the extraction logs. The 39 unresolved source notes affect 34 procedures and remain in private review.

The 2020–2022 publication covers 341 procedures and 533 patient groups. The maintainer approved the summaries on 15 December 2026. This collection includes procedures with no discrepancies and those with levels 1–3. The 15 procedures containing a level 4 hold remain outside the public dataset, including any lower-level notes in those procedures.

The project used archived G-BA documents, separate clinical and cost extraction, bibliographic checks, a second reading of the benefit findings and targeted review. The publication checks compared the approved drafts with the exported clinical and cost fields, checked source file digests and page references and matched ratings and amounts to cited pages. These checks cannot establish that every reported number belongs to the correct arm, endpoint or time point. The full independent handoff and human verification of each claim remain pending.

The target workflow above reserves a fully verified release for records that have completed those checks. Maintainer-approved summaries can be read publicly while `human_source_verification` is pending and `released` remains false. The [index](../data/index.json) reports publication approval and source verification separately.

## Version and limits

The pilot used AI-assisted extraction, a separate source review and coordinator reconciliation. The coordinator also extracted one case and edited rationales. Repeated PDF readings tested layout sensitivity. Independent human verification remains pending. The revised pilot files follow inconsistency policy 1.0. The adult Blincyto record now uses the consolidation phase as the cost period and retains the G-BA’s published amounts.

Clinical review, costing judgments and evidence collection involve separate agents. The [catalogue](../scripts/catalog.py) and [rationale checks](../scripts/check_rationales.py) test links, page ranges, statuses and selected numerical statements. For edited summaries, the [offline PDF scanner](../scripts/source_review.py) checks the original file hashes and looks for the rating and cost figures on the cited pages. The [handoff checker](../scripts/source_review.cjs) checks file hashes, group coverage, review entries and a small set of known wording problems. Reviewers still check the actual report pages and every cost component. A number on the right page can still belong to the wrong row. The [source review skill](../.agents/skills/hta-source-review/SKILL.md) explains how to run and interpret the checks.
