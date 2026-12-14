# How the assessments are produced

[Overview](../README.md) · [Field guide](data-dictionary.md) · [Source register](source-inconsistencies.md)

The pilot asks one question per patient group. What did the G-BA conclude about this treatment, against which comparator, and what evidence led to that finding?

## Agent architecture

```mermaid
flowchart TD
    A["G-BA procedure, decision and written reasons"] --> B["Collect files and record source hashes"]
    B --> C["Extract by indication and patient group"]
    B --> D["Independent review of the originals"]
    B --> E["Check trial publications and registries"]
    C --> F["Compare findings and check sources"]
    D --> F
    E --> F
    F --> G{"Evidence supports the field?"}
    G -->|Yes| H["Write the rationale and link the evidence"]
    G -->|Unclear| I["Leave the field blank or log conflicting sources"]
    I --> H
    H --> J["Validate records and build the index"]
    J --> P["Maintainer review and publication approval"]
    P --> K["Published pilot"]
    K --> L["Independent human review against the source pages"]
    L --> M["Source-verified release"]
```

In this pilot, software handled document collection and repeatable checks. AI agents handled extraction and review. The coordinator also performed extraction on one case, reconciled findings and edited the rationales. The maintainer reviewed the ten public pilot summaries and approved publication on 15 December 2026. Independent human verification against the source pages remains pending.

| Role | Input and task | Output and limits |
|---|---|---|
| Collector | Locate the completed procedure, decision, reasons and supporting documents. Record document versions and page counts. | A local source set. The public dataset links to the official PDFs and records their hashes. |
| Extraction agents | Read the materials for assigned indications. Separate patient groups, comparators, analysis sets, outcomes and cost alternatives. | Structured drafts. An applicant’s proposal alone cannot establish the agency finding. |
| Independent assessment reviewer | Read the agency documents without seeing the extraction drafts. Identify the groups, comparator, exact rating, key reasons, studies and costs. | A second source-based account for comparison. This is an independent AI pass, not independent human review. |
| Publication reviewer | Check trial identity, population, analysis set, dates and results using the accessible paper or registry. | Bibliographic links and an access label. A broader cohort or later follow-up cannot replace the analysis used by the G-BA. |
| Coordinator and rationale writer | Resolve differences at the cited source pages. Explain the clinical trade-offs and link each paragraph to the relevant fields. | One draft per assessed indication. Unresolved questions stay visible. |
| Validation software | Check record links, study roles, page bounds, review status and selected numerical statements. | A reproducible index and register. Software cannot decide clinical relevance. |
| Project maintainer | Review the summaries and decide whether to publish them. | Publication approval and date for each approved record. |
| Independent human reviewer | Verify each claim against the original document and record corrections. | Required for a source-verified release. |

The repository includes the data and public validation scripts. Recreating the entire extraction run also requires the source materials and separate agent passes.

## Which sources control each field?

| Field | Controlling source |
|---|---|
| Population, appropriate comparator, rating and headline costs | The G-BA’s final decision, or *Beschluss*. |
| Acceptance of a study or analysis, weighting, limitations and confidence | The written reasons, or *Tragende Gründe*, interpreted alongside the decision. |
| Trial publication and registry links | The identified paper or registry. A link alone does not establish which trial results informed the decision. |
| Conflicting administrative dates | The dated original assessment or hearing transcript where available. Both original statements remain traceable. |

A manufacturer’s analysis enters the assessment only when the G-BA adopts it or demonstrably uses it. A rejected trial can explain an evidence gap. Its numerical outcomes remain empty. Supplementary results shown by the agency are labelled separately.

Where two agency documents differ, the record retains the published figure and documents the choice. For instance, the annual intensive chemotherapy total for adult Blincyto remains the official amount even though the treatment stages add to a different sum. The [source register](source-inconsistencies.md) links to both passages. Numbers in costing tables describe economic assumptions and should never be used as prescribing instructions.

## Worked example

Open the [adult Blincyto record](../data/DE/assessments/DE-GBA-2026-06-01-D-1328-blincyto.json). The G-BA assessed newly diagnosed adults undergoing consolidation for Philadelphia chromosome-negative, CD19-positive B-cell precursor acute lymphoblastic leukaemia.

1. **Read the question.** The G-BA accepted the E1910 chemotherapy arm as sufficiently representative of German GMALL consolidation. The study compared blinatumomab alternating with chemotherapy against chemotherapy alone. See the [reasons, pages 9–10](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=9).
2. **Follow a claim.** The second rationale paragraph links to `/trials/0/results/0`. By 23 June 2023, 30 of 152 participants (19.7%) in the intervention arm and 53 of 134 (39.6%) in the comparator arm had died. The overall survival hazard ratio was 0.47 (95% CI 0.30–0.74, p < 0.001). These proportions are observed events at the cut-off. The hazard ratio uses time to death. See the [decision, page 5](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=5).
3. **Check the harms separately.** The treated safety population had different denominators and unequal median observation times of 8.9 and 5.3 months. Severe neurological toxicity occurred in 42/147 (28.6%) versus 14/128 (10.9%), with a risk ratio of 2.65 (95% CI 1.52–4.62, p < 0.001). See the [decision, page 7](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=7) and [reasons, pages 11–13](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=11).
4. **Read the judgment.** The survival gain and fewer relapses or deaths outweighed the neurological harm. Non-random assignment of some participants, age limits and gaps in outcome assessment reduced confidence. The conclusion was a hint of considerable added benefit. See the [reasons, pages 13–14](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=13).

## Checks and limits

The first batch compared the extracted number of groups, German verdict, extent, confidence, study list, population estimates and published costs against an independent review. The source checks included three text readings of each decision PDF. Those readings test robustness to document layout. They do not constitute three independent clinical assessments.

The [public checks](../scripts/catalog.py) run offline. They test the included files, including paragraph links, selected numerical conventions and page bounds. Verifying that an estimate belongs to the correct endpoint and population requires reading the original source. A passing check cannot settle that question.

For subsequent batches, keep previous versions and repeat the same checks. Add test cases for new study designs, different subgroup conclusions or recurring mistakes. Retain the agency’s exact language when expanding to other jurisdictions.
