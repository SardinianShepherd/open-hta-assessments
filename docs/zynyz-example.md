# Zynyz (retifanlimab) · Germany

[All assessments](assessments.md) · [Original JSON](https://github.com/SardinianShepherd/open-hta-assessments/blob/a85149bfe376c4a50967c91e5310455f65816f77/data/DE/assessments/DE-GBA-2026-04-01-D-1287-zynyz.json) · [G-BA decision](https://www.g-ba.de/downloads/39-261-8046/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_BAnz.pdf) · [Written reasons](https://www.g-ba.de/downloads/40-268-12999/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_TrG.pdf)

**1 October 2026 · D-1287**

Adults receiving first-line therapy for metastatic or inoperable locally recurrent squamous cell carcinoma of the anal canal.

## What drove the decision?

The G-BA judged that the survival gain outweighed the higher discontinuation rate. Crossover and missing patient reports limited confidence to a hint of minor added benefit for the retifanlimab combination.

| Finding | Retifanlimab + carboplatin + paclitaxel | Placebo + carboplatin + paclitaxel | Source |
| --- | --- | --- | --- |
| Overall survival from randomisation | 79/154 deaths (51.3%), median 32.8 months (95% CI 25.7–44.5) | 97/154 (63.0%), median 22.2 months (95% CI 15.7–27.2) | [Decision p. 3](https://www.g-ba.de/downloads/39-261-8046/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_BAnz.pdf#page=3) |
| Treatment discontinuation due to adverse events, components unspecified | 18/154 (11.7%) | 5/154 (3.3%) | [Decision p. 5](https://www.g-ba.de/downloads/39-261-8046/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_BAnz.pdf#page=5) |

**Original rating** — *Anhaltspunkt für einen geringen Zusatznutzen* · [Decision p. 2](https://www.g-ba.de/downloads/39-261-8046/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_BAnz.pdf#page=2)

The difference in median overall survival was **10.6 months** (hazard ratio 0.73, 95% CI 0.54–0.99). The G-BA judged the improvement relevant but at most minor because the wide interval extended close to no effect. [Written reasons pp. 7–8](https://www.g-ba.de/downloads/40-268-12999/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_TrG.pdf#page=7)

> **Safety figures** — Decision p. 5 gives a risk ratio of 1.08 for grade ≥3 events, which differs from the crude ratio from the published counts. It also lists 5 control discontinuations (3.3%) with N = 154, whereas the other safety rows use 152 controls. The table preserves the figures as printed.

## Full record

Expand a section to read the published fields. Where a section shows a JSON path, the field names continue from that path. Array positions start at zero. A missing value (`null`) or an empty list (`[]`) does not mean zero. The two German cost tables retain the spacing of the extracted text.

<details>
<summary>Summary and product</summary>

| JSON field | Published value |
| --- | --- |
| `record_id` | DE-GBA-2026-04-01-D-1287 |
| `schema_version` | 0.3-gba-pilot |
| `method_revision` | 2026.2 |
| `review_status` | approved_for_publication |
| `checked_on` | 2026-12-15 |
| `summary.product` | Zynyz |
| `summary.indication` | Adults receiving first-line therapy for metastatic or inoperable locally recurrent squamous cell carcinoma of the anal canal |
| `summary.added_benefit` | minor |
| `summary.certainty` | hint |
| `summary.review_flags` | 0 |
| `summary.source_inconsistencies` | 1 |
| `summary.patient_groups` | 1 |
| `product.brand` | Zynyz |
| `product.active_substance_de` | Retifanlimab |
| `product.company` | Incyte Biosciences Germany GmbH |
| `product.metadata_source` | procedure |
| `product.active_substance` | Retifanlimab |

</details>

<details>
<summary>Authorised indication and assessed use · <code>indication</code></summary>

| JSON field | Published value |
| --- | --- |
| `disease` | Squamous cell carcinoma of the anal canal |
| `regimen` | Retifanlimab plus carboplatin and paclitaxel |
| `population` | Adults receiving first-line therapy for metastatic or inoperable locally recurrent squamous cell carcinoma of the anal canal |
| `biomarker` | `null` |
| `stage` | Metastatic or inoperable locally recurrent |
| `prior_therapy_condition` | First-line treatment |
| `approved_wording_de` | Zynyz wird in Kombination mit Carboplatin und Paclitaxel zur Erstlinienbehandlung von erwachsenen Patienten mit metastasiertem oder inoperablem lokal rezidivierendem Plattenepithelkarzinom des Analkanals (SCAC) angewendet. |
| `decision_scope_de` | Siehe neues Anwendungsgebiet laut Zulassung. |
| `authorisation_date` | 2026-03-05 |
| `indication_extension_date` | 2026-03-05 |
| `references[0].source` | decision |
| `references[0].pdf_pages[0]` | 2 |

</details>

<details>
<summary>Assessment and eligibility</summary>

| JSON field | Published value |
| --- | --- |
| `assessment.jurisdiction` | DE |
| `assessment.agency` | Gemeinsamer Bundesausschuss (G-BA) |
| `assessment.procedure` | 2026-04-01-D-1287 |
| `assessment.procedure_start` | 2026-04-01 |
| `assessment.decision_date` | 2026-10-01 |
| `assessment.decision_url` | <https://www.g-ba.de/beschluesse/8046/> |
| `assessment.scope` | New indication |
| `assessment.source_rule` | The G-BA decision, amendments and written reasons support the assessment. External links identify studies only. Unreported estimates remain blank. |
| `assessment.assessment_pathway` | orphan_magnitude |
| `assessment.historical_only` | `false` |
| `assessment.scope_label` | New indication |
| `eligibility.ema_url` | <https://www.ema.europa.eu/en/medicines/human/EPAR/zynyz> |
| `eligibility.generic` | `false` |
| `eligibility.biosimilar` | `false` |
| `eligibility.snapshot` | 2026-12-14 |

</details>

<details>
<summary>Population and comparator · <code>patient_groups[0]</code></summary>

| JSON field | Published value |
| --- | --- |
| `population` | Adults receiving first-line therapy for metastatic or inoperable locally recurrent squamous cell carcinoma of the anal canal |
| `agency_comparators` | `[]` |
| `estimated_eligible_population.low` | 430 |
| `estimated_eligible_population.high` | 700 |
| `estimated_eligible_population.note` | The G-BA considered the statutory health insurance estimate likely to be low. |
| `estimated_eligible_population.references[0].source` | decision |
| `estimated_eligible_population.references[0].pdf_pages[0]` | 6 |
| `estimated_eligible_population.references[1].source` | reasons |
| `estimated_eligible_population.references[1].pdf_pages[0]` | 9 |
| `trial_ids[0]` | POD1UM-303 |
| `lead_trial_ids[0]` | POD1UM-303 |
| `lead_trial_basis` | POD1UM-303 directly compared the first-line regimens and supplied the survival and safety results used to quantify orphan drug benefit. |
| `group_id` | DE-GBA-2026-04-01-D-1287-01 |

</details>

<details>
<summary>Committee critique and decision rationale · <code>patient_groups[0].agency_critique</code></summary>

| JSON field | Published value |
| --- | --- |
| `strengths_explicitly_endorsed[0]` | Low risk of bias at study level. |
| `limitations[0]` | Half of controls crossed over, creating high risk of bias for overall survival. |
| `limitations[1]` | Insufficient returns for symptoms, health status and quality of life. |
| `decision_drivers[0]` | Longer overall survival with an imprecise effect estimate. |
| `decision_drivers[1]` | More adverse event discontinuations did not outweigh the survival benefit. |
| `decision_rationale` | By 26 September 2025, 79/154 patients (51.3%) assigned to retifanlimab plus carboplatin and paclitaxel in POD1UM-303 had died versus 97/154 (63.0%) assigned to placebo plus chemotherapy. Median survival was 32.8 versus 22.2 months, a 10.6-month difference (hazard ratio 0.73, 95% CI 0.54–0.99, p = 0.0204). The G-BA judged the improvement relevant but at most minor because the wide interval extended close to no effect.<br><br>By 1 August 2025, 99/154 (64.3%) versus 119/154 (77.3%) had died or progressed by blinded central RECIST 1.1 review. Median progression-free survival was 9.3 versus 7.4 months (hazard ratio 0.62, 95% CI 0.47–0.81, p = 0.0002). Deaths already counted in overall survival and imaging alone determined progression. G-BA members differed on patient relevance, leaving the overall judgment unchanged.<br><br>At the September analysis, adverse events led to treatment discontinuation in 18/154 (11.7%) versus 5/154 (3.3%) as printed (risk ratio 3.55, 95% CI 1.35–9.33, p = 0.01). The decision does not specify which components had to stop. Serious events affected 73/154 (47.4%) versus 67/152 (44.1%), and grade ≥3 events affected 129/154 (83.8%) versus 125/152 (82.2%). Neither difference was significant. The G-BA counted the excess discontinuations against retifanlimab.<br><br>Despite low study-level risk of bias, 77/154 controls (50.0%) switched to retifanlimab after progression, raising the risk of bias for survival. The G-BA rejected both analyses adjusting for crossover because key assumptions could not be verified and documentation was inadequate. About 20% of EORTC QLQ-C30 symptom and EQ-5D VAS data were missing at baseline, usually over 30% from cycle 2. Poor returns also made QLQ-C30 and QLQ-ANL27 quality of life data unusable, a particular concern in palliative care.<br><br>The G-BA judged that the survival gain outweighed the higher discontinuation rate. Crossover and missing patient reports limited confidence to a hint of minor added benefit for the retifanlimab combination. |
| `accepted_for_comparative_benefit` | `true` |
| `references[0].source` | decision |
| `references[0].pdf_pages[0]` | 2 |
| `references[0].pdf_pages[1]` | 3 |
| `references[0].pdf_pages[2]` | 4 |
| `references[0].pdf_pages[3]` | 5 |
| `references[1].source` | reasons |
| `references[1].pdf_pages[0]` | 4 |
| `references[1].pdf_pages[1]` | 5 |
| `references[1].pdf_pages[2]` | 6 |
| `references[1].pdf_pages[3]` | 7 |
| `references[1].pdf_pages[4]` | 8 |
| `references[1].pdf_pages[5]` | 9 |

</details>

<details>
<summary>Evidence for the rationale · <code>patient_groups[0].agency_critique.rationale_evidence</code></summary>

| JSON field | Published value |
| --- | --- |
| `[0].paragraph` | 1 |
| `[0].role` | driver |
| `[0].topic` | Overall survival |
| `[0].evidence_paths[0]` | /trials/0/results/0 |
| `[0].references[0].source` | decision |
| `[0].references[0].pdf_pages[0]` | 3 |
| `[0].references[1].source` | reasons |
| `[0].references[1].pdf_pages[0]` | 5 |
| `[0].references[1].pdf_pages[1]` | 7 |
| `[1].paragraph` | 2 |
| `[1].role` | context |
| `[1].topic` | Radiographic progression |
| `[1].evidence_paths[0]` | /trials/0/results/1 |
| `[1].references[0].source` | decision |
| `[1].references[0].pdf_pages[0]` | 4 |
| `[1].references[1].source` | reasons |
| `[1].references[1].pdf_pages[0]` | 5 |
| `[1].references[1].pdf_pages[1]` | 6 |
| `[2].paragraph` | 3 |
| `[2].role` | tradeoff |
| `[2].topic` | Discontinuations and other harms |
| `[2].evidence_paths[0]` | /trials/0/safety/0 |
| `[2].evidence_paths[1]` | /trials/0/safety/1 |
| `[2].evidence_paths[2]` | /trials/0/safety/2 |
| `[2].references[0].source` | decision |
| `[2].references[0].pdf_pages[0]` | 5 |
| `[2].references[1].source` | reasons |
| `[2].references[1].pdf_pages[0]` | 5 |
| `[2].references[1].pdf_pages[1]` | 7 |
| `[3].paragraph` | 4 |
| `[3].role` | limitation |
| `[3].topic` | Crossover and missing patient reports |
| `[3].evidence_paths[0]` | /trials/0/results/2 |
| `[3].evidence_paths[1]` | /trials/0/patient_reported_outcomes/0 |
| `[3].references[0].source` | decision |
| `[3].references[0].pdf_pages[0]` | 4 |
| `[3].references[1].source` | reasons |
| `[3].references[1].pdf_pages[0]` | 5 |
| `[3].references[1].pdf_pages[1]` | 6 |
| `[3].references[1].pdf_pages[2]` | 7 |
| `[3].references[1].pdf_pages[3]` | 8 |
| `[4].paragraph` | 5 |
| `[4].role` | conclusion |
| `[4].topic` | Net benefit and certainty |
| `[4].evidence_paths[0]` | /patient_groups/0/hta_conclusion |
| `[4].evidence_paths[1]` | /patient_groups/0/agency_critique/limitations |
| `[4].references[0].source` | decision |
| `[4].references[0].pdf_pages[0]` | 2 |
| `[4].references[0].pdf_pages[1]` | 3 |
| `[4].references[1].source` | reasons |
| `[4].references[1].pdf_pages[0]` | 7 |
| `[4].references[1].pdf_pages[1]` | 8 |

</details>

<details>
<summary>HTA conclusion · <code>patient_groups[0].hta_conclusion</code></summary>

| JSON field | Published value |
| --- | --- |
| `rating_de` | Anhaltspunkt für einen geringen Zusatznutzen |
| `extent` | minor |
| `certainty_grade` | hint |
| `comparator` | `null` |
| `comparative_endpoint_status.mortality` | Longer overall survival. |
| `comparative_endpoint_status.morbidity` | Not assessable. |
| `comparative_endpoint_status.health_related_quality_of_life` | Not assessable. |
| `comparative_endpoint_status.adverse_effects` | More discontinuations due to adverse events. |
| `references[0].source` | decision |
| `references[0].pdf_pages[0]` | 2 |
| `references[0].pdf_pages[1]` | 3 |
| `references[0].pdf_pages[2]` | 4 |
| `references[0].pdf_pages[3]` | 5 |
| `references[1].source` | reasons |
| `references[1].pdf_pages[0]` | 4 |
| `references[1].pdf_pages[1]` | 5 |
| `references[1].pdf_pages[2]` | 6 |
| `references[1].pdf_pages[3]` | 7 |
| `references[1].pdf_pages[4]` | 8 |
| `references[1].pdf_pages[5]` | 9 |

</details>

<details>
<summary>Trial design and endpoints · <code>trials[0]</code></summary>

| JSON field | Published value |
| --- | --- |
| `trial_id` | POD1UM-303 |
| `name` | POD1UM-303 |
| `evidence_status` | accepted_direct |
| `role` | Pivotal randomised comparison. The G-BA used the September analysis including the updated adverse event data submitted during consultation and the August analysis for progression-free survival. |
| `design.phases[0]` | 3 |
| `design.randomised` | `true` |
| `design.masking` | Double-blind until progression, then unblinding for optional crossover |
| `design.single_arm` | `false` |
| `design.eligibility` | Adults with metastatic or inoperable locally recurrent squamous cell carcinoma of the anal canal. HIV and HPV infection were permitted. |
| `design.data_cutoff` | 2025-09-26 except progression-free survival on 2025-08-01 |
| `design.intervention` | Retifanlimab plus carboplatin and paclitaxel for six cycles, then retifanlimab alone in cycles 7–13 |
| `design.trial_control_arms[0]` | Placebo plus carboplatin and paclitaxel, with six cycles of chemotherapy and optional retifanlimab monotherapy after progression |
| `design.randomised_n` | 308 |
| `design.treated_n` | `null` |
| `primary_endpoints[0]` | Time from randomisation to blinded independent central review of progression by RECIST 1.1 or death |
| `secondary_endpoints` | `[]` |
| `references[0].source` | decision |
| `references[0].pdf_pages[0]` | 3 |
| `references[0].pdf_pages[1]` | 4 |
| `references[0].pdf_pages[2]` | 5 |
| `references[1].source` | reasons |
| `references[1].pdf_pages[0]` | 4 |
| `references[1].pdf_pages[1]` | 5 |
| `references[1].pdf_pages[2]` | 6 |
| `references[1].pdf_pages[3]` | 7 |
| `references[1].pdf_pages[4]` | 8 |

</details>

<details>
<summary>Clinical results · <code>trials[0].results</code></summary>

| JSON field | Published value |
| --- | --- |
| `[0].endpoint` | Overall survival from randomisation |
| `[0].population` | POD1UM-303, randomised population |
| `[0].timing` | 26 September 2025 |
| `[0].intervention` | 79/154 deaths (51.3%), median 32.8 months (95% CI 25.7–44.5) |
| `[0].control` | 97/154 (63.0%), median 22.2 months (95% CI 15.7–27.2) |
| `[0].contrast` | Hazard ratio 0.73, 95% CI 0.54–0.99, p = 0.0204. Median difference 10.6 months. |
| `[0].references[0].source` | decision |
| `[0].references[0].pdf_pages[0]` | 3 |
| `[0].references[1].source` | reasons |
| `[0].references[1].pdf_pages[0]` | 5 |
| `[0].references[1].pdf_pages[1]` | 7 |
| `[0].references[1].pdf_pages[2]` | 8 |
| `[0].group_ids[0]` | DE-GBA-2026-04-01-D-1287-01 |
| `[1].endpoint` | Progression-free survival |
| `[1].population` | POD1UM-303, randomised population |
| `[1].timing` | 1 August 2025 |
| `[1].intervention` | 99/154 events (64.3%), median 9.3 months (95% CI 7.6–12.7) |
| `[1].control` | 119/154 events (77.3%), median 7.4 months (95% CI 6.9–7.6) |
| `[1].contrast` | Hazard ratio 0.62, 95% CI 0.47–0.81, p = 0.0002. Median difference 1.9 months. |
| `[1].references[0].source` | decision |
| `[1].references[0].pdf_pages[0]` | 4 |
| `[1].references[1].source` | reasons |
| `[1].references[1].pdf_pages[0]` | 6 |
| `[1].group_ids[0]` | DE-GBA-2026-04-01-D-1287-01 |
| `[2].endpoint` | Treatment switching after progression |
| `[2].population` | POD1UM-303, randomised population |
| `[2].timing` | 26 September 2025 |
| `[2].intervention` | `null` |
| `[2].control` | 77/154 (50.0%) received retifanlimab monotherapy. The G-BA excluded the rank-preserving structural failure time and inverse probability of censoring weighting analyses. |
| `[2].contrast` | `null` |
| `[2].references[0].source` | decision |
| `[2].references[0].pdf_pages[0]` | 3 |
| `[2].references[1].source` | reasons |
| `[2].references[1].pdf_pages[0]` | 5 |
| `[2].references[1].pdf_pages[1]` | 6 |
| `[2].references[1].pdf_pages[2]` | 8 |
| `[2].group_ids[0]` | DE-GBA-2026-04-01-D-1287-01 |

</details>

<details>
<summary>Safety · <code>trials[0].safety</code></summary>

| JSON field | Published value |
| --- | --- |
| `[0].endpoint` | Serious adverse events |
| `[0].population` | POD1UM-303, denominators as printed for this endpoint |
| `[0].timing` | 26 September 2025 |
| `[0].intervention` | 73/154 (47.4%) |
| `[0].control` | 67/152 (44.1%) |
| `[0].contrast` | Risk ratio 1.08, 95% CI 0.84–1.37, p = 0.56 |
| `[0].references[0].source` | decision |
| `[0].references[0].pdf_pages[0]` | 5 |
| `[0].references[1].source` | reasons |
| `[0].references[1].pdf_pages[0]` | 5 |
| `[0].references[1].pdf_pages[1]` | 7 |
| `[0].group_ids[0]` | DE-GBA-2026-04-01-D-1287-01 |
| `[1].endpoint` | CTCAE grade ≥3 adverse events |
| `[1].population` | POD1UM-303, denominators as printed for this endpoint |
| `[1].timing` | 26 September 2025 |
| `[1].intervention` | 129/154 (83.8%) |
| `[1].control` | 125/152 (82.2%) |
| `[1].contrast` | Risk ratio 1.08, 95% CI 0.92–1.13, p = 0.72 |
| `[1].references[0].source` | decision |
| `[1].references[0].pdf_pages[0]` | 5 |
| `[1].references[1].source` | reasons |
| `[1].references[1].pdf_pages[0]` | 5 |
| `[1].references[1].pdf_pages[1]` | 7 |
| `[1].group_ids[0]` | DE-GBA-2026-04-01-D-1287-01 |
| `[2].endpoint` | Treatment discontinuation due to adverse events, components unspecified |
| `[2].population` | POD1UM-303, denominators as printed for this endpoint |
| `[2].timing` | 26 September 2025 |
| `[2].intervention` | 18/154 (11.7%) |
| `[2].control` | 5/154 (3.3%) |
| `[2].contrast` | Risk ratio 3.55, 95% CI 1.35–9.33, p = 0.01. Absolute difference 8.4 percentage points. |
| `[2].references[0].source` | decision |
| `[2].references[0].pdf_pages[0]` | 5 |
| `[2].references[1].source` | reasons |
| `[2].references[1].pdf_pages[0]` | 5 |
| `[2].references[1].pdf_pages[1]` | 7 |
| `[2].group_ids[0]` | DE-GBA-2026-04-01-D-1287-01 |

</details>

<details>
<summary>Patient-reported outcomes · <code>trials[0].patient_reported_outcomes</code></summary>

| JSON field | Published value |
| --- | --- |
| `[0].endpoint` | EORTC QLQ-C30 symptoms, functional scales and global health, EQ-5D VAS and EORTC QLQ-ANL27 |
| `[0].population` | POD1UM-303, randomised population |
| `[0].timing` | About 20% missing at baseline and usually over 30% from cycle 2 for symptom and health status measures. Insufficient returns for quality of life too. |
| `[0].intervention` | `null` |
| `[0].control` | `null` |
| `[0].contrast` | `null` |
| `[0].references[0].source` | decision |
| `[0].references[0].pdf_pages[0]` | 4 |
| `[0].references[1].source` | reasons |
| `[0].references[1].pdf_pages[0]` | 6 |
| `[0].references[1].pdf_pages[1]` | 8 |
| `[0].group_ids[0]` | DE-GBA-2026-04-01-D-1287-01 |

</details>

<details>
<summary>Publication and registry · <code>trials[0].links</code></summary>

| JSON field | Published value |
| --- | --- |
| `publication` | <https://pubmed.ncbi.nlm.nih.gov/40517007/> |
| `publication_title` | Retifanlimab with carboplatin and paclitaxel for locally recurrent or metastatic squamous cell carcinoma of the anal canal (POD1UM-303/InterAACT-2): a global, phase 3 randomised controlled trial |
| `registry_id` | NCT04472429 |
| `registry` | <https://clinicaltrials.gov/study/NCT04472429> |
| `verification_access` | registry and citation metadata |
| `use` | Bibliographic identification only. Trial populations and cut-offs can differ from the G-BA analysis. |

</details>

<details>
<summary>Additional evidence · <code>additional_evidence</code></summary>

| JSON field | Published value |
| --- | --- |
| `summary` | `null` |
| `references` | `[]` |

</details>

<details>
<summary>Costs · <code>economic_evidence[0]</code></summary>

| JSON field | Published value |
| --- | --- |
| `comparator` | `null` |
| `price_date` | 2026-07-15 |
| `unit` | per_patient_per_year |
| `intervention.name` | Retifanlimab + carboplatin + paclitaxel |
| `intervention.amount` | 176355.52 |
| `intervention.low` | `null` |
| `intervention.high` | `null` |
| `comparator_cost.name` | `null` |
| `comparator_cost.amount` | `null` |
| `comparator_cost.low` | `null` |
| `comparator_cost.high` | `null` |
| `additional_statutory_services` | No additional statutory service costs are included. Separate preparation surcharges are €1,300 for retifanlimab, €600 for carboplatin and €1,800 for paclitaxel. |
| `basis` | After statutory rebates. Published combination total. Retifanlimab treatment lasts up to one year. |
| `references[0].source` | decision |
| `references[0].pdf_pages[0]` | 6 |
| `references[0].pdf_pages[1]` | 7 |
| `references[1].source` | reasons |
| `references[1].pdf_pages[0]` | 9 |
| `group_id` | DE-GBA-2026-04-01-D-1287-01 |
| `currency` | EUR |

</details>

<details>
<summary>Cost-effectiveness and budget impact</summary>

| JSON field | Published value |
| --- | --- |
| `economic_evidence[0].cost_effectiveness.availability` | not_reported_in_gba_decision_or_reasons |
| `economic_evidence[0].cost_effectiveness.model_type` | `null` |
| `economic_evidence[0].cost_effectiveness.modelled_comparator` | `null` |
| `economic_evidence[0].cost_effectiveness.perspective` | `null` |
| `economic_evidence[0].cost_effectiveness.scenario` | `null` |
| `economic_evidence[0].cost_effectiveness.time_horizon_years` | `null` |
| `economic_evidence[0].cost_effectiveness.discount_rate_costs` | `null` |
| `economic_evidence[0].cost_effectiveness.discount_rate_effects` | `null` |
| `economic_evidence[0].cost_effectiveness.utility_sources` | `null` |
| `economic_evidence[0].cost_effectiveness.extrapolation` | `null` |
| `economic_evidence[0].cost_effectiveness.incremental_cost` | `null` |
| `economic_evidence[0].cost_effectiveness.incremental_life_years` | `null` |
| `economic_evidence[0].cost_effectiveness.incremental_qalys` | `null` |
| `economic_evidence[0].cost_effectiveness.icer` | `null` |
| `economic_evidence[0].cost_effectiveness.icer_range` | `null` |
| `economic_evidence[0].cost_effectiveness.icer_unit` | `null` |
| `economic_evidence[0].cost_effectiveness.dominance` | `null` |
| `economic_evidence[0].cost_effectiveness.threshold` | `null` |
| `economic_evidence[0].cost_effectiveness.sensitivity_analysis` | `null` |
| `economic_evidence[0].cost_effectiveness.uncertainty` | `null` |
| `economic_evidence[0].cost_effectiveness.agency_judgement` | `null` |
| `economic_evidence[0].budget_impact.availability` | not_reported_in_gba_decision_or_reasons |
| `economic_evidence[0].budget_impact.population_size` | `null` |
| `economic_evidence[0].budget_impact.uptake` | `null` |
| `economic_evidence[0].budget_impact.time_horizon_years` | `null` |
| `economic_evidence[0].budget_impact.annual_net_cost` | `null` |
| `economic_evidence[0].budget_impact.cumulative_net_cost` | `null` |
| `economic_evidence[0].budget_impact.assumptions` | `null` |

</details>

<details>
<summary>Consumption and costing assumptions · <code>reported_consumption</code></summary>

[Check the original layout on pages 10–11](https://www.g-ba.de/downloads/40-268-12999/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_TrG.pdf#page=10)

| JSON field | Published value |
| --- | --- |
| `source` | reasons |
| `note` | Costing assumptions only. Text extracted from the German consumption section. Check the original PDF for column alignment, superscripts and footnotes. |
| `pages[0].pdf_page` | 10 |
| `pages[1].pdf_page` | 11 |
| `references[0].source` | reasons |
| `references[0].pdf_pages[0]` | 10 |
| `references[0].pdf_pages[1]` | 11 |

**`pages[0].table_layout_de`**

```text
Verbrauch:
Für die Kostendarstellung werden nur die Dosierungen des Regelfalls betrachtet.
Patientenindividuelle Dosisanpassungen, z.B. aufgrund von Nebenwirkungen oder
Komorbiditäten, werden bei der rechnerischen Darstellung der Jahrestherapiekosten nicht
berücksichtigt.
Bei Dosierungen in Abhängigkeit von Körpergewicht (KG) oder Körperoberfläche (KOF)
wurden die durchschnittlichen Körpermaße aus der amtlichen Repräsentativstatistik
„Mikrozensus 2025 – Körpermaße der Bevölkerung“ zugrunde gelegt (durchschnittliche
Körpergröße: 1,73 m, durchschnittliches Körpergewicht: 78,3 kg). Hieraus berechnet sich eine
Körperoberfläche von 1,92 m² (Berechnung nach Du Bois 1916) 3.
Die Berechnung der Dosierung nach Ziel-AUC von Carboplatin erfolgt mithilfe der Calvert-
Formel und der Abschätzung der Nierenfunktion mit der Cockcroft-Gault-Gleichung unter
Heranziehung der Durchschnittsgröße (Frauen: 166 cm, Männer: 179 cm), des
Durchschnittsgewichts (Frauen 69,7 kg, Männer 86,5 kg) und des Durchschnittsalters von
Frauen und Männern in Deutschland im Jahr 2024 (Frauen: 46,2 Jahre, Männer: 43,5 Jahre)4
und der mittleren Norm-Serumkreatininkonzentration (Frauen: 0,75 mg/dl, Männer: 0,9
mg/dl). 5
Der aus diesen Dosierungen für Frauen (AUC 5 = 639,6 mg) und Männer (AUC 5 = 769,1 mg)
gebildete Mittelwert (AUC 5 = 704,4 mg) wurde als Berechnungsgrundlage zur Ermittlung der
Kosten für Carboplatin herangezogen.
    Bezeichnung der   Dosierung/ Dosis/    Verbrauch nach              Behand-    Jahresdurchschnitts-
    Therapie          Anwendung Patientin Wirkstärke/                  lungstage/ verbrauch nach
                                 bzw.      Behandlungstag              Patientin Wirkstärke
                                 Patient/                              bzw.
                                 Behand-                               Patient/
                                 lungstage                             Jahr

    Zu bewertendes Arzneimittel


3
  Gesundheitsberichterstattung des Bundes. Durchschnittliche Körpermaße der Bevölkerung (2025, beide
  Geschlechter) www.gbe-bund.de
4
  Bundesinstitut für Bevölkerungsforschung, Durchschnittsalter der Bevölkerung in Deutschland (1871-2021)
  https://www.bib.bund.de/DE/Fakten/Fakt/B19-Durchschnittsalter-Bevoelkerung-ab-1871.html
5
  DocCheck Flexikon – Serumkreatinin, URL: https://flexikon.doccheck.com/de/Serumkreatinin [letzter Zugriff
  am: 15.7.2026]
```

**`pages[1].table_layout_de`**

```text
 Bezeichnung der          Dosierung/ Dosis/    Verbrauch nach     Behand-    Jahresdurchschnitts-
 Therapie                 Anwendung Patientin Wirkstärke/         lungstage/ verbrauch nach
                                     bzw.      Behandlungstag     Patientin Wirkstärke
                                     Patient/                     bzw.
                                     Behand-                      Patient/
                                     lungstage                    Jahr

 Retifanlimab in Kombination mit Carboplatin und Paclitaxel
Retifanlimab                500 mg     500 mg      1 x 500 mg           13                13 x 500 mg
                                                   1 x 600 mg                             6 x 600 mg
                            AUC 5 =
Carboplatin                            704,4 mg         +                 6                    +
                           704,4 mg
                                                   1 x 150 mg                             6 x 150 mg
                                                   1 x 100 mg                             18 x 100 mg
                          80 mg/m² =
Paclitaxel                             153,6 mg         +               18                      +
                           153,6 mg
                                                   2 x 30 mg                               36 x 30 mg
```

</details>

<details>
<summary>Reimbursement · <code>reimbursement</code></summary>

| JSON field | Published value |
| --- | --- |
| `availability` | separate_funding_decision_not_checked |
| `authority` | `null` |
| `status` | `null` |
| `covered_population` | `null` |
| `conditions` | `null` |
| `decision_date` | `null` |
| `effective_date` | `null` |
| `review_date` | `null` |
| `references` | `null` |

</details>

<details>
<summary>Source notes and corrections</summary>

| JSON field | Published value |
| --- | --- |
| `inconsistency_policy` | 1.0 |
| `source_inconsistencies[0].issue` | POD1UM-303 severe event ratio and discontinuation denominator |
| `source_inconsistencies[0].note` | Decision p. 5 gives a risk ratio of 1.08 for grade ≥3 events, which differs from the crude ratio from the published counts. It also lists 5 control discontinuations (3.3%) with N = 154, whereas the other safety rows use 152 controls. |
| `source_inconsistencies[0].handling` | Keep the printed effect measure, discontinuation count and percentages. A crude calculation cannot establish the analysis method. |
| `source_inconsistencies[0].field_paths[0]` | /trials/0/safety/1 |
| `source_inconsistencies[0].field_paths[1]` | /trials/0/safety/2 |
| `source_inconsistencies[0].references[0].source` | decision |
| `source_inconsistencies[0].references[0].pdf_pages[0]` | 5 |
| `source_inconsistencies[0].references[1].source` | reasons |
| `source_inconsistencies[0].references[1].pdf_pages[0]` | 7 |
| `source_inconsistencies[0].id` | DE-GBA-2026-04-01-D-1287-S01 |
| `source_inconsistencies[0].category` | clinical |
| `source_inconsistencies[0].status` | documented |
| `source_inconsistencies[0].previous_status` | open |
| `source_inconsistencies[0].previous_handling` | Retain the printed ratio, percentages and endpoint-specific denominators pending review. |
| `source_inconsistencies[0].previous_field_paths[0]` | /trials/0/safety/1 |
| `source_inconsistencies[0].previous_field_paths[1]` | /trials/0/safety/2 |
| `source_inconsistencies[0].origin` | source_inconsistency |
| `source_inconsistencies[0].level` | 3 |
| `source_inconsistencies[0].action` | warning |
| `source_inconsistencies[0].scope` | POD1UM-303 severe event ratio and discontinuation denominator |
| `source_inconsistencies[0].input_sha256` | `d48861934000d0a4246be3ea3a241e67b22c8df3c4323e5959c66f444e1b38a1` |
| `extraction_errors` | `[]` |

</details>

<details>
<summary>Publication checks · <code>publication_check</code></summary>

| JSON field | Published value |
| --- | --- |
| `review_flags` | `[]` |
| `human_source_verification` | pending |
| `released` | `false` |
| `publication_approved_on` | 2026-12-15 |
| `independent_ai_review` | Group count, German rating, extent and certainty reconciled with a separate extraction from the G-BA documents. |
| `clinical_claim_review` | pending_full_verification |
| `held_fields` | `[]` |
| `warning_ids[0]` | DE-GBA-2026-04-01-D-1287-S01 |
| `open_error_ids` | `[]` |

</details>

<details>
<summary>Source documents · <code>sources</code></summary>

| JSON field | Published value |
| --- | --- |
| `procedure.url` | <https://www.g-ba.de/bewertungsverfahren/nutzenbewertung/1334/> |
| `procedure.sha256` | `5a5970f6fe8cfe02311f096d6a3d127ec3c7191692a74c13f6737aacde9e5996` |
| `decision.url` | <https://www.g-ba.de/downloads/39-261-8046/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_BAnz.pdf> |
| `decision.sha256` | `43adcc366d83e54b415e75ecc3f3c2fb1c8643071c85567eb68dac7107ba5035` |
| `decision.pages` | 7 |
| `reasons.url` | <https://www.g-ba.de/downloads/40-268-12999/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_TrG.pdf> |
| `reasons.sha256` | `fa2887858cade19dd2ffd97f8a20a3d19c4833e180e15aa6a93cbaac1a5d2a5c` |
| `reasons.pages` | 13 |

</details>

This example uses the [15 December 2026 snapshot](https://github.com/SardinianShepherd/open-hta-assessments/blob/a85149bfe376c4a50967c91e5310455f65816f77/data/DE/assessments/DE-GBA-2026-04-01-D-1287-zynyz.json). Independent human verification of the source documents is pending. [Read the field definitions](data-dictionary.md).
