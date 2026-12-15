# Source inconsistencies

434 documented choices · 19 notes verified against primary documents · 0 open questions

The entries below come from the indication files. A documented choice records how the project handled a difference. Only the agency can confirm the cause or issue a correction. Economic quantities are costing assumptions.

[Handling policy](inconsistency-handling.md) · [All assessments](assessments.md)

Policy 1.0 covers 51 audit notes, 10 official amendments and 392 warnings in the public data. Procedures held for manual review are excluded.

## Clinical definitions

### Lynparza · Adults with HER2-negative locally advanced or metastatic breast cancer and a germline BRCA1/2 mutation, previously treated with an anthracycline and a taxane in the neoadjuvant, adjuvant or metastatic setting or unsuitable for them. Hormone receptor-positive disease must have progressed during or after endocrine therapy unless endocrine treatment was unsuitable. · L3 · warning · Event severity threshold

**Safety result or definition**

Decision pp. 4–5 label severe adverse events as CTCAE grade ≥3. Decision p. 6 and Reasons pp. 8–9 describe grades 3 or 4. Retain the published table label with estimates and use the agency’s qualitative severity assessment in the rationale.

Retain the study-specific definition and the differing table label. Do not pool across grade definitions without checking the source.

[JSON](../data/DE/assessments/DE-GBA-2019-07-15-D-459-lynparza.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4134/2020-01-16_AM-RL-XII_Olaparib_D-459_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-4134/2020-01-16_AM-RL-XII_Olaparib_D-459_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4134/2020-01-16_AM-RL-XII_Olaparib_D-459_BAnz.pdf#page=6) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-6287/2020-01-16_AM-RL-XII_Olaparib_D-459-TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-6287/2020-01-16_AM-RL-XII_Olaparib_D-459-TrG.pdf#page=9)

### Ultomiris · Adults with paroxysmal nocturnal haemoglobinuria with symptomatic high disease activity or clinical stability on eculizumab for at least six months · L3 · warning · Evidence definition

**Study name or treatment assignment**

Reasons p. 5 lists transfusion avoidance as both co-primary and secondary in study 301. Preserve the explicit co-primary designation alongside LDH normalisation.

Keep the assessment-specific meaning and limitations. Do not extend the finding to another endpoint or subgroup.

[JSON](../data/DE/assessments/DE-GBA-2019-08-01-D-463-ultomiris.json) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-6320/2020-02-06_AM-RL-XII_Ravulizumab_D-463_TrG.pdf#page=5)

### Dovato · Adults and adolescents aged at least 12 years weighing at least 40 kg with HIV-1 and no known or suspected resistance to integrase inhibitors or lamivudine · L3 · warning · Evidence definition

**Clinical source discrepancy**

Reasons p. 10 describes primary virological failure as HIV-1 RNA above 50 copies/mL. Decision pp. 8–9 use at least 50 copies/mL for the week 48 failure tables. Preserve the distinct definitions.

Keep the assessment-specific meaning and limitations. Do not extend the finding to another endpoint or subgroup.

[JSON](../data/DE/assessments/DE-GBA-2019-08-01-D-465-dovato.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-4157/2020-02-06_AM-RL-XII_Dolutegravir-Lamivudin_D-465_BAnz.pdf#page=8) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-4157/2020-02-06_AM-RL-XII_Dolutegravir-Lamivudin_D-465_BAnz.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-6322/2020-02-06_AM-RL-XII_Dolutegravir-Lamivudin_D-465_TrG.pdf#page=10)

### Dovato · Adults and adolescents aged at least 12 years weighing at least 40 kg with HIV-1 and no known or suspected resistance to integrase inhibitors or lamivudine · L3 · warning · Qualitative interpretation

**Safety result or definition**

Decision p. 6 reports a pooled risk ratio of 0.80 (95% CI 0.65–0.99), p = 0.038 for nervous system disorders. Reasons p. 9 identifies only nasopharyngitis, arthralgia and nausea as significant specific adverse events. Retain the G-BA interpretation and flag the additional table finding.

Retain the G-BA conclusion and the distinction between usable, supplementary and excluded findings. Do not derive another decision driver.

[JSON](../data/DE/assessments/DE-GBA-2019-08-01-D-465-dovato.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4157/2020-02-06_AM-RL-XII_Dolutegravir-Lamivudin_D-465_BAnz.pdf#page=6) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-6322/2020-02-06_AM-RL-XII_Dolutegravir-Lamivudin_D-465_TrG.pdf#page=9)

### Waylivra · Adults with genetically confirmed familial chylomicronaemia syndrome at high risk of pancreatitis despite diet and triglyceride-lowering treatment · L3 · warning · Conflicting source counts or summaries

**Safety result or definition**

Reasons p. 5 reports placebo treatment discontinuation in 5.9% in the pain discussion. Reasons p. 8 reports one placebo discontinuation (3.0%) in the certainty assessment. Reasons p. 4 notes a withdrawal before dosing. Keep these statements separate and use the adverse-event discontinuations from Decision pp. 6–7.

Keep each decision’s own supported figures and context. Do not reconcile separate analyses by calculating a replacement.

[JSON](../data/DE/assessments/DE-GBA-2019-08-15-D-469-waylivra.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4178/2020-02-20_AM-RL-XII_Volanesorsen_D-469_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-4178/2020-02-20_AM-RL-XII_Volanesorsen_D-469_BAnz.pdf#page=7) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-6370/2020-02-20_AM-RL-XII_Volanesorsen_D-469_TrG.pdf#page=4) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-6370/2020-02-20_AM-RL-XII_Volanesorsen_D-469_TrG.pdf#page=5) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-6370/2020-02-20_AM-RL-XII_Volanesorsen_D-469_TrG.pdf#page=8)

### Kalydeco · People aged 6 years or older with cystic fibrosis, the G551D gating mutation in CFTR and body weight of at least 25 kg · L3 · warning · Evidence definition

**Clinical source discrepancy**

Decision p. 12 groups health perceptions with quality-of-life gains below 70% predicted FEV1. Decision pp. 9–10 and Reasons pp. 12–13 show this subgroup analysis for physical functioning and vitality and report health perceptions from age 14. Present the separate analyses.

Keep the assessment-specific meaning and limitations. Do not extend the finding to another endpoint or subgroup.

[JSON](../data/DE/assessments/DE-GBA-2019-09-01-D-431-kalydeco.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-4169/2020-02-20_AM-RL-XII_Ivacaftor_D-431_BAnz.pdf#page=9) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-4169/2020-02-20_AM-RL-XII_Ivacaftor_D-431_BAnz.pdf#page=10) · [Decision p. 12](https://www.g-ba.de/downloads/39-261-4169/2020-02-20_AM-RL-XII_Ivacaftor_D-431_BAnz.pdf#page=12) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-6360/2020-02-20_AM-RL-XII_Ivacaftor_D-431_TrG.pdf#page=12) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-6360/2020-02-20_AM-RL-XII_Ivacaftor_D-431_TrG.pdf#page=13)

### Cyramza · Adults with advanced or inoperable hepatocellular carcinoma, serum AFP ≥400 ng/mL and prior sorafenib, without curative intent and unsuitable for locoregional therapy · L3 · warning · Numerical inconsistency

**Check reported estimate against table**

Decision pp. 7–8 report 31 events (11.7%) among 316 patients for the pooled injury category, inconsistent with the separate counts of 11 and 26. Omit this disputed estimate.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2019-09-01-D-474-cyramza.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-4168/2020-02-20_AM-RL-XII_Ramucirumab_D-474_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-4168/2020-02-20_AM-RL-XII_Ramucirumab_D-474_BAnz.pdf#page=8)

### Cyramza · Adults with advanced or inoperable hepatocellular carcinoma, serum AFP ≥400 ng/mL and prior sorafenib, without curative intent and unsuitable for locoregional therapy · L3 · warning · Event severity threshold

**Safety result or definition**

Decision p. 6 labels the severe event total grades 3 or 4 while Reasons p. 7 uses grade ≥3. Preserve the qualitative assessment and use separate serious event data.

Retain the study-specific definition and the differing table label. Do not pool across grade definitions without checking the source.

[JSON](../data/DE/assessments/DE-GBA-2019-09-01-D-474-cyramza.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4168/2020-02-20_AM-RL-XII_Ramucirumab_D-474_BAnz.pdf#page=6) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-6359/2020-02-20_AM-RL-XII_Ramucirumab_D-474_TrG.pdf#page=7)

### Kalydeco · People aged 12 years and older with cystic fibrosis homozygous for the F508del CFTR mutation · L3 · warning · Qualitative interpretation

**Safety result or definition**

Decision pp. 11–12 withhold the indirect serious adverse event estimate due to risk of bias. Reasons p. 9 reports no significant difference. Keep the numerical contrast absent.

Retain the G-BA conclusion and the distinction between usable, supplementary and excluded findings. Do not derive another decision driver.

[JSON](../data/DE/assessments/DE-GBA-2019-09-01-D-476-kalydeco.json) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-4167/2020-02-20_AM-RL-XII_Ivacaftor_D-476_BAnz.pdf#page=11) · [Decision p. 12](https://www.g-ba.de/downloads/39-261-4167/2020-02-20_AM-RL-XII_Ivacaftor_D-476_BAnz.pdf#page=12) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-6358/2020-02-20_AM-RL-XII_Ivacaftor_D-476_TrG.pdf#page=9)

### Kalydeco · Patients aged at least six years weighing ≥25 kg with cystic fibrosis and one of the non-G551D class III CFTR gating mutations G1244E, G1349D, G178R, G551S, S1251N, S1255P, S549N or S549R · L3 · warning · Timing or follow-up

**Study name or treatment assignment**

Reasons p. 7 describes 48 months in both G551D trials while discussing comparisons at weeks 8 and 24. Leave the longer treatment duration unspecified pending verification.

Retain the supported dates and windows separately. Do not infer a common assessment time.

[JSON](../data/DE/assessments/DE-GBA-2019-09-01-D-478-kalydeco.json) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-6361/2020-02-20_AM-RL-XII_Ivacaftor_D-478_TrG.pdf#page=7)

### Kalydeco · Children aged 12 to under 24 months weighing 7 to under 25 kg with cystic fibrosis and a class III CFTR gating mutation of G551D, G1244E, G1349D, G178R, G551S, S1251N, S1255P, S549N or S549R · L1 · audit · G551S spelling

**Clinical source discrepancy**

Decision p. 2 specifies G551S. Reasons p. 5 also prints G5515 once. Follow the decision and the repeated G551S listing.

Use the mutation specified in the formal decision. Preserve the variant as printed.

[JSON](../data/DE/assessments/DE-GBA-2019-09-01-D-481-kalydeco.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-4180/2020-02-20_AM-RL-XII_Ivacaftor_D-481_BAnz.pdf#page=2) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-6373/2020-02-20_AM-RL-XII_Ivacaftor_D-481_TrG.pdf#page=5)

### Kalydeco · Children aged 12 to under 24 months weighing 7 to under 25 kg with cystic fibrosis and a class III CFTR gating mutation of G551D, G1244E, G1349D, G178R, G551S, S1251N, S1255P, S549N or S549R · L3 · warning · Evidence definition

**Clinical source discrepancy**

Decision p. 3 calls the growth measure an age-adjusted BMI z-score, while Reasons p. 6 discusses weight relative to height. Do not reassign the reported numerical change between measures.

Keep the assessment-specific meaning and limitations. Do not extend the finding to another endpoint or subgroup.

[JSON](../data/DE/assessments/DE-GBA-2019-09-01-D-481-kalydeco.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4180/2020-02-20_AM-RL-XII_Ivacaftor_D-481_BAnz.pdf#page=3) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-6373/2020-02-20_AM-RL-XII_Ivacaftor_D-481_TrG.pdf#page=6)

### Besremi · Adults with polycythaemia vera without symptomatic splenomegaly · L2 · applied amendment · Besremi eligible populations

**Check reported estimate against table**

Decision p. 6 gives 1,280–10,530 and 240–1,470. Amendment 1 p. 1 replaces both ranges with 1,560–16,440 and 300–3,360. Use the corrected estimates.

Use the 16 July 2020 correction.

[JSON](../data/DE/assessments/DE-GBA-2019-09-15-D-475-besremi.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4191/2020-03-05_AM-RL-XII_Ropeginterferon_D-475_BAnz.pdf#page=6) · [Amendment 1 p. 1](https://www.g-ba.de/downloads/39-261-4371/2020-07-16_AM-RL-XII_Ropeginterferon-alfa-2b_D-475_BAnz.pdf#page=1)

### Tecentriq · Adults with unresectable locally advanced or metastatic triple-negative breast cancer with PD-L1 expression ≥1% and no prior chemotherapy for metastatic disease · L3 · warning · Numerical inconsistency

**Check reported estimate against table**

Decision p. 3 gives an upper confidence bound of 0.80 for progression-free survival, while Reasons p. 7 prints 0.080. Omit the disputed progression estimate. Reasons p. 8 says it did not change the judgement.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2019-10-01-D-470-tecentriq.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4236/2020-04-02_AM-RL-XII_Atezolizumab_D-470_BAnz.pdf#page=3) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-6471/2020-04-02_AM-RL-XII_Atezolizumab_D-470_TrG.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-6471/2020-04-02_AM-RL-XII_Atezolizumab_D-470_TrG.pdf#page=8)

### Epidyolex · Patients aged two years and older with Lennox–Gastaut syndrome receiving clobazam · L3 · warning · Statistical method

**Check reported estimate against table**

Decision p. 4 labels the caregiver response estimate LS-MWD despite a categorical endpoint. Reasons p. 6 supports the direction. Retain the printed estimate without inferring the measure.

Use only the supported interpretation. Leave disputed test or model details unspecified.

[JSON](../data/DE/assessments/DE-GBA-2019-10-15-D-485-epidyolex.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4246/2020-04-02_AM-RL-XII_Cannabidiol-Lennox-Gastaut_D-485_BAnz.pdf#page=4) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-6483/2020-04-02_AM-RL-XII_Cannabidiol-Lennox-Gastaut_D-485_TrG.pdf#page=6)

### Tecentriq · Adults receiving first-line treatment for extensive-stage small cell lung cancer · L3 · warning · Conflicting source counts or summaries

**Safety result or definition**

Decision p. 13 lists 136 grade 3–4 events per global arm from Module 4. Decision p. 15 footnote e reports 133 versus 125 from the study report. Avoid combining these counts and retain the separate immune-mediated findings.

Keep each decision’s own supported figures and context. Do not reconcile separate analyses by calculating a replacement.

[JSON](../data/DE/assessments/DE-GBA-2019-10-15-D-491-tecentriq.json) · [Decision p. 13](https://www.g-ba.de/downloads/39-261-4238/2020-04-02_AM-RL-XII_Atezolizumab_nAWG_D-491_BAnz.pdf#page=13) · [Decision p. 15](https://www.g-ba.de/downloads/39-261-4238/2020-04-02_AM-RL-XII_Atezolizumab_nAWG_D-491_BAnz.pdf#page=15)

### Lonsurf · Adults with metastatic gastric cancer including gastro-oesophageal junction adenocarcinoma after at least two systemic regimens for advanced disease · L1 · audit · Displayed precision

**Check reported estimate against table**

Decision p. 3 prints 0.855 as the upper confidence bound for survival. Reasons p. 6 gives 0.86. Retain the decision precision.

Keep the decision precision for the confidence limit.

[JSON](../data/DE/assessments/DE-GBA-2019-10-15-D-493-lonsurf.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4245/2020-04-02_AM-RL-XII_TrifluridinTipiracil_D-493_BAnz.pdf#page=3) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-6482/2020-04-02_AM-RL-XII_TrifluridinTipiracil_D-493_TrG.pdf#page=6)

### Bavencio · Adults with previously untreated advanced renal cell carcinoma · L3 · warning · Analysis population or denominator

**Check analysis population**

Reasons p. 9 reports 886 randomised but arm totals of 442 and 446. Retain the stated overall count and the risk-specific denominators from Decision pp. 3 and 7.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2019-12-01-D-504-bavencio.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4288/2020-05-14_AM-RL_XII_Avelumab_D-504_BAnz.pdf#page=3) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-4288/2020-05-14_AM-RL_XII_Avelumab_D-504_BAnz.pdf#page=7) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-6564/2020-05-14_AM-RL_XII_Avelumab_D-504_TrG_aktualisiert.pdf#page=9)

### Nerlynx · Adults with early hormone receptor-positive breast cancer with HER2 overexpression or amplification, less than one year after completing trastuzumab-based adjuvant therapy · L3 · warning · Statistical interpretation

**Check statistical interpretation of Schwerwiegende unerwünschte Ereignisse (SUE)**

/decision_results/outcomes/0 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2019-12-01-D-506-nerlynx.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-4290/2020-05-14_AM-RL_XII_Neratinib_D-506_BAnz.pdf#page=5)

### Rinvoq · Adults with moderate to severe active rheumatoid arthritis after inadequate response or intolerance to one or more DMARDs · L3 · warning · Analysis population or denominator

**Check analysis population**

Reasons p. 17 reports 657 randomised in SELECT CHOICE but lists arms of 304 and 309 alongside exclusions of 21 and 23. Keep 657 as printed and use Decision p. 13 for analysed subgroups.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2020-02-01-D-509-rinvoq.json) · [Decision p. 13](https://www.g-ba.de/downloads/39-261-4372/2020-07-16_AM-RL-XII_Upadacitinib_D-509_BAnz.pdf#page=13) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-6731/2020-07-16_AM-RL-XII_Upadacitinib_D-509_TrG.pdf#page=17)

### Polivy · Adults with relapsed or refractory diffuse large B-cell lymphoma ineligible for haematopoietic stem cell transplantation · L3 · warning · Statistical interpretation

**Safety result or definition**

Decision p. 4 and Reasons p. 6 give a discontinuation hazard ratio with a confidence interval crossing one and p = 0.0442. Retain both and the agency’s interpretation.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2020-02-15-D-507-polivy.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4429/2020-08-20_AM-RL-XII_Polatuzumab-Vedotin_D-507_BAnz.pdf#page=4) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-6796/2020-08-20_AM-RL-XII_Polatuzumab-Vedotin_D-507_TrG.pdf#page=6)

### Mayzent · Adults with secondary progressive multiple sclerosis and clinical or imaging evidence of inflammatory activity, with or without superimposed relapses · L3 · warning · Analysis population or denominator

**Check analysis population**

Reasons p. 7 describes 128 siponimod patients in the relevant subgroup. Decision pp. 3–4 use 127 in the mortality and disability analyses. Preserve separate selection and analysis denominators.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2020-02-15-D-513-mayzent.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4420/2020-08-20_AM-RL-XII_Siponimod_D-513_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4420/2020-08-20_AM-RL-XII_Siponimod_D-513_BAnz.pdf#page=4) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-6788/2020-08-20_AM-RL-XII_Siponimod_D-513_TrG.pdf#page=7)

### Darzalex · Adults with newly diagnosed multiple myeloma eligible for autologous stem cell transplantation · L3 · warning · Treatment or comparator label

**Clinical source discrepancy**

Reasons p. 6 calls the four-drug regimen the control in the induction description. Decision p. 2 and Reasons p. 7 support treating the daratumumab combination as the intervention.

Use the corroborated study-specific treatment roles. Preserve the conflicting description in the source note.

[JSON](../data/DE/assessments/DE-GBA-2020-02-15-D-522-darzalex.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-4426/2020-08-20_AM-RL-XII_Daratumumab_D-522_BAnz.pdf#page=2) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-6794/2020-08-20_AM-RL-XII_Daratumumab_D-522_TrG.pdf#page=6) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-6794/2020-08-20_AM-RL-XII_Daratumumab_D-522_TrG.pdf#page=7)

### Kisqali · Postmenopausal women with hormone receptor-positive, HER2-negative locally advanced or metastatic breast cancer receiving initial or subsequent endocrine therapy · L1 · audit · Study spelling

**Clinical source discrepancy**

Decision p. 3 and Reasons p. 7 give MONALEESA-3. Reasons p. 14 also prints MONALEESAS-3. Use the decision name pending confirmation.

Keep the study label used in the assessment and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2020-03-01-D-518-kisqali.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4428/2020-08-20_AM-RL-XII_Ribociclib_D-518_BAnz.pdf#page=3) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-6812/2020-08-20_AM-RL-XII_Ribociclib_D-518-TrG.pdf#page=7) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-6812/2020-08-20_AM-RL-XII_Ribociclib_D-518-TrG.pdf#page=14)

### Kisqali · Postmenopausal women with hormone receptor-positive, HER2-negative locally advanced or metastatic breast cancer receiving initial or subsequent endocrine therapy · L3 · warning · Numerical inconsistency

**Safety result or definition**

Decision p. 7 gives 305/374 (81.8%) for grade 3 or 4 events and uses 373 for some specific events. Keep printed row denominators and verify the percentage.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2020-03-01-D-518-kisqali.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-4428/2020-08-20_AM-RL-XII_Ribociclib_D-518_BAnz.pdf#page=7)

### Evenity · Postmenopausal women with established osteoporosis and markedly increased fracture risk · L3 · warning · Timing or follow-up

**Study name or treatment assignment**

Reasons p. 9 discusses cerebrovascular events at month 24. Decision pp. 8–9 and Decision p. 12 footnote s label the main counts as whole-study results. Use the table window.

Retain the supported dates and windows separately. Do not infer a common assessment time.

[JSON](../data/DE/assessments/DE-GBA-2020-03-15-D-516-evenity.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-4441/2020-09-03_AM-RL-XII_Romosozumab_D-516_BAnz.pdf#page=8) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-4441/2020-09-03_AM-RL-XII_Romosozumab_D-516_BAnz.pdf#page=9) · [Decision p. 12](https://www.g-ba.de/downloads/39-261-4441/2020-09-03_AM-RL-XII_Romosozumab_D-516_BAnz.pdf#page=12) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-6825/2020-09-03_AM-RL-XII_Romosozumab_D-516_TrG.pdf#page=9)

### Dificlir · Children and adolescents from birth to under 18 with Clostridioides difficile infection · L3 · warning · Evidence definition

**Clinical source discrepancy**

Decision p. 3 and Reasons p. 5 describe single blinding. Reasons p. 8 cites lack of blinding as a limitation. Preserve the design and the G-BA qualification separately.

Keep the assessment-specific meaning and limitations. Do not extend the finding to another endpoint or subgroup.

[JSON](../data/DE/assessments/DE-GBA-2020-03-15-D-519-dificlir.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4442/2020-09-03_AM-RL-XII_Fidaxomicin_D-519_BAnz.pdf#page=3) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-6827/2020-09-03_AM-RL-XII_Fidaxomicin_D-519_TrG.pdf#page=5) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-6827/2020-09-03_AM-RL-XII_Fidaxomicin_D-519_TrG.pdf#page=8)

### Verzenios · Postmenopausal women with hormone receptor-positive, HER2-negative locally advanced or metastatic breast cancer receiving initial or subsequent endocrine therapy and pre- or perimenopausal women after endocrine therapy · L3 · warning · Statistical interpretation

**Check statistical interpretation of Globaler Gesundheits- zustand**

/decision_results/outcomes/30 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2020-03-15-D-531-verzenios.json) · [Decision p. 12](https://www.g-ba.de/downloads/39-261-4443/2020-09-03_AM-RL-XII_Abemaciclib_D-531_BAnz.pdf#page=12)

### Verzenios · Postmenopausal women with hormone receptor-positive, HER2-negative locally advanced or metastatic breast cancer receiving initial or subsequent endocrine therapy and pre- or perimenopausal women after endocrine therapy · L3 · warning · Analysis population or denominator

**Check analysis population**

Reasons p. 8 gives 713 participants and arm counts of 446 and 223, describing another 44 endocrine-naive women included in reassessment. Keep overall randomisation count unset and use decision subgroup sizes.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2020-03-15-D-531-verzenios.json) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-6826/2020-09-03_AM-RL-XII_Abemaciclib_D-531_TrG.pdf#page=8)

### Verzenios · Postmenopausal women with hormone receptor-positive, HER2-negative locally advanced or metastatic breast cancer receiving initial or subsequent endocrine therapy and pre- or perimenopausal women after endocrine therapy · L3 · warning · Statistical interpretation

**Check reported estimate against table**

Decision p. 12 prints a global health hazard ratio of 0.63 with a 95% CI ending at 1.00 and p = 0.049. Decision p. 17 gives 0.31 with an upper limit of 1.03 and p = 0.045 for systemic treatment symptoms. Decision pp. 14 and 20 distinguish Cox estimates and log-rank tests. Retain the G-BA interpretation pending review.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2020-03-15-D-531-verzenios.json) · [Decision p. 12](https://www.g-ba.de/downloads/39-261-4443/2020-09-03_AM-RL-XII_Abemaciclib_D-531_BAnz.pdf#page=12) · [Decision p. 14](https://www.g-ba.de/downloads/39-261-4443/2020-09-03_AM-RL-XII_Abemaciclib_D-531_BAnz.pdf#page=14) · [Decision p. 17](https://www.g-ba.de/downloads/39-261-4443/2020-09-03_AM-RL-XII_Abemaciclib_D-531_BAnz.pdf#page=17) · [Decision p. 20](https://www.g-ba.de/downloads/39-261-4443/2020-09-03_AM-RL-XII_Abemaciclib_D-531_BAnz.pdf#page=20)

### Givlaari · Patients aged 12 or older with acute hepatic porphyria · L3 · warning · Numerical inconsistency

**Check analysis population**

Decision p. 3 lists a placebo denominator of 48 for attack freedom alongside 6 (13.0%). The surrounding rows use 46 and Reasons p. 5 reports attacks in 40 control patients. Retain attack counts and omit the inconsistent attack-free row.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2020-04-15-D-536-givlaari.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4500/2020-10-15_AM-RL-XII_Givosiran_D-536_BAnz.pdf#page=3) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-6937/2020-10-15_AM-RL-XII_Givosiran_D-536_TrG.pdf#page=5)

### Braftovi · Adults with BRAF V600E-mutant metastatic colorectal cancer after at least one systemic treatment · L3 · warning · Event severity threshold

**Safety result or definition**

Decision p. 8 labels the severe event row grades 3 or 4. Reasons p. 10 describes grade ≥3. Preserve the table label and numerical results pending verification.

Retain the study-specific definition and the differing table label. Do not pool across grade definitions without checking the source.

[JSON](../data/DE/assessments/DE-GBA-2020-07-01-D-551-braftovi.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-4609/2020-12-17_AM-RL-XII_Encorafenib_D-551_BAnz.pdf#page=8) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-7149/2020-12-17_AM-RL-XII_Encorafenib_D-551_TrG.pdf#page=10)

### Isturisa · Adults with endogenous Cushing syndrome · L3 · warning · Numerical inconsistency

**Check reported estimate against table**

Decision p. 4 gives a complete response risk ratio of 1.95 for C2301. Reasons p. 6 gives 1.9 with the same confidence limits. Use the published decision estimate.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2020-07-15-D-573-isturisa.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4652/2021-01-07_AM-RL-XII_Osilodrostat_D-573_BAnz.pdf#page=4) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-7211/2021-01-07_AM-RL-XII_Osilodrostat_D-573_TrG_ausgetauscht-2021-02-23.pdf#page=6)

### Isturisa · Adults with endogenous Cushing syndrome · L3 · warning · Statistical interpretation

**Check reported estimate against table**

Decision p. 15 reports a hypocortisolism interval of 0.47–133.92 and p = 0.045. Preserve both and the significant disadvantage in Reasons p. 11.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2020-07-15-D-573-isturisa.json) · [Decision p. 15](https://www.g-ba.de/downloads/39-261-4652/2021-01-07_AM-RL-XII_Osilodrostat_D-573_BAnz.pdf#page=15) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-7211/2021-01-07_AM-RL-XII_Osilodrostat_D-573_TrG_ausgetauscht-2021-02-23.pdf#page=11)

### Reblozyl · Adults with transfusion-dependent anaemia associated with beta-thalassaemia · L3 · warning · Statistical interpretation

**Check statistical interpretation of Therapieabbrüche aufgrund von unerwünschten Ereignissen**

/decision_results/outcomes/6 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2020-08-01-D-560-reblozyl.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-4661/2021-01-21_AM-RL-XII_Luspatercept_D-560_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4661/2021-01-21_AM-RL-XII_Luspatercept_D-560_BAnz.pdf#page=6)

### Reblozyl · Adults with transfusion-dependent anaemia associated with beta-thalassaemia · L3 · warning · Analysis population or denominator

**Check analysis population**

Decision p. 4 prints a placebo denominator of 122 for the supplementary short-term transfusion reduction versus 112 for durable avoidance. Do not substitute one for the other.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2020-08-01-D-560-reblozyl.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4661/2021-01-21_AM-RL-XII_Luspatercept_D-560_BAnz.pdf#page=4)

### Reblozyl · Adults with transfusion-dependent anaemia associated with beta-thalassaemia · L3 · warning · Statistical interpretation

**Check reported estimate against table**

Decision p. 6 reports a withdrawal interval including unity with p = 0.02. Retain both and the disadvantage reported in Reasons p. 8.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2020-08-01-D-560-reblozyl.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4661/2021-01-21_AM-RL-XII_Luspatercept_D-560_BAnz.pdf#page=6) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-7234/2021-01-21_AM-RL-XII_Luspatercept_D-560_TrG.pdf#page=8)

### Reblozyl · Adults with transfusion-dependent anaemia from very low-, low- or intermediate-risk myelodysplastic syndromes with ring sideroblasts and unsatisfactory response or ineligibility for erythropoietin-based therapy · L3 · warning · Statistical interpretation

**Check reported estimate against table**

Decision p. 6 shows an insomnia interval including unity but p = 0.03. Keep both and the favourable interpretation in Reasons p. 9.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2020-08-01-D-561-reblozyl.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4666/2021-01-21_AM-RL-XII_Luspatercept_MDS_D-561_BAnz.pdf#page=6) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-7239/2021-01-21_AM-RL-XII_Luspatercept_MDS_D-561_TrG.pdf#page=9)

### Harvoni · Children aged 3 to <12 years with chronic hepatitis C genotypes 1, 4, 5 or 6 or previously treated and/or cirrhotic genotype 3 · L3 · warning · Treatment or comparator label

**Study name or treatment assignment**

Decision p. 3 labels the table sofosbuvir plus ribavirin. Reasons p. 5 describes ledipasvir/sofosbuvir with ribavirin added for genotype 3 in study 1116. Use the study-specific regimens from the reasons.

Use the corroborated study-specific treatment roles. Preserve the conflicting description in the source note.

[JSON](../data/DE/assessments/DE-GBA-2020-08-01-D-563-harvoni.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4662/2021-01-21_AM-RL-XII_Ledipasvir-Sofosbuvir_D-563_BAnz.pdf#page=3) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-7235/2021-01-21_AM-RL-XII_Ledipasvir-Sofosbuvir_D-563_TrG.pdf#page=5)

### Hepcludex · Adults with chronic hepatitis D, compensated liver disease and detectable HDV RNA in plasma or serum · L3 · warning · Statistical interpretation

**Safety result or definition**

Decision p. 6 gives a 95% interval of 0.02–1.02 and p = 0.015 for grade ≥3 events in MYR203. Keep both and the treatment-period interpretation in Reasons p. 6.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2020-09-01-D-579-hepcludex.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4709/2021-02-18_AM-RL-XII_Bulevirtid_D-579_BAnz.pdf#page=6) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-7318/2021-02-18_AM-RL-XII_Bulevirtid_D-579_TrG.pdf#page=6)

### Kaftrio · Patients aged ≥12 years with cystic fibrosis and F508del plus a minimal-function mutation on the other CFTR allele · L3 · warning · Conflicting source counts or summaries

**Clinical source discrepancy**

Decision p. 4 reports 9 versus 32 hospitalisations. The companion assessment for the same regimen gives different counts on its Decision p. 4 despite an identical rate ratio. Keep each decision’s own figures.

Keep each decision’s own supported figures and context. Do not reconcile separate analyses by calculating a replacement.

[JSON](../data/DE/assessments/DE-GBA-2020-09-01-D-584-kaftrio.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4707/2021-02-18_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-584_BAnz.pdf#page=4)

### Kaftrio · Patients aged ≥12 years with cystic fibrosis and homozygous CFTR F508del · L3 · warning · Analysis population or denominator

**Check analysis population**

Reasons p. 7 reports 178 participants but lists 88 per arm. Decision p. 4 uses 87 and 88 for exacerbations. Keep endpoint denominators and leave total randomisation unresolved. Reasons p. 11 describes placebo control in the summary, while Decision p. 3 identifies active treatment. Retain the latter.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2020-09-01-D-585-kaftrio.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4711/2021-02-18_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-585_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4711/2021-02-18_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-585_BAnz.pdf#page=4) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-7320/2021-02-18_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-585_TrG.pdf#page=7) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-7320/2021-02-18_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-585_TrG.pdf#page=11)

### Kalydeco · Patients aged ≥12 years with cystic fibrosis and F508del plus a minimal-function mutation on the other CFTR allele · L3 · warning · Conflicting source counts or summaries

**Clinical source discrepancy**

Decision p. 4 reports 8 versus 28 hospitalisations. The companion assessment for the same regimen gives different counts on its Decision p. 4 despite an identical rate ratio. Keep each decision’s own figures.

Keep each decision’s own supported figures and context. Do not reconcile separate analyses by calculating a replacement.

[JSON](../data/DE/assessments/DE-GBA-2020-09-01-D-586-kalydeco.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4717/2021-02-18_AM-RL-XII_Ivacaftor_D-586_BAnz.pdf#page=4)

### Kalydeco · Patients aged ≥12 years with cystic fibrosis and homozygous CFTR F508del · L3 · warning · Analysis population or denominator

**Check analysis population**

Reasons p. 6 reports 178 participants but lists 88 per arm. Decision p. 4 uses 87 and 88 for exacerbations. Keep endpoint denominators and leave total randomisation unresolved. Reasons p. 10 describes placebo control in the summary, while Decision p. 3 identifies active treatment. Retain the latter.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2020-09-01-D-587-kalydeco.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4710/2021-02-18_AM-RL-XII_Ivacaftor-nAWG_D-587_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4710/2021-02-18_AM-RL-XII_Ivacaftor-nAWG_D-587_BAnz.pdf#page=4) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-7319/2021-02-18_AM-RL-XII_Ivacaftor-nAWG_D-587_TrG.pdf#page=6) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-7319/2021-02-18_AM-RL-XII_Ivacaftor-nAWG_D-587_TrG.pdf#page=10)

### Imfinzi · Adults receiving first-line treatment for extensive-stage small-cell lung cancer · L3 · warning · Event severity threshold

**Safety result or definition**

Decision p. 14 labels severe events as CTCAE grade >3 but the operational definition on Decision p. 17 specifies ≥3. Use the footnote definition.

Retain the study-specific definition and the differing table label. Do not pool across grade definitions without checking the source.

[JSON](../data/DE/assessments/DE-GBA-2020-10-01-D-589-imfinzi.json) · [Decision p. 14](https://www.g-ba.de/downloads/39-261-4767/2021-04-01_AM-RL-XII_Durvalumab_nAWG_D-589_BAnz.pdf#page=14) · [Decision p. 17](https://www.g-ba.de/downloads/39-261-4767/2021-04-01_AM-RL-XII_Durvalumab_nAWG_D-589_BAnz.pdf#page=17)

### Rybelsus, Ozempic · Adults with type 2 diabetes inadequately controlled by diet and exercise with or without previous medication · L3 · warning · Statistical interpretation

**Check reported estimate against table**

Decision p. 7 reports a cerebrovascular risk ratio interval spanning one with p = 0.046. Reasons p. 24 calls the difference significant but rejects an advantage because events were sparse. Retain both statistics.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2020-11-01-D-597-rybelsus-ozempic.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-4791/2021-04-15_AM-RL-XII_Semaglutid_D-597_BAnz.pdf#page=7) · [Reasons p. 24](https://www.g-ba.de/downloads/40-268-7455/2021-04-15_AM-RL-XII_Semaglutid_D-597_TrG.pdf#page=24)

### Calquence · Adults with chronic lymphocytic leukaemia after at least one previous therapy · L1 · audit · Study spelling

**Clinical source discrepancy**

Decision p. 4 and Reasons p. 8 use ASCEND. Reasons p. 10 also prints ASCNED. Retain ASCEND.

Keep the study label used in the assessment and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2020-12-01-D-594-calquence.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4963/2021-08-05_AM-RL-XII_Acalabrutinib_D-594_BAnz.pdf#page=4) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-7739/2021-08-05_AM-RL-XII_Acalabrutinib_D-594_TrG.pdf#page=8) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-7739/2021-08-05_AM-RL-XII_Acalabrutinib_D-594_TrG.pdf#page=10)

### Tecentriq · Adults with advanced hepatocellular carcinoma and no previous systemic therapy with no cirrhosis or Child–Pugh A or B · L3 · warning · Statistical interpretation

**Check statistical interpretation of Körperbild**

/decision_results/outcomes/14 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2020-12-01-D-603-tecentriq.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-4840/2021-05-20_AM-RL-XII_Atezolizumab_D-603_BAnz.pdf#page=7)

### Tecentriq · Adults with advanced hepatocellular carcinoma and no previous systemic therapy with no cirrhosis or Child–Pugh A or B · L3 · warning · Numerical inconsistency

**Check reported estimate against table**

Decision p. 4 prints a reversed hepatitis B interval of 0.42 to 0.13 and an incompatible event count and percentage of 86/200 (52.4%). Use the all-patient estimate and the qualitative aetiology judgment on Reasons p. 11.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2020-12-01-D-603-tecentriq.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4840/2021-05-20_AM-RL-XII_Atezolizumab_D-603_BAnz.pdf#page=4) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-7546/2021-05-20_AM-RL-XII_Atezolizumab_D-603_TrG.pdf#page=11)

### Forxiga · Adults with symptomatic chronic heart failure with reduced ejection fraction · L3 · warning · Statistical method

**Check reported estimate against table**

Decision pp. 4–6 use HR headings for hospitalisation and KCCQ responses. Decision p. 8 specifies log-link regressions in notes h and t. Retain the estimates as adjusted ratios without assuming hazards.

Use only the supported interpretation. Leave disputed test or model details unspecified.

[JSON](../data/DE/assessments/DE-GBA-2020-12-01-D-613-forxiga.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4846/2021-05-20_AM-RL-XII_Dapagliflozin_D-613_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-4846/2021-05-20_AM-RL-XII_Dapagliflozin_D-613_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4846/2021-05-20_AM-RL-XII_Dapagliflozin_D-613_BAnz.pdf#page=6) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-4846/2021-05-20_AM-RL-XII_Dapagliflozin_D-613_BAnz.pdf#page=8)

### Forxiga · Adults with symptomatic chronic heart failure with reduced ejection fraction · L3 · warning · Numerical inconsistency

**Clinical source discrepancy**

Decision p. 4 prints an absolute difference of 2.9% for supplementary cardiovascular mortality alongside 9.6% and 11.5%. Do not recalculate the published figure.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2020-12-01-D-613-forxiga.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4846/2021-05-20_AM-RL-XII_Dapagliflozin_D-613_BAnz.pdf#page=4)

### Spinraza · Patients with 5q-associated spinal muscular atrophy including presymptomatic disease · L3 · warning · Statistical interpretation

**Clinical source discrepancy**

Decision p. 9 reports vomiting risk ratio 2.40 (95% CI 0.99–5.84), p = 0.037. Reasons p. 17 treats vomiting as a disadvantage. Retain the interpretation and discordance.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2020-12-01-D-614-spinraza.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-4835/2021-05-20_AM-RL-XII_Nusinersen_D-614_BAnz.pdf#page=9) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-7541/2021-05-20_AM-RL-XII_Nusinersen_D-614_TrG.pdf#page=17)

### Opdivo · Adults receiving first-line treatment for metastatic non-small cell lung cancer without EGFR mutations or ALK translocations · L3 · warning · Event severity threshold

**Safety result or definition**

Decision p. 7 labels severe events grades 3 or 4. Decision p. 8 footnote j and Reasons p. 13 define grade ≥3. Retain the operational definition.

Retain the study-specific definition and the differing table label. Do not pool across grade definitions without checking the source.

[JSON](../data/DE/assessments/DE-GBA-2020-12-15-D-628-opdivo.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-4862/2021-06-03_AM-RL-XII_Nivolumab_D-628_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-4862/2021-06-03_AM-RL-XII_Nivolumab_D-628_BAnz.pdf#page=8) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-7572/2021-06-03_AM-RL-XII_Nivolumab_D-628_TrG.pdf#page=13)

### Yervoy · Adults receiving first-line treatment for metastatic non-small cell lung cancer without EGFR mutations or ALK translocations · L3 · warning · Event severity threshold

**Safety result or definition**

Decision p. 7 labels severe adverse events CTCAE grades 3 or 4. Decision p. 8 footnote j defines grade 3 or higher. Use the operational definition and retain both labels.

Retain the study-specific definition and the differing table label. Do not pool across grade definitions without checking the source.

[JSON](../data/DE/assessments/DE-GBA-2020-12-15-D-629-yervoy.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-4861/2021-06-03_AM-RL-XII_Ipilimumab_D-629_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-4861/2021-06-03_AM-RL-XII_Ipilimumab_D-629_BAnz.pdf#page=8)

### Kisplyx · Adults with advanced renal cell carcinoma after VEGF-directed treatment · L3 · warning · Timing or follow-up

**Clinical source discrepancy**

Reasons p. 7 dates the original decision to 16 March 2017 while Reasons p. 9 cites 16 March 2021. Retain the reassessment separately and verify the earlier decision date.

Retain the supported dates and windows separately. Do not infer a common assessment time.

[JSON](../data/DE/assessments/DE-GBA-2021-01-01-D-620-kisplyx.json) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-7653/2021-07-01_AM-RL-XII_Lenvatinib_D-620_TrG.pdf#page=7) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-7653/2021-07-01_AM-RL-XII_Lenvatinib_D-620_TrG.pdf#page=9)

### Dupixent · Children aged 6–11 years with severe atopic dermatitis who are candidates for systemic treatment · L3 · warning · Study identity

**Clinical source discrepancy**

Decision p. 6 labels the supplementary section AD-1526 but the table and Reasons p. 6 identify AD-1652. Use AD-1652 pending confirmation.

Keep the study labels and their contexts. Do not infer that different numerical identifiers refer to one study.

[JSON](../data/DE/assessments/DE-GBA-2021-01-01-D-621-dupixent.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4909/2021-07-01_AM-RL-XII_Dupilumab_D-621_BAnz.pdf#page=6) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-7655/2021-07-01_AM-RL-XII_Dupilumab_D-621_TrG.pdf#page=6)

### Blincyto · Adults with Philadelphia chromosome-positive, CD19-positive relapsed or refractory B-cell precursor acute lymphoblastic leukaemia after failure of at least two tyrosine kinase inhibitors and without alternative treatment options · L3 · warning · Study identity

**Clinical source discrepancy**

Decision p. 3 calls ALCANTARA 20100216. Reasons p. 4 gives 20120216. Retain the decision identifier pending verification.

Keep the study labels and their contexts. Do not infer that different numerical identifiers refer to one study.

[JSON](../data/DE/assessments/DE-GBA-2021-02-01-D-610-blincyto.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4925/2021-07-15_AM-RL-XII_Blinatumomab_D-610_BAnz.pdf#page=3) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-7677/2021-07-15_AM-RL-XII_Blinatumomab_D-610_TrG.pdf#page=4)

### Phesgo · Adults receiving adjuvant therapy for early HER2-positive breast cancer at high risk of recurrence · L3 · warning · Eligibility and subgroup wording

**Clinical source discrepancy**

Decision p. 3 defines high risk as node positive or hormone receptor negative. Reasons p. 6 uses and in describing the subset. Follow the decision definition.

Use the formal decision for population scope. Keep differing descriptions in context without expanding or narrowing eligibility.

[JSON](../data/DE/assessments/DE-GBA-2021-02-01-D-632-phesgo.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4928/2021-07-15_AM-RL-XII_Pertuzumab-Trastuzumab_D-632_BAnz.pdf#page=3) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-7680/2021-07-15_AM-RL-XII_Pertuzumab-Trastuzumab_D-632_TrG.pdf#page=6)

### Phesgo · Adults receiving adjuvant therapy for early HER2-positive breast cancer at high risk of recurrence · L3 · warning · Numerical inconsistency

**Check reported estimate against table**

Decision p. 4 prints 125 distant recurrences (51.7%) in the intervention arm with 219 composite events. Preserve the composite and do not recalculate the component percentage.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2021-02-01-D-632-phesgo.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4928/2021-07-15_AM-RL-XII_Pertuzumab-Trastuzumab_D-632_BAnz.pdf#page=4)

### Phesgo · Adults receiving adjuvant therapy for early HER2-positive breast cancer at high risk of recurrence · L3 · warning · Event severity threshold

**Safety result or definition**

Decision p. 3 summarises severe adverse events as CTCAE grade 3 or higher. Decision p. 9 labels the numerical row grades 3 or 4. Retain the source label with the row and the broader wording in the summary.

Retain the study-specific definition and the differing table label. Do not pool across grade definitions without checking the source.

[JSON](../data/DE/assessments/DE-GBA-2021-02-01-D-632-phesgo.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4928/2021-07-15_AM-RL-XII_Pertuzumab-Trastuzumab_D-632_BAnz.pdf#page=3) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-4928/2021-07-15_AM-RL-XII_Pertuzumab-Trastuzumab_D-632_BAnz.pdf#page=9)

### Xofluza · People aged 12 or older with uncomplicated influenza · L3 · warning · Timing or follow-up

**Study name or treatment assignment**

Decision p. 4 reports 14 days of observation in CAPSTONE-2. Reasons p. 7 gives a five-day treatment period and 22-day study duration. Keep these windows distinct pending clarification.

Retain the supported dates and windows separately. Do not infer a common assessment time.

[JSON](../data/DE/assessments/DE-GBA-2021-02-15-D-626-xofluza.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4967/2021-08-05_AM-RL-XII_Baloxavir-marboxil_D-626_BAnz.pdf#page=4) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-7743/2021-08-05_AM-RL-XII_Baloxavir-marboxil_D-626_TrG.pdf#page=7)

### Inrebic · Adults with disease-related splenomegaly or symptoms of primary myelofibrosis, post-polycythaemia vera myelofibrosis or post-essential thrombocythaemia myelofibrosis without prior JAK inhibition or after ruxolitinib · L3 · warning · Analysis population or denominator

**Check analysis population**

Decision p. 4 uses 96 placebo patients for spleen response but 95 for mortality. Reasons p. 4 reports 95 allocated to placebo. Preserve the printed analysis denominators separately.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2021-03-15-D-650-inrebic.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5003/2021-09-02_AM-RL-XII_Fedratinib_D-650_BAnz.pdf#page=4) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-7820/2021-09-02_AM-RL-XII_Fedratinib_D-650_TrG.pdf#page=4)

### Tukysa · Adults with locally advanced or metastatic HER2-positive breast cancer after at least two HER2-directed regimens · L3 · warning · Timing or follow-up

**Clinical source discrepancy**

Reasons p. 8 gives 4 September 2021 in the crossover description. Decision p. 3 and Reasons p. 9 support 4 September 2019 as the cut-off used for assessment.

Retain the supported dates and windows separately. Do not infer a common assessment time.

[JSON](../data/DE/assessments/DE-GBA-2021-03-15-D-654-tukysa.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5000/2021-09-02_AM-RL-XII_Tucatinib_D-654_BAnz.pdf#page=3) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-7817/2021-09-02_AM-RL-XII_Tucatinib_D-654_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-7817/2021-09-02_AM-RL-XII_Tucatinib_D-654_TrG.pdf#page=9)

### Opdivo · Adults receiving adjuvant therapy after complete resection of melanoma with lymph node involvement or metastasis · L3 · warning · Study identity

**Clinical source discrepancy**

Decision p. 5 assigns in-transit events to CA184-029. Reasons p. 9 says CA184-092 in the component list. Retain the decision identifier.

Keep the study labels and their contexts. Do not infer that different numerical identifiers refer to one study.

[JSON](../data/DE/assessments/DE-GBA-2021-04-01-D-668-opdivo.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5020/2021-09-16_AM-RL-XII_Nivolumab_D-668_BAnz.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-7845/2021-09-16_AM-RL-XII_Nivolumab_D-668_TrG.pdf#page=9)

### Libmeldy · Children with metachromatic leukodystrophy due to biallelic ARSA mutations reducing arylsulfatase A activity with presymptomatic late-infantile or early-juvenile disease, or early symptomatic early-juvenile disease before loss of independent walking or cognitive decline · L3 · warning · Statistical method

**Clinical source discrepancy**

Decision p. 5 footnote h describes one-sided and two-sided testing in different sources. Keep the reported GMFM p-value without assigning a test direction.

Use only the supported interpretation. Leave disputed test or model details unspecified.

[JSON](../data/DE/assessments/DE-GBA-2021-05-01-D-678-libmeldy.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5103/2021-11-04_AM-RL-XII_Atidarsagen-autotemcel_D-678.pdf#page=5)

### Bosulif · Adults with newly diagnosed Philadelphia chromosome-positive chronic myeloid leukaemia in chronic phase · L3 · warning · Event severity threshold

**Safety result or definition**

Decision p. 6 labels the severe event row grades 3 or 4, while Decision p. 8 footnote f and Reasons p. 9 say grade ≥3. Preserve the severe event estimates and flag the threshold.

Retain the study-specific definition and the differing table label. Do not pool across grade definitions without checking the source.

[JSON](../data/DE/assessments/DE-GBA-2021-06-01-D-692-bosulif.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5130/2021-11-19_AM-RL-XII_Bosutinib_D-692_BAnz.pdf#page=6) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-5130/2021-11-19_AM-RL-XII_Bosutinib_D-692_BAnz.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-8039/2021-11-19_AM-RL-XII_Bosutinib_D-692_TrG.pdf#page=9)

### Tagrisso · Adults after complete resection of stage IB–IIIA non-small cell lung cancer with EGFR exon 19 deletion or exon 21 L858R substitution · L3 · warning · Event severity threshold

**Safety result or definition**

Decision p. 6 labels severe events as grade >3, while Decision p. 4, Decision p. 8 and Reasons p. 11 specify ≥3. Retain the qualitative finding without a threshold-specific effect.

Retain the study-specific definition and the differing table label. Do not pool across grade definitions without checking the source.

[JSON](../data/DE/assessments/DE-GBA-2021-07-01-D-701-tagrisso.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5177/2021-12-16_AM-RL-XII_Osimertinib_D-701_BAnz.pdf#page=4) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5177/2021-12-16_AM-RL-XII_Osimertinib_D-701_BAnz.pdf#page=6) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-5177/2021-12-16_AM-RL-XII_Osimertinib_D-701_BAnz.pdf#page=8) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-8110/2021-12-16_AM-RL-XII_Osimertinib_D-701_TrG.pdf#page=11)

### Blincyto · Children aged 1 to <18 years receiving consolidation for high-risk first relapse of Philadelphia chromosome-negative, CD19-positive B-cell precursor acute lymphoblastic leukaemia · L3 · warning · Statistical interpretation

**Check reported estimate against table**

Decision p. 4 gives an initial survival interval including unity (0.18–1.01) with p = 0.047. Reasons p. 5 reports significant results at both cut-offs. Retain both analyses and emphasise the update.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2021-08-01-D-703-blincyto.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5233/2022-01-20_AM-RL-XII_Blinatumomab_D-703_BAnz.pdf#page=4) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-8180/2022-01-20_AM-RL-XII_Blinatumomab_D-703_TrG.pdf#page=5)

### Blincyto · Children aged 1 to <18 years receiving consolidation for high-risk first relapse of Philadelphia chromosome-negative, CD19-positive B-cell precursor acute lymphoblastic leukaemia · L1 · audit · Safety cut-off

**Safety result or definition**

Decision p. 7 prints 20219 for serious events. Use 17 July 2019 for the main safety assessment consistent with Decision p. 4 and Reasons p. 5.

Use 17 July 2019 as corroborated in the decision and reasons. Keep the malformed year in the note.

[JSON](../data/DE/assessments/DE-GBA-2021-08-01-D-703-blincyto.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5233/2022-01-20_AM-RL-XII_Blinatumomab_D-703_BAnz.pdf#page=4) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-5233/2022-01-20_AM-RL-XII_Blinatumomab_D-703_BAnz.pdf#page=7) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-8180/2022-01-20_AM-RL-XII_Blinatumomab_D-703_TrG.pdf#page=5)

### Darzalex · Adults with newly diagnosed systemic light-chain (AL) amyloidosis · L3 · warning · Statistical interpretation

**Check statistical interpretation of schwere Organschädigung**

/decision_results/outcomes/1 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2021-08-01-D-715-darzalex.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5236/2022-01-20_AM-RL-XII_Daratumumab_D-715_BAnz.pdf#page=4)

### Darzalex · Adults with newly diagnosed systemic light-chain (AL) amyloidosis · L3 · warning · Statistical interpretation

**Safety result or definition**

Decision p. 4 reports severe organ damage hazard ratio 0.12 (95% CI 0.01–1.01), p = 0.020. The interval includes unity. Retain both figures and the significant benefit recognised in Reasons p. 8.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2021-08-01-D-715-darzalex.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5236/2022-01-20_AM-RL-XII_Daratumumab_D-715_BAnz.pdf#page=4) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-8183/2022-01-20_AM-RL-XII_Daratumumab_D-715_TrG.pdf#page=8)

### Rinvoq · Patients aged ≥12 years with moderate to severe atopic dermatitis eligible for continuous systemic therapy · L3 · warning · Statistical interpretation

**Check statistical interpretation of Infektionen (SOC, UE)f**

/decision_results/outcomes/6 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2021-09-01-D-712-rinvoq.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5283/2022-02-17_AM-RL-XII_Upadacitinib_D-712_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5283/2022-02-17_AM-RL-XII_Upadacitinib_D-712_BAnz.pdf#page=5)

### Rinvoq · Patients aged ≥12 years with moderate to severe atopic dermatitis eligible for continuous systemic therapy · L3 · warning · Numerical inconsistency

**Safety result or definition**

Decision p. 4 prints 277/348 (65.3%) for EASI 90, an inconsistent fraction. Decision pp. 4–5 also report sex-specific severe event counts that do not sum to the overall totals. Use EASI 100 and the printed aggregate safety analysis pending verification.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2021-09-01-D-712-rinvoq.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5283/2022-02-17_AM-RL-XII_Upadacitinib_D-712_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5283/2022-02-17_AM-RL-XII_Upadacitinib_D-712_BAnz.pdf#page=5)

### Bimzelx · Adults with moderate to severe plaque psoriasis requiring systemic treatment · L3 · warning · Statistical interpretation

**Clinical source discrepancy**

Decision p. 10 reports a risk ratio of 7.05 (95% CI 0.97–51.04), p = 0.019 for fungal infections in BE SURE. Preserve both statistics and the significant disadvantage in Reasons p. 12.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2021-09-15-D-719-bimzelx.json) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-5311/2022-03-03_AM-RL-XII_Bimekizumab_D-719_BAnz.pdf#page=10) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-8322/2022-03-03_AM-RL-XII_Bimekizumab_D-719_TrG.pdf#page=12)

### Verquvo · Adults with symptomatic chronic heart failure and reduced ejection fraction stabilised after recent decompensation requiring intravenous therapy · L3 · warning · Numerical inconsistency

**Check reported estimate against table**

Decision p. 5 reports 536/1,628 (34.6%) for placebo at the 15-point KCCQ threshold. The fraction and percentage disagree. Preserve the printed figures and verify before use. Decision p. 5 also gives bounds of 1.94 and 1.10 for the supplementary psychological domain. Omit this inconsistent interval pending review.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2021-09-15-D-724-verquvo.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5312/2022-03-03_AM-RL-XII_Vericiguat_D-724_BAnz.pdf#page=5)

### Zepatier · Adolescents aged 12 to under 18 years with chronic hepatitis C of genotype 1 or 4 · L3 · warning · Numerical inconsistency

**Check analysis population**

Decision p. 3 and the morbidity section of Reasons p. 6 give 22 responders. The overall assessment on Reasons p. 6 says 21. Retain the decision denominator of 22.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2021-11-15-D-745-zepatier.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5417/2022-05-05_AM-RL-XII_Elbasvir_Grazoprevir_D-745_BAnz.pdf#page=3) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-8491/2022-05-05_AM-RL-XII_Elbasvir_Grazoprevir_D-745_TrG.pdf#page=6)

### Nucala · Adults with inadequately controlled hypereosinophilic syndrome without an identifiable non-haematological secondary cause · L3 · warning · Numerical inconsistency

**Check reported estimate against table**

Decision p. 5 prints 16 of 54 physical responders as 39%. Preserve counts and flag the percentage. Decision p. 7 specifies placebo versus mepolizumab for this estimate.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2021-12-01-D-748-nucala.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5435/2022-05-19_AM-RL-XII_Mepolizumab_D-748_BAnz.pdf#page=5) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-5435/2022-05-19_AM-RL-XII_Mepolizumab_D-748_BAnz.pdf#page=7)

### Trodelvy · Adults with unresectable or metastatic triple-negative breast cancer after at least two systemic therapies, including at least one for advanced disease · L3 · warning · Analysis population or denominator

**Check reported estimate against table**

Decision p. 4 gives survival denominators of 221 versus 224. Reasons p. 7 lists the subset as 224 versus 221. Retain the endpoint table order.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2021-12-01-D-750-trodelvy.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5437/2022-05-19_AM-RL-XII_Sacituzumab%20Govitecan_D-750_BAnz.pdf#page=4) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-8519/2022-05-19_AM-RL-XII_Sacituzumab%20Govitecan_D-750_TrG.pdf#page=7)

### Verzenios · Postmenopausal women with HR-positive, HER2-negative locally advanced or metastatic breast cancer · L3 · warning · Numerical inconsistency

**Safety result or definition**

Decision p. 16 reports 14/66 serious events as 21.1% in the MONARCH 2 control group. Preserve the printed percentage pending review.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2021-12-01-D-754-verzenios.json) · [Decision p. 16](https://www.g-ba.de/downloads/39-261-5433/2022-05-19_AM-RL-XII_Abemaciclib_D-754_BAnz.pdf#page=16)

### Ponvory · Adults with active relapsing multiple sclerosis who are disease-modifying therapy naive or previously treated without highly active disease · L3 · warning · Numerical inconsistency

**Clinical source discrepancy**

Decision p. 7 prints 48 (102) of 472 for physical deterioration at EDSS ≤3.5. Retain the event count only pending clarification.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2021-12-01-D-766-ponvory.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-5428/2022-05-19_AM-RL-XII_Ponesimod_D-766_BAnz.pdf#page=7)

### Ponvory · Adults with active relapsing multiple sclerosis who are disease-modifying therapy naive or previously treated without highly active disease · L3 · warning · Conflicting source counts or summaries

**Clinical source discrepancy**

Decision p. 5 reports relapse counts by disability. Decision p. 8 notes different figures in module 4A. Retain the decision table.

Keep each decision’s own supported figures and context. Do not reconcile separate analyses by calculating a replacement.

[JSON](../data/DE/assessments/DE-GBA-2021-12-01-D-766-ponvory.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5428/2022-05-19_AM-RL-XII_Ponesimod_D-766_BAnz.pdf#page=5) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-5428/2022-05-19_AM-RL-XII_Ponesimod_D-766_BAnz.pdf#page=8)

### Kaftrio · Children aged 6–11 years with cystic fibrosis homozygous for CFTR F508del · L3 · warning · Study identity

**Clinical source discrepancy**

Decision p. 3 and Reasons p. 6 identify VX18-445-106. Reasons p. 9 uses VX19-445-106. Retain the decision identifier pending verification.

Keep the study labels and their contexts. Do not infer that different numerical identifiers refer to one study.

[JSON](../data/DE/assessments/DE-GBA-2022-02-15-D-774-kaftrio.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5566/2022-08-04_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-774_BAnz.pdf#page=3) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-8721/2022-08-04_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-774_TrG.pdf#page=6) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-8721/2022-08-04_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-774_TrG.pdf#page=9)

### Kaftrio · Children aged 6–11 years with cystic fibrosis homozygous for CFTR F508del · L3 · warning · Numerical inconsistency

**Clinical source discrepancy**

Decision p. 4 lists CFQ-R physical well-being means of 85.32 and 90.00 with change −0.74. Several displayed changes differ from simple subtraction. Keep reported changes without recalculation.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2022-02-15-D-774-kaftrio.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5566/2022-08-04_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-774_BAnz.pdf#page=4)

### Tavneos · Adults with severe active granulomatosis with polyangiitis or microscopic polyangiitis · L1 · audit · Weeks 26 and 52

**Clinical source discrepancy**

Decision pp. 4–5 use 26/56 in column headings. The individual rows and Reasons pp. 7–9 refer to weeks 26 and 52. Use the row-specific time points.

Use the endpoint-specific weeks supported by the rows and written reasons.

[JSON](../data/DE/assessments/DE-GBA-2022-02-15-D-778-tavneos.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5572/2022-08-04_AM-RL-XII_Avacopan_D-778_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5572/2022-08-04_AM-RL-XII_Avacopan_D-778_BAnz.pdf#page=5) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-8727/2022-08-04_AM-RL-XII_Avacopan_D-778_TrG.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-8727/2022-08-04_AM-RL-XII_Avacopan_D-778_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-8727/2022-08-04_AM-RL-XII_Avacopan_D-778_TrG.pdf#page=9)

### Kalydeco · Children aged 6–11 years with cystic fibrosis homozygous for CFTR F508del · L3 · warning · Study identity

**Clinical source discrepancy**

Decision p. 3 and Reasons p. 5 identify VX18-445-106. Reasons p. 9 uses VX19-445-106. Retain the decision identifier pending verification.

Keep the study labels and their contexts. Do not infer that different numerical identifiers refer to one study.

[JSON](../data/DE/assessments/DE-GBA-2022-02-15-D-794-kalydeco.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5567/2022-08-04_AM-RL-XII_Ivacaftor_D-794_BAnz.pdf#page=3) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-8722/2022-08-04_AM-RL-XII_Ivacaftor_D-794_TrG.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-8722/2022-08-04_AM-RL-XII_Ivacaftor_D-794_TrG.pdf#page=9)

### Kalydeco · Children aged 6–11 years with cystic fibrosis homozygous for CFTR F508del · L3 · warning · Numerical inconsistency

**Clinical source discrepancy**

Decision p. 4 lists CFQ-R physical well-being means of 85.32 and 90.00 with change −0.74. Several displayed changes differ from simple subtraction. Keep reported changes without recalculation.

Keep the agency interpretation and the figures as documented. Leave omitted estimates blank and do not repair numbers by calculation.

[JSON](../data/DE/assessments/DE-GBA-2022-02-15-D-794-kalydeco.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5567/2022-08-04_AM-RL-XII_Ivacaftor_D-794_BAnz.pdf#page=4)

### Tepmetko · Adults with advanced non-small cell lung cancer with MET exon 14 skipping requiring systemic treatment after platinum therapy and/or immunotherapy · L3 · warning · Eligibility and subgroup wording

**Clinical source discrepancy**

Decision p. 3 defines group b by prior platinum chemotherapy. Reasons p. 12 uses the broader word cytotoxic in the synopsis. Retain the decision criterion.

Use the formal decision for population scope. Keep differing descriptions in context without expanding or narrowing eligibility.

[JSON](../data/DE/assessments/DE-GBA-2022-03-01-D-781-tepmetko.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5606/2022-09-01_AM-RL-XII_Tepotinib_D-781_BAnz.pdf#page=3) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-8785/2022-09-01_AM-RL-XII_Tepotinib_D-781_TrG.pdf#page=12)

### Voraxaze · Adults, adolescents and children aged at least 28 days with delayed methotrexate elimination or risk of methotrexate toxicity · L3 · warning · Conflicting source counts or summaries

**Safety result or definition**

Decision p. 4 gives 75/123 grade ≥3 events. Decision p. 5 flags a conflicting manufacturer recalculation of 78 cases. Retain the published pooled figure, consistent with the study counts and Reasons p. 7.

Keep each decision’s own supported figures and context. Do not reconcile separate analyses by calculating a replacement.

[JSON](../data/DE/assessments/DE-GBA-2022-04-15-D-806-voraxaze.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5647/2022-10-06_AM-RL-XII_Glucarpidase_D-806_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5647/2022-10-06_AM-RL-XII_Glucarpidase_D-806_BAnz.pdf#page=5) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-8873/2022-10-06_AM-RL-XII_Glucarpidase_D-806_TrG.pdf#page=7)

### Ronapreve · Adults and adolescents aged ≥12 weighing at least 40 kg with COVID-19, no supplemental oxygen requirement and elevated risk of severe disease · L3 · warning · Statistical interpretation

**Check statistical interpretation of Gesamtmortalität**

/decision_results/outcomes/0 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2022-04-15-D-810-ronapreve.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5649/2022-10-06_AM-RL-XII_Casirivimab-Imdevimab_D-810_BAnz.pdf#page=4)

### Ronapreve · Adults and adolescents aged ≥12 weighing at least 40 kg with COVID-19, no supplemental oxygen requirement and elevated risk of severe disease · L3 · warning · Eligibility and subgroup wording

**Clinical source discrepancy**

Decision pp. 2–3 restrict the positive finding to adults and Reasons p. 13 confirms missing adolescent evidence. Reasons p. 12 mentions adolescents in a summary sentence. Follow the age-specific decision.

Use the formal decision for population scope. Keep differing descriptions in context without expanding or narrowing eligibility.

[JSON](../data/DE/assessments/DE-GBA-2022-04-15-D-810-ronapreve.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-5649/2022-10-06_AM-RL-XII_Casirivimab-Imdevimab_D-810_BAnz.pdf#page=2) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5649/2022-10-06_AM-RL-XII_Casirivimab-Imdevimab_D-810_BAnz.pdf#page=3) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-8875/2022-10-06_AM-RL-XII_Casirivimab-Imdevimab_D-810_TrG.pdf#page=12) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-8875/2022-10-06_AM-RL-XII_Casirivimab-Imdevimab_D-810_TrG.pdf#page=13)

### Ronapreve · Adults and adolescents aged ≥12 weighing at least 40 kg with COVID-19, no supplemental oxygen requirement and elevated risk of severe disease · L3 · warning · Conflicting source counts or summaries

**Check reported estimate against table**

Decision p. 5 reports symptom medians from the study report. Decision p. 6 notes conflicting dossier modules. Retain the published medians.

Keep each decision’s own supported figures and context. Do not reconcile separate analyses by calculating a replacement.

[JSON](../data/DE/assessments/DE-GBA-2022-04-15-D-810-ronapreve.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5649/2022-10-06_AM-RL-XII_Casirivimab-Imdevimab_D-810_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5649/2022-10-06_AM-RL-XII_Casirivimab-Imdevimab_D-810_BAnz.pdf#page=6)

### Beovu · Adults with visual impairment due to diabetic macular oedema · L3 · warning · Analysis population or denominator

**Check analysis population**

Decision p. 3 uses 187 aflibercept recipients in KESTREL. Reasons p. 5 reports 181 and gives a KITE total of 366 for arms of 179 and 181. Preserve the decision denominators and leave overall randomisation counts unset pending reconciliation.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2022-05-01-D-808-beovu.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5667/2022-10-20_AM-RL-XII_Brolucizumab_D-808_BAnz.pdf#page=3) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-8906/2022-10-20_AM-RL-XII_Brolucizumab_D-808_TrG.pdf#page=5)

### Verzenios · Adults with hormone receptor-positive, HER2-negative, node-positive early breast cancer at high risk of recurrence · L3 · warning · Statistical interpretation

**Check statistical interpretation of ILD / Pneumonitis (SMQ, SUE)**

/decision_results/outcomes/19 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2022-05-01-D-811-verzenios.json) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-5662/2022-10-20_AM-RL-XII_Abemaciclib_D-811_BAnz.pdf#page=11) · [Decision p. 12](https://www.g-ba.de/downloads/39-261-5662/2022-10-20_AM-RL-XII_Abemaciclib_D-811_BAnz.pdf#page=12)

### Verzenios · Adults with hormone receptor-positive, HER2-negative, node-positive early breast cancer at high risk of recurrence · L3 · warning · Eligibility and subgroup wording

**Clinical source discrepancy**

Decision p. 2 specifies HER2-negative disease. Reasons p. 13 and Reasons p. 18 use HER2-positive in the summaries. Follow the decision.

Use the formal decision for population scope. Keep differing descriptions in context without expanding or narrowing eligibility.

[JSON](../data/DE/assessments/DE-GBA-2022-05-01-D-811-verzenios.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-5662/2022-10-20_AM-RL-XII_Abemaciclib_D-811_BAnz.pdf#page=2) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-8899/2022-10-20_AM-RL-XII_Abemaciclib_D-811_TrG.pdf#page=13) · [Reasons p. 18](https://www.g-ba.de/downloads/40-268-8899/2022-10-20_AM-RL-XII_Abemaciclib_D-811_TrG.pdf#page=18)

### Verzenios · Adults with hormone receptor-positive, HER2-negative, node-positive early breast cancer at high risk of recurrence · L3 · warning · Analysis population or denominator

**Safety result or definition**

Reasons p. 8 gives 1283 and 1265 postmenopausal women. Decision p. 9 uses 1284 and 1264 for efficacy, while Decision p. 11 uses 1283 and 1265 for safety. Preserve each endpoint denominator.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2022-05-01-D-811-verzenios.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5662/2022-10-20_AM-RL-XII_Abemaciclib_D-811_BAnz.pdf#page=9) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-5662/2022-10-20_AM-RL-XII_Abemaciclib_D-811_BAnz.pdf#page=11) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-8899/2022-10-20_AM-RL-XII_Abemaciclib_D-811_TrG.pdf#page=8)

### Opdivo · Adults with muscle-invasive urothelial carcinoma, tumour-cell PD-L1 expression ≥1% and high recurrence risk after complete resection · L3 · warning · Statistical interpretation

**Check statistical interpretation of Erkrankungen des Gastrointestinal- trakts (SOC, schwere UE)**

/decision_results/outcomes/18 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Keep the printed confidence limits, p-value and G-BA interpretation. Do not infer significance from a single statistic or assume a cause for the difference.

[JSON](../data/DE/assessments/DE-GBA-2022-05-01-D-821-opdivo.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-5661/2022-10-20_AM-RL-XII_Nivolumab_D-821_BAnz.pdf#page=8)

### Brineura · Patients with neuronal ceroid lipofuscinosis type 2 (CLN2, tripeptidyl peptidase 1 deficiency) · L3 · warning · Statistical method

**Clinical source discrepancy**

Decision p. 4 suggests a log-rank test in footnote f and identifies a Cox likelihood test in footnote j. Retain the reported p-value without assigning a test.

Use only the supported interpretation. Leave disputed test or model details unspecified.

[JSON](../data/DE/assessments/DE-GBA-2022-07-01-D-849-brineura.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5775/2022-12-15_AM-RL-XII_Cerliponase%20alfa_D-849_BAnz.pdf#page=4)

### Keytruda · Adults at increased risk of renal cell carcinoma recurrence after nephrectomy alone or nephrectomy and resection of metastases · L3 · warning · Supplementary central recurrence cut

**Clinical source discrepancy**

Decision p. 4 dates the supplementary central recurrence analyses to 14 July 2022. Decision p. 3 and Reasons p. 6 list only December 2020 and July 2021 cut-offs. Retain the printed supplementary date pending verification.

Preserve the supplementary date as printed with uncertainty. Use the separately dated investigator analysis for the main findings.

[JSON](../data/DE/assessments/DE-GBA-2022-08-01-D-833-keytruda.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5820/2023-01-19_AM-RL-XII_Pembrolizumab-Niere_D-833_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5820/2023-01-19_AM-RL-XII_Pembrolizumab-Niere_D-833_BAnz.pdf#page=4) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-9196/2023-01-19_AM-RL-XII_Pembrolizumab-Niere_D-833_TrG.pdf#page=6)

### Keytruda · Adults at increased risk of renal cell carcinoma recurrence after nephrectomy alone or nephrectomy and resection of metastases · L3 · warning · Statistical uncertainty

**Check reported estimate against table**

Decision pp. 6–7 give quality-of-life intervals excluding zero while Reasons p. 9 reports no statistically significant differences. Preserve both and use the overall judgment of no relevant difference.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2022-08-01-D-833-keytruda.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5820/2023-01-19_AM-RL-XII_Pembrolizumab-Niere_D-833_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-5820/2023-01-19_AM-RL-XII_Pembrolizumab-Niere_D-833_BAnz.pdf#page=7) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9196/2023-01-19_AM-RL-XII_Pembrolizumab-Niere_D-833_TrG.pdf#page=9)

### Keytruda · Adults at increased risk of renal cell carcinoma recurrence after nephrectomy alone or nephrectomy and resection of metastases · L3 · warning · Assessed population and treatment roles

**Check reported estimate against table**

Reasons p. 8 reports no effect modification of the recurrence rate by metastasis status. Reasons pp. 10–12 report subgroup analyses only for disease-free survival. Restrict the subgroup interpretation to that outcome.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2022-08-01-D-833-keytruda.json) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9196/2023-01-19_AM-RL-XII_Pembrolizumab-Niere_D-833_TrG.pdf#page=8) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-9196/2023-01-19_AM-RL-XII_Pembrolizumab-Niere_D-833_TrG.pdf#page=10) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-9196/2023-01-19_AM-RL-XII_Pembrolizumab-Niere_D-833_TrG.pdf#page=11) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-9196/2023-01-19_AM-RL-XII_Pembrolizumab-Niere_D-833_TrG.pdf#page=12)

### Enhertu · Adults with HER2-positive unresectable or metastatic breast cancer after one previous anti-HER2 regimen · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 4 prints 171 progression-free survival events among 263 controls as 62.4%. The count and percentage do not agree. Preserve the printed cells and interpret the time-to-event estimate.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2022-08-01-D-836-enhertu.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5859/2023-02-02_AM-RL-XII_Trastuzumab-Deruxtecan_D-836_BAnz.pdf#page=4)

### Enhertu · Adults with HER2-positive unresectable or metastatic breast cancer after at least two anti-HER2 regimens · L3 · warning · Statistical uncertainty

**Check statistical interpretation of Ermüdung (PT, schwere UE)**

/decision_results/outcomes/21 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2022-08-01-D-837-enhertu.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5857/2023-02-02_AM-RL-XII_Trastuzumab-Deruxtecan_D-837_BAnz.pdf#page=9)

### Enhertu · Adults with HER2-positive unresectable or metastatic breast cancer after at least two anti-HER2 regimens · L3 · warning · Analysis population and denominators

**Clinical source discrepancy**

Reasons p. 8 describes about one quarter of controls receiving subsequent deruxtecan, Reasons p. 9 about 30% and Reasons p. 13 about 26%. Use approximate wording and preserve uncertainty over timing and reasons.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2022-08-01-D-837-enhertu.json) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9240/2023-02-02_AM-RL-XII_Trastuzumab-Deruxtecan_D-837_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9240/2023-02-02_AM-RL-XII_Trastuzumab-Deruxtecan_D-837_TrG.pdf#page=9) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-9240/2023-02-02_AM-RL-XII_Trastuzumab-Deruxtecan_D-837_TrG.pdf#page=13)

### Enhertu · Adults with HER2-positive unresectable or metastatic breast cancer after at least two anti-HER2 regimens · L3 · warning · Statistical uncertainty

**Safety result or definition**

Decision p. 9 reports a severe fatigue hazard ratio of 6.48 with a 95% CI of 0.86–49.03 and p = 0.038. Reasons p. 12 describes a significant disadvantage. Preserve the discordant interval and test.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2022-08-01-D-837-enhertu.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5857/2023-02-02_AM-RL-XII_Trastuzumab-Deruxtecan_D-837_BAnz.pdf#page=9) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-9240/2023-02-02_AM-RL-XII_Trastuzumab-Deruxtecan_D-837_TrG.pdf#page=12)

### Enhertu · Adults with HER2-positive unresectable or metastatic breast cancer after at least two anti-HER2 regimens · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 5 prints the control median for systemic therapy side effects as 5.8 months with a reversed interval of 3.3 to 1.26. Omit this interval pending clarification.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2022-08-01-D-837-enhertu.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5857/2023-02-02_AM-RL-XII_Trastuzumab-Deruxtecan_D-837_BAnz.pdf#page=5)

### Keytruda · Adults with unresectable or metastatic MSI-H or dMMR gastric cancer and progression during or after at least one previous regimen · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Reasons p. 8 describes 15/296 and 12/296 as each below 1% for MSI-H gastric or junctional tumours. These percentages conflict with the counts. Use the assessed gastric subgroup of 11 and 10 in Decision p. 4 and Reasons p. 9.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2022-08-01-D-840-keytruda.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5823/2023-01-19_AM-RL-XII_Pembrolizumab-Magen_D-840_BAnz.pdf#page=4) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9199/2023-01-19_AM-RL-XII_Pembrolizumab-Magen_D-840_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9199/2023-01-19_AM-RL-XII_Pembrolizumab-Magen_D-840_TrG.pdf#page=9)

### Vyvgart · Adults with generalised myasthenia gravis who test positive for antibodies against the acetylcholine receptor (AChR) · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Decision p. 4 gives a placebo header of 63 but the MG-ADL row uses 64 and requires four consecutive weeks. Decision p. 6 gives a general single-improvement footnote. The specific MG-ADL row and Reasons p. 6 govern its definition, with 63 retained for QMG and EQ-5D.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2022-09-01-D-858-vyvgart.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5876/2023-02-16_AM-RL-XII_Efgartigimod-alfa_D-858_BAnz.pdf#page=4) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5876/2023-02-16_AM-RL-XII_Efgartigimod-alfa_D-858_BAnz.pdf#page=6) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-9272/2023-02-16_AM-RL-XII_Efgartigimod-alfa_D-858_TrG.pdf#page=6)

### Vyepti · Adults with at least four migraine days per month · L3 · warning · Reported counts, percentages or differences

**Safety result or definition**

Decision p. 7 lists 19 of 195 placebo recipients in FOCUS with any adverse event alongside 51.8%. These values do not agree. The supplementary total is omitted.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2022-09-01-D-861-vyepti.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-5877/2023-02-16_AM-RL-XII_Eptinezumab_D-861_BAnz.pdf#page=7)

### Roctavian · Adults with severe haemophilia A (congenital factor VIII deficiency), no history of factor VIII inhibitors and no detectable antibodies to adeno-associated virus serotype 5 · L3 · warning · Timing, eligibility or historical scope

**Clinical source discrepancy**

Decision p. 7 states that the cutoff for the revised bleeding analyses could not be identified and assumes 15 November 2021. Retain this qualification.

Use the decision or the analysis-specific description identified in the note. Do not impute unreported dates, earlier ratings or subgroup membership.

[JSON](../data/DE/assessments/DE-GBA-2022-09-15-D-876-roctavian.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-5902/2023-03-16_AM-RL-XII_Valoctocogen-Roxaparvovec_D-876_BAnz.pdf#page=7)

### Roctavian · Adults with severe haemophilia A (congenital factor VIII deficiency), no history of factor VIII inhibitors and no detectable antibodies to adeno-associated virus serotype 5 · L3 · warning · Study identification or design

**Study name or treatment assignment**

Reasons p. 5 also refers to BMN 207-902, while Reasons pp. 4–5 and 8 identify the observational study as BMN 270-902. Use BMN 270-902.

Retain the study description and the cited variants. Do not join studies on an inconsistent identifier alone.

[JSON](../data/DE/assessments/DE-GBA-2022-09-15-D-876-roctavian.json) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-9330/2023-03-16_AM-RL-XII_Valoctocogen-Roxaparvovec_D-876_TrG.pdf#page=4) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-9330/2023-03-16_AM-RL-XII_Valoctocogen-Roxaparvovec_D-876_TrG.pdf#page=5) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9330/2023-03-16_AM-RL-XII_Valoctocogen-Roxaparvovec_D-876_TrG.pdf#page=8)

### Nexpovio · Adults with multiple myeloma who have received at least one prior therapy · L3 · warning · Timing, eligibility or historical scope

**Safety result or definition**

Decision pp. 3–5 and Reasons p. 8 give 5 June 2022 as the safety cut. Reasons p. 9 says 5 July 2022. The entry uses the date in the decision and its safety table.

Use the decision or the analysis-specific description identified in the note. Do not impute unreported dates, earlier ratings or subgroup membership.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-863-nexpovio.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5903/2023-03-16_AM-RL-XII_Selinexor_D-863_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5903/2023-03-16_AM-RL-XII_Selinexor_D-863_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5903/2023-03-16_AM-RL-XII_Selinexor_D-863_BAnz.pdf#page=5) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9331/2023-03-16_AM-RL-XII_Selinexor_D-863_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9331/2023-03-16_AM-RL-XII_Selinexor_D-863_TrG.pdf#page=9)

### Nexpovio · Adults with multiple myeloma after at least four prior therapies, refractory to at least two proteasome inhibitors, two immunomodulatory drugs and one anti-CD38 monoclonal antibody, with progression during the last therapy · L3 · warning · Study identification or design

**Check analysis population**

Reasons p. 9 describes four XPORT-MM-028 arms but also calls the study single-arm. Reasons p. 10 discusses only the selected treatment cohort. Keep the design separate from the uncontrolled evidence submitted.

Retain the study description and the cited variants. Do not join studies on an inconsistent identifier alone.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-864-nexpovio.json) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9329/2023-03-16_AM-RL-XII_Selinexor_D-864_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-9329/2023-03-16_AM-RL-XII_Selinexor_D-864_TrG.pdf#page=10)

### Scemblix · Adults with Philadelphia chromosome-positive chronic myeloid leukaemia in chronic phase previously treated with at least two tyrosine kinase inhibitors · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Decision p. 8 lists gastrointestinal toxicity, whereas Reasons p. 7 refers to gastrointestinal tumours among special-interest events. No tumour effect is inferred.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-865-scemblix.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-5906/2023-03-16_AM-RL-XII_Asciminib_D-865_BAnz.pdf#page=8) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-9336/2023-03-16_AM-RL-XII_Asciminib_D-865_TrG.pdf#page=7)

### Perjeta · Adults receiving adjuvant treatment for HER2-positive early breast cancer at high risk of recurrence · L3 · warning · Statistical uncertainty

**Check statistical interpretation of Ermüdung (PT, schwere UE)**

/decision_results/outcomes/8 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-871-perjeta.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5908/2023-03-16_AM-RL-XII_Pertuzumab_D-871_BAnz.pdf#page=9) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-5908/2023-03-16_AM-RL-XII_Pertuzumab_D-871_BAnz.pdf#page=10)

### Perjeta · Adults receiving adjuvant treatment for HER2-positive early breast cancer at high risk of recurrence · L3 · warning · Assessed population and treatment roles

**Clinical source discrepancy**

Decision p. 3 defines high risk by node positivity or hormone receptor negativity. Reasons p. 6 uses both criteria together. Use the decision definition.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-871-perjeta.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5908/2023-03-16_AM-RL-XII_Pertuzumab_D-871_BAnz.pdf#page=3) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-9338/2023-03-16_AM-RL-XII_Pertuzumab_D-871_TrG.pdf#page=6)

### Perjeta · Adults receiving adjuvant treatment for HER2-positive early breast cancer at high risk of recurrence · L3 · warning · Agency interpretation and analysis choice

**Clinical source discrepancy**

Reasons p. 7 repeats the death counts for recurrence. Decision pp. 3–4 distinguish these endpoints. Retain 256 versus 347 for recurrence and 140 versus 175 for deaths.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-871-perjeta.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5908/2023-03-16_AM-RL-XII_Pertuzumab_D-871_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5908/2023-03-16_AM-RL-XII_Pertuzumab_D-871_BAnz.pdf#page=4) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-9338/2023-03-16_AM-RL-XII_Pertuzumab_D-871_TrG.pdf#page=7)

### Perjeta · Adults receiving adjuvant treatment for HER2-positive early breast cancer at high risk of recurrence · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 9 reports a 10 percentage point difference for grade 3 or 4 events alongside rates of 64.0% and 58.0%. Decision p. 3 and Reasons p. 8 describe grade 3 or higher. Retain the detailed table counts and grade label without the inconsistent difference.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-871-perjeta.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5908/2023-03-16_AM-RL-XII_Pertuzumab_D-871_BAnz.pdf#page=3) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5908/2023-03-16_AM-RL-XII_Pertuzumab_D-871_BAnz.pdf#page=9) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9338/2023-03-16_AM-RL-XII_Pertuzumab_D-871_TrG.pdf#page=8)

### Perjeta · Adults receiving adjuvant treatment for HER2-positive early breast cancer at high risk of recurrence · L3 · warning · Timing, eligibility or historical scope

**Safety result or definition**

Decision p. 9 labels the supplementary all-event row with 19 December 2016. Reasons p. 6 selects 10 January 2022 for safety. Use this later cut for the assessed serious and severe endpoints and omit the supplementary row.

Use the decision or the analysis-specific description identified in the note. Do not impute unreported dates, earlier ratings or subgroup membership.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-871-perjeta.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5908/2023-03-16_AM-RL-XII_Pertuzumab_D-871_BAnz.pdf#page=9) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-9338/2023-03-16_AM-RL-XII_Pertuzumab_D-871_TrG.pdf#page=6)

### Phesgo · Adults receiving adjuvant treatment for HER2-positive early breast cancer at high risk of recurrence · L3 · warning · Statistical uncertainty

**Check statistical interpretation of Ermüdung (PT, schwere UE)**

/decision_results/outcomes/8 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-872-phesgo.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5909/2023-03-16_AM-RL-XII_Pertuzumab-Trastuzumab_D-872_BAnz.pdf#page=9) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-5909/2023-03-16_AM-RL-XII_Pertuzumab-Trastuzumab_D-872_BAnz.pdf#page=10)

### Phesgo · Adults receiving adjuvant treatment for HER2-positive early breast cancer at high risk of recurrence · L3 · warning · Assessed population and treatment roles

**Clinical source discrepancy**

Decision p. 3 defines high risk by node positivity or hormone receptor negativity. Reasons p. 6 uses both criteria together. Use the decision definition.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-872-phesgo.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5909/2023-03-16_AM-RL-XII_Pertuzumab-Trastuzumab_D-872_BAnz.pdf#page=3) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-9339/2023-03-16_AM-RL-XII_Pertuzumab-Trastuzumab_D-872_TrG.pdf#page=6)

### Phesgo · Adults receiving adjuvant treatment for HER2-positive early breast cancer at high risk of recurrence · L3 · warning · Agency interpretation and analysis choice

**Clinical source discrepancy**

Reasons p. 7 repeats the death counts for recurrence. Decision pp. 3–4 distinguish these endpoints. Retain 256 versus 347 for recurrence and 140 versus 175 for deaths.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-872-phesgo.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5909/2023-03-16_AM-RL-XII_Pertuzumab-Trastuzumab_D-872_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5909/2023-03-16_AM-RL-XII_Pertuzumab-Trastuzumab_D-872_BAnz.pdf#page=4) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-9339/2023-03-16_AM-RL-XII_Pertuzumab-Trastuzumab_D-872_TrG.pdf#page=7)

### Phesgo · Adults receiving adjuvant treatment for HER2-positive early breast cancer at high risk of recurrence · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 9 reports a 10 percentage point difference for grade 3 or 4 events alongside rates of 64.0% and 58.0%. Decision p. 3 and Reasons p. 8 describe grade 3 or higher. Retain the detailed table counts and grade label without the inconsistent difference.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-872-phesgo.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5909/2023-03-16_AM-RL-XII_Pertuzumab-Trastuzumab_D-872_BAnz.pdf#page=3) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5909/2023-03-16_AM-RL-XII_Pertuzumab-Trastuzumab_D-872_BAnz.pdf#page=9) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9339/2023-03-16_AM-RL-XII_Pertuzumab-Trastuzumab_D-872_TrG.pdf#page=8)

### Phesgo · Adults receiving adjuvant treatment for HER2-positive early breast cancer at high risk of recurrence · L3 · warning · Timing, eligibility or historical scope

**Safety result or definition**

Decision p. 9 labels the supplementary all-event row with 19 December 2016. Reasons p. 6 selects 10 January 2022 for safety. Use this later cut for the assessed serious and severe endpoints and omit the supplementary row.

Use the decision or the analysis-specific description identified in the note. Do not impute unreported dates, earlier ratings or subgroup membership.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-872-phesgo.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5909/2023-03-16_AM-RL-XII_Pertuzumab-Trastuzumab_D-872_BAnz.pdf#page=9) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-9339/2023-03-16_AM-RL-XII_Pertuzumab-Trastuzumab_D-872_TrG.pdf#page=6)

### Tecartus · Adults aged at least 26 years with relapsed or refractory B-cell precursor acute lymphoblastic leukaemia · L3 · warning · Assessed population and treatment roles

**Clinical source discrepancy**

Decision p. 2 includes age 26. Reasons p. 5 describes a subset older than 26. Preserve the decision threshold and avoid assuming the age distribution within the subset.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-875-tecartus.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-5907/2023-03-16_AM-RL-XII_Brexucabtagen-Autoleucel_D-875_BAnz.pdf#page=2) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-9337/2023-03-16_AM-RL-XII_Brexucabtagen-Autoleucel_D-875_TrG.pdf#page=5)

### Tecartus · Adults aged at least 26 years with relapsed or refractory B-cell precursor acute lymphoblastic leukaemia · L3 · warning · Analysis population and denominators

**Check reported estimate against table**

Decision pp. 4 and 7 show central remission assessment in 58 and investigator assessment in 81. Reasons p. 8 attributes both percentages and 47 responders to phase II. Preserve table denominators and omit response duration pending clarification.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-875-tecartus.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5907/2023-03-16_AM-RL-XII_Brexucabtagen-Autoleucel_D-875_BAnz.pdf#page=4) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-5907/2023-03-16_AM-RL-XII_Brexucabtagen-Autoleucel_D-875_BAnz.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9337/2023-03-16_AM-RL-XII_Brexucabtagen-Autoleucel_D-875_TrG.pdf#page=8)

### Tecartus · Adults aged at least 26 years with relapsed or refractory B-cell precursor acute lymphoblastic leukaemia · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Reasons p. 5 describes remission with or without complete haematological recovery. Reasons p. 7 also mentions allogeneic transplantation. Use the two components tabulated in Decision p. 4.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-875-tecartus.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5907/2023-03-16_AM-RL-XII_Brexucabtagen-Autoleucel_D-875_BAnz.pdf#page=4) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-9337/2023-03-16_AM-RL-XII_Brexucabtagen-Autoleucel_D-875_TrG.pdf#page=5) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-9337/2023-03-16_AM-RL-XII_Brexucabtagen-Autoleucel_D-875_TrG.pdf#page=7)

### Tecartus · Adults aged at least 26 years with relapsed or refractory B-cell precursor acute lymphoblastic leukaemia · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 5 describes 61 severe events among 63 recipients as grade 3 or 4, while Reasons p. 9 describes grade 3 or higher. Use the decision table label.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-875-tecartus.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5907/2023-03-16_AM-RL-XII_Brexucabtagen-Autoleucel_D-875_BAnz.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9337/2023-03-16_AM-RL-XII_Brexucabtagen-Autoleucel_D-875_TrG.pdf#page=9)

### Tecartus · Adults aged at least 26 years with relapsed or refractory B-cell precursor acute lymphoblastic leukaemia · L3 · warning · Timing, eligibility or historical scope

**Check reported estimate against table**

Reasons p. 5 describes the July 2021 cut as 21 months of median follow-up. Reasons p. 7 gives 25.1 months of median observation for the full set. Use the cutoff date and avoid equating the durations.

Use the decision or the analysis-specific description identified in the note. Do not impute unreported dates, earlier ratings or subgroup membership.

[JSON](../data/DE/assessments/DE-GBA-2022-10-01-D-875-tecartus.json) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-9337/2023-03-16_AM-RL-XII_Brexucabtagen-Autoleucel_D-875_TrG.pdf#page=5) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-9337/2023-03-16_AM-RL-XII_Brexucabtagen-Autoleucel_D-875_TrG.pdf#page=7)

### Vabysmo · Adults with visual impairment due to diabetic macular oedema · L3 · warning · Statistical uncertainty

**Safety result or definition**

Decision p. 5 attributes the YOSEMITE serious ocular event interval crossing one despite p = 0.038 to different methods. Reasons p. 7 describes no significant difference in either study. Preserve both and the inconclusive pooled estimate.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-866-vabysmo.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5955/2023-04-06_AM-RL-XII_Faricimab_D-866_BAnz.pdf#page=5) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-9415/2023-04-06_AM-RL-XII_Faricimab_D-866_TrG.pdf#page=7)

### Vabysmo · Adults with visual impairment due to diabetic macular oedema · L3 · warning · Outcome definition or method

**Check reported estimate against table**

Decision p. 4 labels continuous NEI VFQ-25 contrasts as risk ratios, but Decision p. 5 footnote h defines mean differences. The YOSEMITE composite arm changes also appear inconsistent with the printed negative contrast. Preserve the published estimates as differences.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-866-vabysmo.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5955/2023-04-06_AM-RL-XII_Faricimab_D-866_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5955/2023-04-06_AM-RL-XII_Faricimab_D-866_BAnz.pdf#page=5)

### Zokinvy · People aged ≥12 months with genetically confirmed Hutchinson-Gilford progeria syndrome or processing-deficient progeroid laminopathy associated with a heterozygous LMNA mutation with progerin-like protein accumulation or homozygous or compound heterozygous ZMPSTE24 mutations · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 4 prints 8 responders (23%) against 22 paired observations in ProLon2. The denominator and percentage do not agree. Keep the supplementary definition without inferring a response rate.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-870-zokinvy.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5949/2023-04-06_AM-RL-XII_Lonafarnib_D-870_BAnz.pdf#page=4)

### Zokinvy · People aged ≥12 months with genetically confirmed Hutchinson-Gilford progeria syndrome or processing-deficient progeroid laminopathy associated with a heterozygous LMNA mutation with progerin-like protein accumulation or homozygous or compound heterozygous ZMPSTE24 mutations · L3 · warning · Agency interpretation and analysis choice

**Safety result or definition**

Decision p. 5 lists adverse events in 34/35 ProLon2 participants and serious myocardial infarction in 3/35 (9%). Reasons p. 9 reports events in all participants and myocardial infarction in 11%. Omit the disputed rows and retain the serious event totals.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-870-zokinvy.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5949/2023-04-06_AM-RL-XII_Lonafarnib_D-870_BAnz.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9409/2023-04-06_AM-RL-XII_Lonafarnib_D-870_TrG.pdf#page=9)

### Zokinvy · People aged ≥12 months with genetically confirmed Hutchinson-Gilford progeria syndrome or processing-deficient progeroid laminopathy associated with a heterozygous LMNA mutation with progerin-like protein accumulation or homozygous or compound heterozygous ZMPSTE24 mutations · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 5 specifies grades 3 or 4 for severe adverse events while Reasons p. 9 describes grade ≥3. Use the decision table definition.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-870-zokinvy.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5949/2023-04-06_AM-RL-XII_Lonafarnib_D-870_BAnz.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9409/2023-04-06_AM-RL-XII_Lonafarnib_D-870_TrG.pdf#page=9)

### Orgovyx · Adult men with advanced hormone-sensitive prostate cancer, including metastatic disease · L3 · warning · Statistical uncertainty

**Check statistical interpretation of kardiovaskuläre Ereignisse, die zum Tod führen o, p**

/decision_results/outcomes/3 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-873-orgovyx.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-5954/2023-04-06_AM-RL-XII_Relugolix_D-873_BAnz.pdf#page=8)

### Orgovyx · Adult men with advanced hormone-sensitive prostate cancer, including metastatic disease · L3 · warning · Statistical uncertainty

**Check statistical interpretation of kardiovaskuläre Ereignisse, die zum Tod führen o, p**

/decision_results/outcomes/5 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-873-orgovyx.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-5954/2023-04-06_AM-RL-XII_Relugolix_D-873_BAnz.pdf#page=8) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5954/2023-04-06_AM-RL-XII_Relugolix_D-873_BAnz.pdf#page=9)

### Orgovyx · Adult men with advanced hormone-sensitive prostate cancer, including metastatic disease · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Decision p. 6 and Decision p. 9 note c describe the first EQ-5D decline of at least 15 points. Reasons p. 10 describes sustained decline. Use the decision definition and avoid inferring durability.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-873-orgovyx.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5954/2023-04-06_AM-RL-XII_Relugolix_D-873_BAnz.pdf#page=6) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5954/2023-04-06_AM-RL-XII_Relugolix_D-873_BAnz.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-9414/2023-04-06_AM-RL-XII_Relugolix_D-873_TrG.pdf#page=10)

### Orgovyx · Adult men with advanced hormone-sensitive prostate cancer, including metastatic disease · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 8 reports severe events as CTCAE grades 3 or 4. Reasons p. 11 uses grade ≥3. Preserve the table definition. Decision p. 8 does not repeat the intervention denominator for severe events or discontinuations. Keep the printed counts and percentages.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-873-orgovyx.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-5954/2023-04-06_AM-RL-XII_Relugolix_D-873_BAnz.pdf#page=8) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-9414/2023-04-06_AM-RL-XII_Relugolix_D-873_TrG.pdf#page=11)

### Orgovyx · Adult men with advanced hormone-sensitive prostate cancer, including metastatic disease · L3 · warning · Statistical uncertainty

**Safety result or definition**

Decision p. 8 reports p = 0.05 with a discontinuation interval spanning 1. Reasons p. 11 interprets the difference as non-significant. Decision pp. 8–10 also show exact tests and asymptotic intervals that disagree for individual cardiovascular components. Retain the composite estimates and limitations.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-873-orgovyx.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-5954/2023-04-06_AM-RL-XII_Relugolix_D-873_BAnz.pdf#page=8) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5954/2023-04-06_AM-RL-XII_Relugolix_D-873_BAnz.pdf#page=9) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-5954/2023-04-06_AM-RL-XII_Relugolix_D-873_BAnz.pdf#page=10) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-9414/2023-04-06_AM-RL-XII_Relugolix_D-873_TrG.pdf#page=11)

### Amvuttra · Adults with hereditary transthyretin amyloidosis and stage 1 or 2 polyneuropathy · L3 · warning · Statistical uncertainty

**Check statistical interpretation of Erkrankungen des Gastrointestinaltrakts (SOC, SUE)s**

/decision_results/outcomes/6 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-877-amvuttra.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5953/2023-04-06_AM-RL-XII_Vutrisiran_D-877_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5953/2023-04-06_AM-RL-XII_Vutrisiran_D-877_BAnz.pdf#page=6)

### Amvuttra · Adults with hereditary transthyretin amyloidosis and stage 1 or 2 polyneuropathy · L3 · warning · Statistical uncertainty

**Check reported estimate against table**

Decision pp. 5–6 report p = 0.031 with intervals including 1 for the injury and gastrointestinal event categories. Decision p. 6 note o explains different calculation methods for the injury result. Retain the printed intervals and tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-877-amvuttra.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5953/2023-04-06_AM-RL-XII_Vutrisiran_D-877_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5953/2023-04-06_AM-RL-XII_Vutrisiran_D-877_BAnz.pdf#page=6)

### Lynparza · Adult women with FIGO stage III or IV high-grade epithelial ovarian, fallopian tube or primary peritoneal cancer, homologous recombination deficiency from BRCA1/2 mutation and/or genomic instability, and complete or partial response after first-line platinum chemotherapy plus bevacizumab · L3 · warning · Timing, eligibility or historical scope

**Check reported estimate against table**

Decision p. 3 and Reasons p. 7 assign morbidity to 22 March 2020. Decision p. 4 marks first progression-free survival with note c, which Decision p. 8 dates to 22 March 2022. Retain the endpoint-specific footnote for progression.

Use the decision or the analysis-specific description identified in the note. Do not impute unreported dates, earlier ratings or subgroup membership.

[JSON](../data/DE/assessments/DE-GBA-2022-11-01-D-885-lynparza.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5972/2023-04-20_AM-RL-XII_Olaparib_D-885_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5972/2023-04-20_AM-RL-XII_Olaparib_D-885_BAnz.pdf#page=4) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-5972/2023-04-20_AM-RL-XII_Olaparib_D-885_BAnz.pdf#page=8) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-9440/2023-04-20_AM-RL-XII_Olaparib_D-885_TrG.pdf#page=7)

### Quviviq · Adults with insomnia symptoms lasting at least three months and substantially impairing daytime activity, for use up to four weeks · L3 · warning · Outcome definition or method

**Safety result or definition**

Decision p. 6 labels the event category as serious adverse events (SUE). Reasons p. 8 calls the category severe events. Retain the decision label and assign no severity threshold.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2022-11-15-D-891-quviviq.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6008/2023-05-12_AM-RL-XII_Daridorexant_D-891_BAnz.pdf#page=6) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9491/2023-05-12_AM-RL-XII_Daridorexant_D-891_TrG.pdf#page=8)

### Brukinsa · Adults with relapsed or refractory chronic lymphocytic leukaemia · L3 · warning · Reported counts, percentages or differences

**Safety result or definition**

Decision p. 8 gives 15.4% and 22.2% discontinuations with a stated absolute difference of 6.6 percentage points. The draft uses the arm figures and reported risk ratio without that inconsistent difference.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2022-12-15-D-903-brukinsa.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6047/2023-06-15_AM-RL-XII_Zanubrutinib_D-903_BAnz.pdf#page=8)

### Pluvicto · Adults with progressive PSMA-positive metastatic castration-resistant prostate cancer after androgen receptor pathway inhibition and taxane-based chemotherapy · L3 · warning · Analysis population and denominators

**Safety result or definition**

Decision pp. 4, 6 report 385 and 196 randomised and safety denominators of 366 and 167 in the amended cohort. Reasons p. 8 reports 16 and 32 untreated, which do not reconcile with those safety denominators by arm. The draft retains the decision denominators without deriving treatment counts.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2023-01-15-D-894-pluvicto.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6071/2023-07-06_AM-RL-XII_%28177Lu%29Lutetiumvipivotidtetraxetan_D-894_BAnz.pdf#page=4) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6071/2023-07-06_AM-RL-XII_%28177Lu%29Lutetiumvipivotidtetraxetan_D-894_BAnz.pdf#page=6) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9844/2023-07-06_AM-RL-XII_%28177Lu%29Lutetiumvipivotidtetraxetan_D-894_TrG.pdf#page=8)

### Lynparza · Adults with metastatic castration-resistant prostate cancer (mCRPC) for whom chemotherapy is not clinically indicated · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 7 reports 12 control FACT-P events as 36.1% for a nominal subgroup of 38. Decision p. 9 notes unclear missing assessments. The draft uses the reported time-to-event effect without reproducing this inconsistent percentage.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2023-01-15-D-900-lynparza.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6073/2023-07-06_AM-RL-XII_Olaparib_D-900_BAnz.pdf#page=7) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-6073/2023-07-06_AM-RL-XII_Olaparib_D-900_BAnz.pdf#page=9)

### Carvykti · Adults with relapsed and refractory multiple myeloma progressing during their last treatment after at least three treatments including an immunomodulator, a proteasome inhibitor and an anti-CD38 antibody · L3 · warning · Analysis population and denominators

**Check analysis population**

Reasons p. 5 describes 35 and 118 enrolled in the two CARTITUDE-1 phases. Decision pp. 3–7 use 124 in the intention-to-treat analyses. Keep this analysis denominator without inferring an infused count.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2023-02-15-D-919-carvykti.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6126/2023-08-17_AM-RL-XII_Ciltacabtagen%20autoleucel_D-919_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6126/2023-08-17_AM-RL-XII_Ciltacabtagen%20autoleucel_D-919_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6126/2023-08-17_AM-RL-XII_Ciltacabtagen%20autoleucel_D-919_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6126/2023-08-17_AM-RL-XII_Ciltacabtagen%20autoleucel_D-919_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6126/2023-08-17_AM-RL-XII_Ciltacabtagen%20autoleucel_D-919_BAnz.pdf#page=7) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-9716/2023-08-17_AM-RL-XII_Ciltacabtagen%20autoleucel_D-919_TrG.pdf#page=5)

### Kerendia · Adults with stage 1 or 2 chronic kidney disease with albuminuria associated with type 2 diabetes · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Decision p. 9 defines qualifying dialysis as at least 30 days and includes further end-stage disease criteria. Reasons p. 9 summarises dialysis as over 30 days and states the definition differs between assessments. Keep the decision definition for this group.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2023-03-01-D-909-kerendia.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-6130/2023-08-17_AM-RL-XII_Finerenon_D-909_BAnz.pdf#page=9) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9720/2023-08-17_AM-RL-XII_Finerenon_D-909_TrG.pdf#page=9)

### Spravato · Adults with treatment-resistant major depression who have not responded to at least two different antidepressant treatments during the current moderate to severe episode · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Reasons pp. 8–9 describe MADRS ≤10 for the primary endpoint, but Reasons p. 9 and Decision pp. 4–6 use ≤12 for the assessed remission results. Keep the two thresholds separate.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2023-03-15-D-930-spravato.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6170/2023-09-21_AM-RL-XII_Esketamin_D-930_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6170/2023-09-21_AM-RL-XII_Esketamin_D-930_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6170/2023-09-21_AM-RL-XII_Esketamin_D-930_BAnz.pdf#page=6) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9779/2023-09-21_AM-RL-XII_Esketamin_D-930_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9779/2023-09-21_AM-RL-XII_Esketamin_D-930_TrG.pdf#page=9)

### Dupixent · Adults with moderate to severe prurigo nodularis who are candidates for systemic treatment · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Decision pp. 4–5 and Decision p. 8 attach inconsistent scale footnotes to sleep and PGIC. Use the table threshold and direction from Reasons p. 10 for sleep and the specific PGIC definition in footnote j.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2023-04-01-D-915-dupixent.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6205/2023-10-05_AM-RL-XII_Dupilumab_D-915_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6205/2023-10-05_AM-RL-XII_Dupilumab_D-915_BAnz.pdf#page=5) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6205/2023-10-05_AM-RL-XII_Dupilumab_D-915_BAnz.pdf#page=8) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-9828/2023-10-05_AM-RL-XII_Dupilumab_D-915_TrG.pdf#page=10)

### Wakix · Children and adolescents aged 6–17 with narcolepsy with or without cataplexy · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision pp. 4–5 report 28 and 9 cataplexy responders as 38.9% and 23.7%. Neither the 56 and 28 with data nor the 61 and 29 with type 1 narcolepsy at baseline yield these percentages despite note f. Preserve the printed percentages without assigning a subgroup denominator.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2023-04-01-D-916-wakix.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6167/2023-09-21_AM-RL-XII_Pitolisant_D-916_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6167/2023-09-21_AM-RL-XII_Pitolisant_D-916_BAnz.pdf#page=5)

### Imfinzi · Adults receiving first-line treatment for unresectable or metastatic biliary tract cancer · L3 · warning · Reported counts, percentages or differences

**Safety result or definition**

Decision p. 8 prints 18/402 as 3.7% for serious fever. Keep the printed count and percentage. Note h explains discordance of interval and p-value.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2023-04-01-D-920-imfinzi.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6200/2023-10-05_AM-RL-XII_Durvalumab_D-920_BAnz.pdf#page=8)

### Imfinzi · Adults receiving first-line treatment for unresectable or metastatic biliary tract cancer · L3 · warning · TOPAZ-1 safety contrasts

**Safety result or definition**

Decision p. 7 prints a risk ratio of 0.98 for grade ≥3 events and 1.00 for discontinuation. The counts and interval widths appear inconsistent with these rows. Retain the published contrasts without reallocation. Reasons p. 10 finds neither significant.

Retain the printed ratios and the agency conclusion. Do not reassign the ratios by interval width.

[JSON](../data/DE/assessments/DE-GBA-2023-04-01-D-920-imfinzi.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6200/2023-10-05_AM-RL-XII_Durvalumab_D-920_BAnz.pdf#page=7) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-9823/2023-10-05_AM-RL-XII_Durvalumab_D-920_TrG.pdf#page=10)

### Imfinzi · Adults receiving first-line therapy for advanced or unresectable hepatocellular carcinoma with Child-Pugh A or B cirrhosis or no cirrhosis · L1 · audit · IMbrave150 data cut number

**Safety result or definition**

Reasons pp. 8–10 refer to 31 August 2020 as both the third and second IMbrave150 cut. Use the dates in Decision pp. 4 and 8 for survival and safety.

Use the dated cuts for survival and safety. Keep the differing ordinal labels in the note.

[JSON](../data/DE/assessments/DE-GBA-2023-04-01-D-922-imfinzi.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6203/2023-10-05_AM-RL-XII_Durvalumab_D-922_BAnz.pdf#page=4) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6203/2023-10-05_AM-RL-XII_Durvalumab_D-922_BAnz.pdf#page=8) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9826/2023-10-05_AM-RL-XII_Durvalumab_D-922_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9826/2023-10-05_AM-RL-XII_Durvalumab_D-922_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-9826/2023-10-05_AM-RL-XII_Durvalumab_D-922_TrG.pdf#page=10)

### Imjudo · Adults receiving first-line therapy for advanced or unresectable hepatocellular carcinoma with Child-Pugh A or B cirrhosis or no cirrhosis · L1 · audit · IMbrave150 data cut number

**Safety result or definition**

Reasons pp. 8–10 refer to 31 August 2020 as both the third and second IMbrave150 cut. Use the dates in Decision pp. 4 and 8 for survival and safety.

Use the dated cuts for survival and safety. Keep the differing ordinal labels in the note.

[JSON](../data/DE/assessments/DE-GBA-2023-04-01-D-924-imjudo.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6204/2023-10-05_AM-RL-XII_Tremelimumab_D-924_BAnz.pdf#page=4) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6204/2023-10-05_AM-RL-XII_Tremelimumab_D-924_BAnz.pdf#page=8) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9827/2023-10-05_AM-RL-XII_Tremelimumab_D-924_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9827/2023-10-05_AM-RL-XII_Tremelimumab_D-924_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-9827/2023-10-05_AM-RL-XII_Tremelimumab_D-924_TrG.pdf#page=10)

### Dupixent · Children aged 6 months to 5 years with severe atopic dermatitis who are candidates for systemic treatment · L3 · warning · Timing, eligibility or historical scope

**Clinical source discrepancy**

Decision p. 7 carries week 52 column headings in the PRESCHOOL table. Decision pp. 6–8 and Reasons pp. 7–8 identify the 16-week analysis, which is used here.

Use the decision or the analysis-specific description identified in the note. Do not impute unreported dates, earlier ratings or subgroup membership.

[JSON](../data/DE/assessments/DE-GBA-2023-04-01-D-925-dupixent.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6171/2023-09-21_AM-RL-XII_Dupilumab_D-925_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6171/2023-09-21_AM-RL-XII_Dupilumab_D-925_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6171/2023-09-21_AM-RL-XII_Dupilumab_D-925_BAnz.pdf#page=8) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-9780/2023-09-21_AM-RL-XII_Dupilumab_D-925_TrG.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9780/2023-09-21_AM-RL-XII_Dupilumab_D-925_TrG.pdf#page=8)

### Dupixent · Children aged 6 months to 5 years with severe atopic dermatitis who are candidates for systemic treatment · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 4 shows 33/189 (17.6%) for SCORAD 75 and Decision p. 6 shows 11/79 (14.1%) for itch. Keep the reported percentages despite differences from the displayed fractions.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2023-04-01-D-925-dupixent.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6171/2023-09-21_AM-RL-XII_Dupilumab_D-925_BAnz.pdf#page=4) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6171/2023-09-21_AM-RL-XII_Dupilumab_D-925_BAnz.pdf#page=6)

### Blenrep · Adults with multiple myeloma after at least four therapies, refractory to at least one proteasome inhibitor, an immunomodulatory drug and an anti-CD38 monoclonal antibody, with progression during the last therapy · L3 · warning · Agency interpretation and analysis choice

**Clinical source discrepancy**

Decision p. 2 states a statutory non-quantifiable benefit without a separate certainty term. Reasons p. 12 explicitly describes the evidence as a hint. Preserve the formal wording and distinguish the reasons in the narrative.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2023-04-01-D-927-blenrep.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-6206/2023-10-05_AM-RL-XII_Belantamab-Mafodotin_D-927_BAnz.pdf#page=2) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-9829/2023-10-05_AM-RL-XII_Belantamab-Mafodotin_D-927_TrG.pdf#page=12)

### Blenrep · Adults with multiple myeloma after at least four therapies, refractory to at least one proteasome inhibitor, an immunomodulatory drug and an anti-CD38 monoclonal antibody, with progression during the last therapy · L3 · warning · Timing, eligibility or historical scope

**Clinical source discrepancy**

Decision p. 2 dates the decision to 5 October 2023. Reasons p. 4 mentions 21 September 2023. Use the date on the decision.

Use the decision or the analysis-specific description identified in the note. Do not impute unreported dates, earlier ratings or subgroup membership.

[JSON](../data/DE/assessments/DE-GBA-2023-04-01-D-927-blenrep.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-6206/2023-10-05_AM-RL-XII_Belantamab-Mafodotin_D-927_BAnz.pdf#page=2) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-9829/2023-10-05_AM-RL-XII_Belantamab-Mafodotin_D-927_TrG.pdf#page=4)

### Nubeqa · Adult men with metastatic hormone-sensitive prostate cancer · L3 · warning · Analysis population and denominators

**Safety result or definition**

Decision pp. 3–4 and Reasons p. 7 report 651 and 654 randomised patients, while Decision pp. 6–7 use 652 and 650 for the safety update. Preserve the separate denominators.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2023-04-01-D-928-nubeqa.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6173/2023-09-21_AM-RL-XII_Darolutamid_D-928_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6173/2023-09-21_AM-RL-XII_Darolutamid_D-928_BAnz.pdf#page=4) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6173/2023-09-21_AM-RL-XII_Darolutamid_D-928_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6173/2023-09-21_AM-RL-XII_Darolutamid_D-928_BAnz.pdf#page=7) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-9782/2023-09-21_AM-RL-XII_Darolutamid_D-928_TrG.pdf#page=7)

### Ebvallo · Patients aged 2 years or older with relapsed or refractory Epstein–Barr virus-positive post-transplant lymphoproliferative disease after at least one antineoplastic treatment, including chemotherapy after solid organ transplantation unless unsuitable · L3 · warning · Agency interpretation and analysis choice

**Check reported estimate against table**

Decision p. 3 gives median survival of 16.4 months in the ALLELE solid organ cohort after rituximab and chemotherapy. Reasons p. 8 says neither study reached the median. Use the cohort table.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2023-04-15-D-939-ebvallo.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6212/2023-10_05_AM-RL-XII_Tabelecleucel_D-939_BAnz.pdf#page=3) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9838/2023-10_05_AM-RL-XII_Tabelecleucel_D-939_TrG.pdf#page=8)

### Ebvallo · Patients aged 2 years or older with relapsed or refractory Epstein–Barr virus-positive post-transplant lymphoproliferative disease after at least one antineoplastic treatment, including chemotherapy after solid organ transplantation unless unsuitable · L3 · warning · Assessed population and treatment roles

**Check analysis population**

Reasons pp. 7–8 sometimes label the analysed solid organ cohort as rituximab alone. Decision pp. 3 and 6 and Reasons p. 6 identify the retained cohort as rituximab plus chemotherapy.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2023-04-15-D-939-ebvallo.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6212/2023-10_05_AM-RL-XII_Tabelecleucel_D-939_BAnz.pdf#page=3) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6212/2023-10_05_AM-RL-XII_Tabelecleucel_D-939_BAnz.pdf#page=6) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-9838/2023-10_05_AM-RL-XII_Tabelecleucel_D-939_TrG.pdf#page=6) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-9838/2023-10_05_AM-RL-XII_Tabelecleucel_D-939_TrG.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9838/2023-10_05_AM-RL-XII_Tabelecleucel_D-939_TrG.pdf#page=8)

### Ebvallo · Patients aged 2 years or older with relapsed or refractory Epstein–Barr virus-positive post-transplant lymphoproliferative disease after at least one antineoplastic treatment, including chemotherapy after solid organ transplantation unless unsuitable · L3 · warning · Agency interpretation and analysis choice

**Safety result or definition**

Decision p. 5 reports 57% grade 3 or 4 events in the ALLELE stem cell cohort. Reasons p. 10 summarises severe events as 63%–86%. Retain the individual cohort table.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2023-04-15-D-939-ebvallo.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6212/2023-10_05_AM-RL-XII_Tabelecleucel_D-939_BAnz.pdf#page=5) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-9838/2023-10_05_AM-RL-XII_Tabelecleucel_D-939_TrG.pdf#page=10)

### Ebvallo · Patients aged 2 years or older with relapsed or refractory Epstein–Barr virus-positive post-transplant lymphoproliferative disease after at least one antineoplastic treatment, including chemotherapy after solid organ transplantation unless unsuitable · L3 · warning · Analysis population and denominators

**Check analysis population**

Reasons p. 5 describes seven EBV-CTL-201 solid organ recipients previously given rituximab and chemotherapy. Decision pp. 7–8 report six analysed. Use endpoint denominators.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2023-04-15-D-939-ebvallo.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6212/2023-10_05_AM-RL-XII_Tabelecleucel_D-939_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6212/2023-10_05_AM-RL-XII_Tabelecleucel_D-939_BAnz.pdf#page=8) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-9838/2023-10_05_AM-RL-XII_Tabelecleucel_D-939_TrG.pdf#page=5)

### Libtayo · Adults with recurrent or metastatic cervical cancer progressing during or after first-line platinum chemotherapy · L3 · warning · Statistical uncertainty

**Safety result or definition**

Decision pp. 6–7 report a severe hepatobiliary event hazard ratio of 7.52 with a 95% interval of 0.96–58.87 and p = 0.024. Reasons p. 15 describes a significant disadvantage. Keep the published interval and test together.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2023-05-01-D-931-libtayo.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6234/2023-10-19_AM-RL-XII_Cemiplimab_D-931_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6234/2023-10-19_AM-RL-XII_Cemiplimab_D-931_BAnz.pdf#page=7) · [Reasons p. 15](https://www.g-ba.de/downloads/40-268-9887/2023-10-19_AM-RL-XII_Cemiplimab_D-931_TrG.pdf#page=15)

### Libtayo · Adults with recurrent or metastatic cervical cancer progressing during or after first-line platinum chemotherapy · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Decision p. 7 note f identifies inconsistent reporting of adjustment for region in the questionnaire analysis. Leave regional stratification unspecified.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2023-05-01-D-931-libtayo.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6234/2023-10-19_AM-RL-XII_Cemiplimab_D-931_BAnz.pdf#page=7)

### Hemgenix · Adults with severe or moderately severe haemophilia B (congenital factor IX deficiency) and no history of factor IX inhibitors · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 6 lists infections and infestations of any severity as 40/54 (47%). The count and percentage disagree. This estimate is omitted from the summary.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2023-05-01-D-937-hemgenix.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6233/2023-10-19_AM-RL-XII_Etranacogen-Dezaparvovec_D-937_BAnz.pdf#page=6)

### Imcivree · Adults and children aged six and older with genetically confirmed Bardet–Biedl syndrome (BBS) treated for obesity and hunger control · L3 · warning · Timing, eligibility or historical scope

**Check analysis population**

Decision p. 6 footnote d places the supplementary week 52 analysis at age 12 and above. Reasons p. 7 describes participants older than 12. The assessment uses the 14-week comparison.

Use the decision or the analysis-specific description identified in the note. Do not impute unreported dates, earlier ratings or subgroup membership.

[JSON](../data/DE/assessments/DE-GBA-2023-05-15-D-941-imcivree.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6263/2023-11-02_AM-RL-XII_Setmelanotid_D-941_BAnz.pdf#page=6) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-9934/2023-11-02_AM-RL-XII_Setmelanotid_D-941_TrG.pdf#page=7)

### Entresto · Children and adolescents aged 1–17 with symptomatic chronic heart failure and left ventricular dysfunction · L3 · warning · Statistical uncertainty

**Check statistical interpretation of Erkrankungen des Nervensystems (SOC, SUEs)o**

/decision_results/outcomes/9 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2023-06-15-D-940-entresto.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6325/2023-12-07_AM-RL-XII_Sacubitril-Valsartan_D-940_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6325/2023-12-07_AM-RL-XII_Sacubitril-Valsartan_D-940_BAnz.pdf#page=6)

### Tibsovo · Adults with newly diagnosed acute myeloid leukaemia with an IDH1-R132 mutation who are ineligible for standard induction chemotherapy · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 4 lists 73 and 75 beside transfusion independence rates of 75.6% and 64.0% for 34 and 16 responders. Reasons pp. 5–6 limits interpretation to participants with sufficient observation. Avoid attaching the percentages to the full randomised denominators.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2023-07-15-D-954-tibsovo.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6410/2024-01-18_AM-RL-XII_Ivosidenib_D-954_BAnz.pdf#page=4) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-10146/2024-01-18_AM-RL-XII_Ivosidenib_D-954_TrG.pdf#page=5) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-10146/2024-01-18_AM-RL-XII_Ivosidenib_D-954_TrG.pdf#page=6)

### Tibsovo · Adults with newly diagnosed acute myeloid leukaemia with an IDH1-R132 mutation who are ineligible for standard induction chemotherapy · L3 · warning · Statistical uncertainty

**Safety result or definition**

Decision p. 7 reports grade ≥3 decreased appetite with a hazard ratio of 0.13 (95% CI 0.02–1.08) and p = 0.026. The interval includes 1. Preserve both in the source table without using this outcome to infer an overall safety benefit.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2023-07-15-D-954-tibsovo.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6410/2024-01-18_AM-RL-XII_Ivosidenib_D-954_BAnz.pdf#page=7)

### Pombiliti · Adults with late-onset Pompe disease (acid alpha-glucosidase deficiency) · L3 · warning · Outcome definition or method

**Safety result or definition**

Decision p. 7 gives serious adverse events and labels the metric only as an effect estimate. Reasons p. 8 refers to severe events and reasons p. 9 refers to serious events. Retain the decision label and avoid assigning a severity grade or an unprinted measure.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2023-08-01-D-964-pombiliti.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6454/2024-02-01_AM-RL-XII_Cipaglucosidase-alfa_D-964_BAnz.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-10198/2024-02-01_AM-RL-XII_Cipaglucosidase-alfa_D-964_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-10198/2024-02-01_AM-RL-XII_Cipaglucosidase-alfa_D-964_TrG.pdf#page=9)

### Opdivo · Adults receiving neoadjuvant therapy for resectable non-small cell lung cancer at high risk of recurrence with PD-L1 expression on at least 1% of tumour cells · L3 · warning · Statistical uncertainty

**Check statistical interpretation of Stoffwechsel- und Ernährungs- störungen (SOC, schwere UE)h**

/decision_results/outcomes/7 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2023-08-01-D-966-opdivo.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6451/2024-02-01_AM-RL-XII_Nivolumab_D-966_BAnz.pdf#page=6)

### Lonsurf · Adults with metastatic colorectal cancer after two cancer therapies including fluoropyrimidine-, oxaliplatin- and irinotecan-based chemotherapy and anti-VEGF and/or anti-EGFR agents · L3 · warning · Analysis population and denominators

**Check reported estimate against table**

Decision p. 4 lists 264 intervention participants for progression-free survival alongside 206 events (83.7%). Reasons p. 6 gives 246 assigned per arm. No denominator inferred. Retained the agency’s qualitative interpretation.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2023-08-15-D-968-lonsurf.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6475/2024-02-15_AM-RL-XII_Trifluridin_Tipiracil_D-968_BAnz.pdf#page=4) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-10240/2024-02-15_AM-RL-XII_Trifluridin_Tipiracil_D-968_TrG.pdf#page=6)

### Voxzogo · Patients aged at least 2 with achondroplasia and open growth plates · L3 · warning · Statistical uncertainty

**Check reported estimate against table**

Decision p. 11 reports an injection site reaction interval crossing one in study 206 with p = 0.042. Used the pooled estimate per Reasons pp. 7–11.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2023-09-01-D-979-voxzogo.json) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-6485/2024-02-15_AM-RL-XII_Vosoritid_D-979_BAnz.pdf#page=11) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-10254/2024-02-15_AM-RL-XII_Vosoritid_D-979_TrG.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-10254/2024-02-15_AM-RL-XII_Vosoritid_D-979_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-10254/2024-02-15_AM-RL-XII_Vosoritid_D-979_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-10254/2024-02-15_AM-RL-XII_Vosoritid_D-979_TrG.pdf#page=10) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-10254/2024-02-15_AM-RL-XII_Vosoritid_D-979_TrG.pdf#page=11)

### Skytrofa · Children and adolescents aged 3 to under 18 with growth failure due to inadequate growth hormone secretion · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Decision pp. 4–6 contain misaligned model footnotes for standardised height. Reasons pp. 5–6 identify the prespecified repeated measures analysis in heiGHt and the post hoc covariance analysis. Kept the model labels in the table and the interpretation in the reasons.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2023-09-15-D-972-skytrofa.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6495/2024-03-07_AM-RL-XII_Lonapegsomatropin_D-972_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6495/2024-03-07_AM-RL-XII_Lonapegsomatropin_D-972_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6495/2024-03-07_AM-RL-XII_Lonapegsomatropin_D-972_BAnz.pdf#page=6) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-10275/2024-03-07_AM-RL-XII_Lonapegsomatropin_D-972_TrG.pdf#page=5) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-10275/2024-03-07_AM-RL-XII_Lonapegsomatropin_D-972_TrG.pdf#page=6)

### Hyftor · Adults and children aged at least 6 with facial angiofibromas associated with tuberous sclerosis · L3 · warning · Study identification or design

**Study name or treatment assignment**

Reasons p. 4 identifies OSD-001-001 as a single-centre study in Japan. Reasons p. 9 calls both trials multicentre. Retained the detailed account for design interpretation.

Retain the study description and the cited variants. Do not join studies on an inconsistent identifier alone.

[JSON](../data/DE/assessments/DE-GBA-2023-10-01-D-973-hyftor.json) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-10322/2024-03-21_AM-RL-XII_Sirolimus_D-973_TrG.pdf#page=4) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-10322/2024-03-21_AM-RL-XII_Sirolimus_D-973_TrG.pdf#page=9)

### Elfabrio · Adults with confirmed Fabry disease due to alpha-galactosidase A deficiency · L3 · warning · Statistical uncertainty

**Check reported estimate against table**

Decision p. 5 explicitly distinguishes exact p-values from asymptotic confidence intervals for two specific harms. Retained both and the interpretation in Reasons p. 9.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2023-10-01-D-975-elfabrio.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6511/2024-03-21_AM-RL-XII_Pegunigalsidase-alfa_D-975_BAnz.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-10314/2024-03-21_AM-RL-XII_Pegunigalsidase-alfa_D-975_TrG.pdf#page=9)

### Tepkinly · Adults with relapsed or refractory diffuse large B-cell lymphoma after at least two systemic lines · L3 · warning · Agency interpretation and analysis choice

**Safety result or definition**

Decision p. 5 reports 35 severe infections or infestations (25.2%) in the study report and notes 42 (30.2%) in dossier Module 4. Retained 35 in line with Reasons p. 7.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2023-10-15-D-980-tepkinly.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6540/2024-04-04_AM-RL-XII_Epcoritamab_D-980_BAnz.pdf#page=5) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-10368/2024-04-04_AM-RL-XII_Epcoritamab_D-980_TrG.pdf#page=7)

### Sogroya · Children aged at least 3 and adolescents with growth failure due to growth hormone deficiency, and adults requiring growth hormone replacement · L3 · warning · Statistical uncertainty

**Safety result or definition**

Decision p. 7 gives a REAL 4 serious event interval of 1.32–7.45 with p = 0.62. Reasons p. 7 finds no significant difference. Used the separate pooled estimate and left this individual interval unrevised.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2023-11-01-D-983-sogroya.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6579/2024-05-02_AM-RL-XII_Somapacitan_D-983_BAnz.pdf#page=7) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-10452/2024-05-02_AM-RL-XII_Somapacitan_D-983_TrG.pdf#page=7)

### Sogroya · Children aged at least 3 and adolescents with growth failure due to growth hormone deficiency, and adults requiring growth hormone replacement · L3 · warning · Timing, eligibility or historical scope

**Clinical source discrepancy**

Decision p. 10 labels the adult analyses at 34, 26 and 52 weeks. Reasons p. 9 describes comparative phases of 35, 27 and 53 weeks. Kept the decision analysis times.

Use the decision or the analysis-specific description identified in the note. Do not impute unreported dates, earlier ratings or subgroup membership.

[JSON](../data/DE/assessments/DE-GBA-2023-11-01-D-983-sogroya.json) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-6579/2024-05-02_AM-RL-XII_Somapacitan_D-983_BAnz.pdf#page=10) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-10452/2024-05-02_AM-RL-XII_Somapacitan_D-983_TrG.pdf#page=9)

### Sogroya · Children aged at least 3 and adolescents with growth failure due to growth hormone deficiency, and adults requiring growth hormone replacement · L3 · warning · Statistical uncertainty

**Check reported estimate against table**

Decision p. 11 reports a REAL 1 withdrawal interval crossing one with p = 0.045. Reasons pp. 10–11 regard the finding as statistically significant but potentially affected by undertreatment. Retained both statistics.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2023-11-01-D-983-sogroya.json) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-6579/2024-05-02_AM-RL-XII_Somapacitan_D-983_BAnz.pdf#page=11) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-10452/2024-05-02_AM-RL-XII_Somapacitan_D-983_TrG.pdf#page=10) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-10452/2024-05-02_AM-RL-XII_Somapacitan_D-983_TrG.pdf#page=11)

### Beovu · Adults with neovascular (wet) age-related macular degeneration · L3 · warning · Statistical uncertainty

**Check reported estimate against table**

Decision p. 3 reports a mortality interval including one and p = 0.045. Decision p. 5 identifies the exact test. Reasons p. 10 treats the test as significant but excludes mortality from the overall judgment. Retained both values and the agency interpretation.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2023-11-01-D-984-beovu.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6578/2024-05-02_AM-RL-XII_Brolucizumab_D-984_BAnz.pdf#page=3) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6578/2024-05-02_AM-RL-XII_Brolucizumab_D-984_BAnz.pdf#page=5) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-10450/2024-05-02_AM-RL-XII_Brolucizumab_D-984_TrG.pdf#page=10)

### Beovu · Adults with neovascular (wet) age-related macular degeneration · L3 · warning · Agency interpretation and analysis choice

**Clinical source discrepancy**

Decision p. 5 notes different NEI VFQ-25 counts in the supplementary appendix and Module 5. Used the published Module 5 counts.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2023-11-01-D-984-beovu.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6578/2024-05-02_AM-RL-XII_Brolucizumab_D-984_BAnz.pdf#page=5)

### Mounjaro · Adults with inadequately controlled type 2 diabetes · L2 · applied amendment · Mounjaro group d1 intervention and comparator

**Study name or treatment assignment**

Decision p. 4 names lispro with tirzepatide for group d1. Decision pp. 8–11 and Reasons pp. 17–20 identify glargine as background in both arms and lispro as the control add-on. Used the trial table and retained the official rating.

The amendment effective 12 September 2024 replaces lispro with glargine in the intervention heading. Group d1 compares tirzepatide plus glargine against glargine plus lispro, both with or without metformin.

[JSON](../data/DE/assessments/DE-GBA-2023-11-15-D-987-mounjaro.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6581/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_BAnz.pdf#page=4) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6581/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_BAnz.pdf#page=8) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-6581/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_BAnz.pdf#page=9) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-6581/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_BAnz.pdf#page=10) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-6581/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_BAnz.pdf#page=11) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-10453/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_TrG.pdf#page=17) · [Reasons p. 18](https://www.g-ba.de/downloads/40-268-10453/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_TrG.pdf#page=18) · [Reasons p. 19](https://www.g-ba.de/downloads/40-268-10453/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_TrG.pdf#page=19) · [Reasons p. 20](https://www.g-ba.de/downloads/40-268-10453/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_TrG.pdf#page=20) · [Amendment 1 p. 5](https://www.g-ba.de/downloads/39-261-6794/2024-09-10_AM-RL-XII_Tirzepatid_D-987_BAnz.pdf#page=5) · [Amendment 1 reasons p. 3](https://www.g-ba.de/downloads/40-268-10780/2024-09-10_AM-RL-XII_Tirzepatid_D-987_TrG.pdf#page=3)

### Mounjaro · Adults with inadequately controlled type 2 diabetes · L3 · warning · Analysis population and denominators

**Check analysis population**

Reasons p. 17 reports 587 controls without established cardiovascular disease. Decision pp. 8–11 use 584 in each arm. Retained the published endpoint denominators.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2023-11-15-D-987-mounjaro.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6581/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_BAnz.pdf#page=8) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-6581/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_BAnz.pdf#page=9) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-6581/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_BAnz.pdf#page=10) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-6581/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_BAnz.pdf#page=11) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-10453/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_TrG.pdf#page=17)

### Mounjaro · Adults with inadequately controlled type 2 diabetes · L3 · warning · Agency interpretation and analysis choice

**Check reported estimate against table**

Decision p. 12 notes a discrepancy between the cerebrovascular results and methods in the dossier. Omitted the uncertain estimate.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2023-11-15-D-987-mounjaro.json) · [Decision p. 12](https://www.g-ba.de/downloads/39-261-6581/2024-05-02_AM-RL-XII-XIIa_Tirzepatid_D-987_BAnz.pdf#page=12)

### Rydapt · Adults with aggressive systemic mastocytosis, systemic mastocytosis with an associated haematological neoplasm or mast cell leukaemia · L3 · warning · Study identification or design

**Study name or treatment assignment**

Reasons p. 8 identifies CPKC412D2201 in the study heading and description but calls it CPKC412D2001 once in the exclusion paragraph. Reasons p. 9 again identifies CPKC412D2201. Use the study heading and do not count a separate trial.

Retain the study description and the cited variants. Do not join studies on an inconsistent identifier alone.

[JSON](../data/DE/assessments/DE-GBA-2023-11-15-D-992-rydapt.json) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-10459/2024-05-02_AM-RL-XII_Midostaurin_D-992_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-10459/2024-05-02_AM-RL-XII_Midostaurin_D-992_TrG.pdf#page=9)

### Akeega · Adults with metastatic castration-resistant prostate cancer (mCRPC), a germline or somatic BRCA1 or BRCA2 mutation or both, and no clinical indication for chemotherapy · L3 · warning · Agency interpretation and analysis choice

**Check reported estimate against table**

Decision p. 4 lists 27 controls with previous taxane therapy. Decision p. 8 note b reports that two of 29 classified in this stratum in module 4A had no prior chemotherapy. Retain 27 for the survival subgroup.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2023-11-15-D-998-akeega.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6588/2024-05-02_AM-RL-XII_Niraparib_Abirateronacetat_D-998_BAnz.pdf#page=4) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6588/2024-05-02_AM-RL-XII_Niraparib_Abirateronacetat_D-998_BAnz.pdf#page=8)

### Kaftrio · Children aged 2–5 years with cystic fibrosis and two copies of CFTR F508del · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 4 reports hospitalisation for pulmonary exacerbation in 1/23 children as 1.35%. Reasons p. 6 confirms one hospitalisation among 23 children. Preserve the printed percentage in the outcome and use the count in the rationale.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2023-12-01-D-1018-kaftrio.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6617/2024-05-16_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-1018_BAnz.pdf#page=4) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-10506/2024-05-16_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-1018_TrG.pdf#page=6)

### Keytruda · Adults receiving first-line treatment for locally advanced unresectable or metastatic biliary tract cancer · L3 · warning · Statistical uncertainty

**Check statistical interpretation of Appetitverlust**

/decision_results/outcomes/6 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2024-01-01-D-1025-keytruda.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6666/2024-06-20_AM-RL-XII_Pembrolizumab_D-1025_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6666/2024-06-20_AM-RL-XII_Pembrolizumab_D-1025_BAnz.pdf#page=5)

### Keytruda · Adults receiving first-line treatment for locally advanced unresectable or metastatic biliary tract cancer · L3 · warning · Statistical uncertainty

**Check statistical interpretation of Leberabszess (PT, schweres UE k)**

/decision_results/outcomes/27 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2024-01-01-D-1025-keytruda.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6666/2024-06-20_AM-RL-XII_Pembrolizumab_D-1025_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6666/2024-06-20_AM-RL-XII_Pembrolizumab_D-1025_BAnz.pdf#page=8)

### Keytruda · Adults receiving first-line treatment for locally advanced unresectable or metastatic biliary tract cancer · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 6 lists 469 controls for QLQ-C30 global health and physical functioning. The reported percentages for 310 and 325 events do not match this denominator. Only the qualitative conclusion in Reasons p. 8 is used for quality of life.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-01-01-D-1025-keytruda.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6666/2024-06-20_AM-RL-XII_Pembrolizumab_D-1025_BAnz.pdf#page=6) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-10575/2024-06-20_AM-RL-XII_Pembrolizumab_D-1025_TrG.pdf#page=8)

### Jemperli · Adult women eligible for systemic therapy for primary advanced stage III or IV or recurrent endometrial cancer with mismatch repair deficiency or high microsatellite instability, without prior postoperative or adjuvant systemic therapy for primary advanced disease or prior chemotherapy for recurrence, respectively · L3 · warning · Timing, eligibility or historical scope

**Clinical source discrepancy**

Decision p. 4 and Reasons p. 7 date the second RUBY cut to 22 September 2023. Reasons p. 8 gives 27 September 2023. The draft follows the decision.

Use the decision or the analysis-specific description identified in the note. Do not impute unreported dates, earlier ratings or subgroup membership.

[JSON](../data/DE/assessments/DE-GBA-2024-01-01-D-996-jemperli.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6664/2024-06-20-AM-RL-XII_Dostarlimab_D-996_BAnz.pdf#page=4) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-10573/2024-06-20-AM-RL-XII_Dostarlimab_D-996_TrG.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-10573/2024-06-20-AM-RL-XII_Dostarlimab_D-996_TrG.pdf#page=8)

### Agamree · Patients aged 4 years or older with Duchenne muscular dystrophy · L3 · warning · Analysis population and denominators

**Clinical source discrepancy**

Decision p. 5 footnote 5 identifies only modified intention-to-treat data for the 10 m test. Reasons p. 6 describes subsequent intention-to-treat analyses. The draft uses the published decision counts.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2024-01-15-D-1037-agamree.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6703/2024-07-04_AM-RL-XII_Vamorolon_D-1037_BAnz.pdf#page=5) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-10615/2024-07-04_AM-RL-XII_Vamorolon_D-1037_TrG.pdf#page=6)

### Agamree · Patients aged 4 years or older with Duchenne muscular dystrophy · L3 · warning · Reported counts, percentages or differences

**Clinical source discrepancy**

Decision p. 5 gives height changes of 0.51 and 0.40 but a modelled difference of 0.22. The published values are retained for review.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-01-15-D-1037-agamree.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6703/2024-07-04_AM-RL-XII_Vamorolon_D-1037_BAnz.pdf#page=5)

### Veoza · Menopausal women with moderate to severe vasomotor symptoms · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Decision p. 4 and Reasons p. 11 give 5.1 points for FSFI response. Decision p. 6 gives 5.01 points. Retain the qualitative finding of no significant difference without using a disputed threshold.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2024-02-01-D-1035-veoza.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6755/2024-08-01_AM-RL-XII_Fezolinetant_D-1035_BAnz.pdf#page=4) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6755/2024-08-01_AM-RL-XII_Fezolinetant_D-1035_BAnz.pdf#page=6) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-10704/2024-08-01_AM-RL-XII_Fezolinetant_D-1035_TrG.pdf#page=11)

### Briumvi · Adults with relapsing multiple sclerosis active by clinical or imaging criteria · L3 · warning · Analysis population and denominators

**Check analysis population**

Decision pp. 4–9 give endpoint-specific denominators, including 97 versus 90 and 75 versus 93 for relapse analyses. Reasons p. 8 reports inconsistent study totals and treatment counts. Use the decision denominators separately for each analysis.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2024-02-01-D-1036-briumvi.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6756/2024-08-01_AM-RL-XII_Ublituximab_D-1036_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6756/2024-08-01_AM-RL-XII_Ublituximab_D-1036_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6756/2024-08-01_AM-RL-XII_Ublituximab_D-1036_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6756/2024-08-01_AM-RL-XII_Ublituximab_D-1036_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6756/2024-08-01_AM-RL-XII_Ublituximab_D-1036_BAnz.pdf#page=8) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-6756/2024-08-01_AM-RL-XII_Ublituximab_D-1036_BAnz.pdf#page=9) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-10705/2024-08-01_AM-RL-XII_Ublituximab_D-1036_TrG.pdf#page=8)

### Briumvi · Adults with relapsing multiple sclerosis active by clinical or imaging criteria · L3 · warning · Statistical uncertainty

**Clinical source discrepancy**

Decision p. 4 prints a negative lower confidence limit for the ULTIMATE II relapse rate ratio. Use the reported meta-analysis for interpretation.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2024-02-01-D-1036-briumvi.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6756/2024-08-01_AM-RL-XII_Ublituximab_D-1036_BAnz.pdf#page=4)

### Briumvi · Adults with relapsing multiple sclerosis active by clinical or imaging criteria · L3 · warning · Statistical uncertainty

**Safety result or definition**

Decision pp. 7–10 show individual trial p-values below 0.05 with intervals including 1 for some results including treatment discontinuation in ULTIMATE I. Use the meta-analyses as interpreted in Reasons pp. 10–12.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2024-02-01-D-1036-briumvi.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6756/2024-08-01_AM-RL-XII_Ublituximab_D-1036_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6756/2024-08-01_AM-RL-XII_Ublituximab_D-1036_BAnz.pdf#page=8) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-6756/2024-08-01_AM-RL-XII_Ublituximab_D-1036_BAnz.pdf#page=9) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-6756/2024-08-01_AM-RL-XII_Ublituximab_D-1036_BAnz.pdf#page=10) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-10705/2024-08-01_AM-RL-XII_Ublituximab_D-1036_TrG.pdf#page=10) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-10705/2024-08-01_AM-RL-XII_Ublituximab_D-1036_TrG.pdf#page=11) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-10705/2024-08-01_AM-RL-XII_Ublituximab_D-1036_TrG.pdf#page=12)

### Rezzayo · Adults with invasive Candida infections · L3 · warning · Agency interpretation and analysis choice

**Check reported estimate against table**

Decision pp. 3–4 and 6 report 24 ReSTORE control deaths in the updated analysis versus 22 in the final report. Reasons p. 4 confirms the unresolved discrepancy. Mortality was supplementary and no comparative estimate was used.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2024-02-01-D-1046-rezzayo.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6753/2024-08-01_AM-RL-XII_Rezafungin_D-1046_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6753/2024-08-01_AM-RL-XII_Rezafungin_D-1046_BAnz.pdf#page=4) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6753/2024-08-01_AM-RL-XII_Rezafungin_D-1046_BAnz.pdf#page=6) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-10702/2024-08-01_AM-RL-XII_Rezafungin_D-1046_TrG.pdf#page=4)

### Rezzayo · Adults with invasive Candida infections · L3 · warning · STRIVE study segments

**Clinical source discrepancy**

Decision p. 3 describes two parts of STRIVE. Reasons p. 4 describes three phases. Retain the authorised-dose subset without inferring a common number of parts.

Use the assessed dose subset. Leave the overall number of segments unspecified.

[JSON](../data/DE/assessments/DE-GBA-2024-02-01-D-1046-rezzayo.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6753/2024-08-01_AM-RL-XII_Rezafungin_D-1046_BAnz.pdf#page=3) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-10702/2024-08-01_AM-RL-XII_Rezafungin_D-1046_TrG.pdf#page=4)

### Talzenna · Adults with metastatic castration-resistant prostate cancer (mCRPC) for whom chemotherapy is not clinically indicated · L3 · warning · Analysis population and denominators

**Check analysis population**

Decision p. 5 labels analysis cohort 1 as without HRR deficiency. Reasons p. 12 reports 426 negative and 210 unknown in the original cohort in addition to 169 with deficiency. Retain the agency label without inferring confirmed negative tests in all participants.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2024-02-15-D-1026-talzenna.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6768/2024-08-15_AM-RL-XII_Talazoparib_D-1026_BAnz.pdf#page=5) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-10736/2024-08-15_AM-RL-XII_Talazoparib_D-1026_TrG.pdf#page=12)

### Talzenna · Adults with metastatic castration-resistant prostate cancer (mCRPC) for whom chemotherapy is not clinically indicated · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 7 reports 122/314 (8.9%) for nausea and vomiting in the control group without HRR deficiency. Preserve the printed values and use the pooled hazard ratio for interpretation.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-02-15-D-1026-talzenna.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6768/2024-08-15_AM-RL-XII_Talazoparib_D-1026_BAnz.pdf#page=7)

### Talzenna · Adults with metastatic castration-resistant prostate cancer (mCRPC) for whom chemotherapy is not clinically indicated · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 12 labels severe adverse events grade 3 or 4. Reasons p. 16 uses grade ≥3. Retain the decision label.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2024-02-15-D-1026-talzenna.json) · [Decision p. 12](https://www.g-ba.de/downloads/39-261-6768/2024-08-15_AM-RL-XII_Talazoparib_D-1026_BAnz.pdf#page=12) · [Reasons p. 16](https://www.g-ba.de/downloads/40-268-10736/2024-08-15_AM-RL-XII_Talazoparib_D-1026_TrG.pdf#page=16)

### Talzenna · Adults with metastatic castration-resistant prostate cancer (mCRPC) for whom chemotherapy is not clinically indicated · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Decision pp. 8–9 assign urinary symptoms to QLQ-PR25. Reasons p. 13 groups this endpoint with QLQ-C30 but Reasons p. 15 names both instruments. Follow the decision table.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2024-02-15-D-1026-talzenna.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6768/2024-08-15_AM-RL-XII_Talazoparib_D-1026_BAnz.pdf#page=8) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-6768/2024-08-15_AM-RL-XII_Talazoparib_D-1026_BAnz.pdf#page=9) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-10736/2024-08-15_AM-RL-XII_Talazoparib_D-1026_TrG.pdf#page=13) · [Reasons p. 15](https://www.g-ba.de/downloads/40-268-10736/2024-08-15_AM-RL-XII_Talazoparib_D-1026_TrG.pdf#page=15)

### Rystiggo · Adults with anti-AChR-positive or anti-MuSK-positive generalised myasthenia gravis eligible for add-on treatment · L3 · warning · Reported counts, percentages or differences

**Safety result or definition**

Decision p. 5 reports 3/67 (4.7%) serious events and 2/67 (3.1%) discontinuations in the placebo arm. The percentages do not match the counts and denominator. Retain the table as printed.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-03-01-D-1042-rystiggo.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6774/2024-08-15_AM-RL-XII_Rozanolixizumab_D-1042_BAnz.pdf#page=5)

### Rystiggo · Adults with anti-AChR-positive or anti-MuSK-positive generalised myasthenia gravis eligible for add-on treatment · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 7 reports 5/6 (83.1%) for anti-MuSK MG-ADL response but 5/6 (83.3%) for MG-QoL15r. Retain the separate printed percentages.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-03-01-D-1042-rystiggo.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6774/2024-08-15_AM-RL-XII_Rozanolixizumab_D-1042_BAnz.pdf#page=7)

### Rystiggo · Adults with anti-AChR-positive or anti-MuSK-positive generalised myasthenia gravis eligible for add-on treatment · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Decision p. 7 specifies a 5-point MG-QoL15r improvement in the anti-MuSK subgroup. Reasons p. 10 gives 4 points. Use the decision threshold.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2024-03-01-D-1042-rystiggo.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6774/2024-08-15_AM-RL-XII_Rozanolixizumab_D-1042_BAnz.pdf#page=7) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-10742/2024-08-15_AM-RL-XII_Rozanolixizumab_D-1042_TrG.pdf#page=10)

### Beyfortus · Neonates, infants and young children requiring secondary prophylaxis against respiratory syncytial virus (RSV) lower respiratory tract infection in their first RSV season · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision pp. 4–5 list day 361 emergency visits as 6/616 (0.1%) and control outpatient clinic visits as 3/309 (0.1%). Counts and percentages disagree. Use the composite results without recalculating these components.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-03-01-D-1044-beyfortus.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6773/2024-08-15_AM-RL-XII_Nirsevimab_D-1044_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6773/2024-08-15_AM-RL-XII_Nirsevimab_D-1044_BAnz.pdf#page=5)

### Keytruda · Adults with non-small cell lung cancer at high risk of recurrence after complete resection and platinum-based chemotherapy · L3 · warning · Agency interpretation and analysis choice

**Clinical source discrepancy**

Decision pp. 5–7 and Reasons pp. 9–10 describe statistically significant differences in appetite loss and social function. Reasons p. 12 summarises the domains as showing no significant difference. Retain the individual differences and the lack of established clinical relevance.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2024-05-01-D-1058-keytruda.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6863/2024-10-17_AM-RL-XII_Pembrolizumab_D-1058_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6863/2024-10-17_AM-RL-XII_Pembrolizumab_D-1058_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6863/2024-10-17_AM-RL-XII_Pembrolizumab_D-1058_BAnz.pdf#page=7) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-10894/2024-10-17_AM-RL-XII_Pembrolizumab_D-1058_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-10894/2024-10-17_AM-RL-XII_Pembrolizumab_D-1058_TrG.pdf#page=10) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-10894/2024-10-17_AM-RL-XII_Pembrolizumab_D-1058_TrG.pdf#page=12)

### Keytruda · Adults with resectable non-small cell lung cancer at high risk of recurrence receiving perioperative treatment · L3 · warning · Assessed population and treatment roles

**Clinical source discrepancy**

Decision p. 3 specifies cisplatin or carboplatin. Reasons p. 12 discusses a desired choice of cisplatin or oxaliplatin. Use the decision for the designated platinum options.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2024-05-01-D-1059-keytruda.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6864/2024-10-17_AM-RL-XII_Pembrolizumab_D-1059_BAnz.pdf#page=3) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-10895/2024-10-17_AM-RL-XII_Pembrolizumab_D-1059_TrG.pdf#page=12)

### Keytruda · Adults with resectable non-small cell lung cancer at high risk of recurrence receiving perioperative treatment · L3 · warning · Agency interpretation and analysis choice

**Check reported estimate against table**

Decision p. 8 includes one death after consent withdrawal in each arm and notes that the reason is unclear. Preserve the published survival counts.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2024-05-01-D-1059-keytruda.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6864/2024-10-17_AM-RL-XII_Pembrolizumab_D-1059_BAnz.pdf#page=8)

### Reblozyl · Adults with transfusion-dependent anaemia due to very low-, low- or intermediate-risk myelodysplastic syndromes who are eligible for and naive to ESAs, or who lack ring sideroblasts and have responded inadequately to ESAs or cannot receive them · L3 · warning · Statistical uncertainty

**Check reported estimate against table**

Decision p. 7 prints a FACT-An emotional well-being difference of 0.52 with a 95% interval of 0.03 to 1.00. Reasons pp. 14–16 report no significant quality-of-life differences. Retain the total score and the G-BA interpretation without inferring a domain benefit.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2024-05-01-D-1065-reblozyl.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6859/2024-10-17_AM-RL-XII_Luspatercept_D-1065_BAnz.pdf#page=7) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-10889/2024-10-17_AM-RL-XII_Luspatercept_D-1065_TrG.pdf#page=14) · [Reasons p. 15](https://www.g-ba.de/downloads/40-268-10889/2024-10-17_AM-RL-XII_Luspatercept_D-1065_TrG.pdf#page=15) · [Reasons p. 16](https://www.g-ba.de/downloads/40-268-10889/2024-10-17_AM-RL-XII_Luspatercept_D-1065_TrG.pdf#page=16)

### Voydeya · Adults with paroxysmal nocturnal haemoglobinuria and residual haemolytic anaemia · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Reasons p. 4 reports 26 of 29 controls completing the period as 10.3%. Reasons p. 5 describes three early switches. Retain the switch count and omit the inconsistent completion percentage.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-06-01-D-1066-voydeya.json) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-10971/2024-11-22_AM-RL-XII-XIIa_Danicopan_D-1066_TrG.pdf#page=4) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-10971/2024-11-22_AM-RL-XII-XIIa_Danicopan_D-1066_TrG.pdf#page=5)

### Voydeya · Adults with paroxysmal nocturnal haemoglobinuria and residual haemolytic anaemia · L3 · warning · Timing, eligibility or historical scope

**Clinical source discrepancy**

Reasons pp. 4–5 identify 22 March 2024 as the fourth cut, but Reasons p. 5 also gives 24 March 2024. Retain 22 March for morbidity and quality of life as explicitly selected.

Use the decision or the analysis-specific description identified in the note. Do not impute unreported dates, earlier ratings or subgroup membership.

[JSON](../data/DE/assessments/DE-GBA-2024-06-01-D-1066-voydeya.json) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-10971/2024-11-22_AM-RL-XII-XIIa_Danicopan_D-1066_TrG.pdf#page=4) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-10971/2024-11-22_AM-RL-XII-XIIa_Danicopan_D-1066_TrG.pdf#page=5)

### Voydeya · Adults with paroxysmal nocturnal haemoglobinuria and residual haemolytic anaemia · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision pp. 4–6 show questionnaire percentages inconsistent with the displayed analysis counts, including 22 of 51 printed as 38.6%. Retain the qualitative interpretation in Reasons pp. 6–8 without reassigning denominators.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-06-01-D-1066-voydeya.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6911/2024-11-22_AM-RL-XII-XIIa_Danicopan_D-1066_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6911/2024-11-22_AM-RL-XII-XIIa_Danicopan_D-1066_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6911/2024-11-22_AM-RL-XII-XIIa_Danicopan_D-1066_BAnz.pdf#page=6) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-10971/2024-11-22_AM-RL-XII-XIIa_Danicopan_D-1066_TrG.pdf#page=6) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-10971/2024-11-22_AM-RL-XII-XIIa_Danicopan_D-1066_TrG.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-10971/2024-11-22_AM-RL-XII-XIIa_Danicopan_D-1066_TrG.pdf#page=8)

### Vafseo · Adults on chronic maintenance dialysis with symptomatic anaemia due to chronic kidney disease · L3 · warning · Outcome definition or method

**Study name or treatment assignment**

Reasons p. 7 describes the primary trial composite with all-cause death. Decision p. 8 and Reasons p. 9 specify cardiovascular death in the assessed composite. Use the latter for the agency result.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2024-06-01-D-1073-vafseo.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6906/2024-11-22_AM-RL-XII_Vadadustat_D-1073_BAnz.pdf#page=8) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-10966/2024-11-22_AM-RL-XII_Vadadustat_D-1073_TrG.pdf#page=7) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-10966/2024-11-22_AM-RL-XII_Vadadustat_D-1073_TrG.pdf#page=9)

### Tagrisso · Adults with completely resected stage IB–IIIA non-small cell lung cancer harbouring an EGFR exon 19 deletion or exon 21 L858R substitution · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 6 labels severe events grade 3 or 4. Decision pp. 4–7 and Reasons pp. 13–14 define them as grade 3 or higher. Retain the counts using the operational definition in footnote i.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2024-07-01-D-1077-tagrisso.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6962/2024-12-19_AM-RL-XII_Osimertinib_D-1077_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6962/2024-12-19_AM-RL-XII_Osimertinib_D-1077_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6962/2024-12-19_AM-RL-XII_Osimertinib_D-1077_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6962/2024-12-19_AM-RL-XII_Osimertinib_D-1077_BAnz.pdf#page=7) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-11057/2024-12-19_AM-RL-XII_Osimertinib_D-1077_TrG.pdf#page=13) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-11057/2024-12-19_AM-RL-XII_Osimertinib_D-1077_TrG.pdf#page=14)

### Imfinzi · Adult women with primary advanced or recurrent pMMR endometrial cancer eligible for systemic therapy · L3 · warning · Analysis population and denominators

**Check reported estimate against table**

Decision pp. 5–7 and footnote c on pp. 8–9 distinguish questionnaire contributors from the reported event percentages. The summary retains reported medians and contrasts without recalculating rates.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2024-09-01-D-1096-imfinzi.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7073/2025-02-20_AM-RL-XII-XIIa_Durvalumab_D-1096_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7073/2025-02-20_AM-RL-XII-XIIa_Durvalumab_D-1096_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7073/2025-02-20_AM-RL-XII-XIIa_Durvalumab_D-1096_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7073/2025-02-20_AM-RL-XII-XIIa_Durvalumab_D-1096_BAnz.pdf#page=8) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-7073/2025-02-20_AM-RL-XII-XIIa_Durvalumab_D-1096_BAnz.pdf#page=9)

### Adzynma · Adults and children with ADAMTS13 deficiency due to congenital thrombotic thrombocytopenic purpura · L3 · warning · Analysis population and denominators

**Safety result or definition**

Reasons p. 4 states that 48 participants were randomised in the overall prophylaxis cohort. Decision pp. 4–5 and 8 report 45 in the morbidity tables and 49 in the broader safety set. Counts retained in their respective contexts.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2024-09-01-D-1109-adzynma.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7077/2025-02-20_AM-RL-XII_rADAMTS13_D-1109_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7077/2025-02-20_AM-RL-XII_rADAMTS13_D-1109_BAnz.pdf#page=5) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7077/2025-02-20_AM-RL-XII_rADAMTS13_D-1109_BAnz.pdf#page=8) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-11221/2025-02-20_AM-RL-XII_rADAMTS13_D-1109_TrG.pdf#page=4)

### Winrevair · Adults with pulmonary arterial hypertension (PAH) in WHO functional class II or III · L3 · warning · Reported counts, percentages or differences

**Safety result or definition**

Decision p. 6 reports 11/160 (6.7%) control discontinuations. The printed percentage is retained despite the arithmetic discrepancy.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-09-15-D-1104-winrevair.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7102/2025-03-06_AM-RL-XII-XIIa_Sotatercept_D-1104_BAnz.pdf#page=6)

### Keytruda · Adults with unresectable or metastatic urothelial carcinoma receiving first-line treatment · L3 · warning · Analysis population and denominators

**Check analysis population**

Decision p. 3 reports 282 cisplatin-eligible patients. The denominators on decision p. 4 and reasons p. 9 support 482 (240 and 242), which are used here.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1103-keytruda.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-7147/2025-04-03_AM-RL-XII-XIIa_Pembrolizumab_D-1103_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7147/2025-04-03_AM-RL-XII-XIIa_Pembrolizumab_D-1103_BAnz.pdf#page=4) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-11378/2025-04-03_AM-RL-XII-XIIa_Pembrolizumab_D-1103_TrG.pdf#page=9)

### Keytruda · Adults with unresectable or metastatic urothelial carcinoma receiving first-line treatment · L3 · warning · Study identification or design

**Check reported estimate against table**

Reasons p. 12 calls the progression-free survival study EV-302 / KN-A38. Decision p. 3 and reasons p. 9 identify EV-302 / KN-A39.

Retain the study description and the cited variants. Do not join studies on an inconsistent identifier alone.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1103-keytruda.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-7147/2025-04-03_AM-RL-XII-XIIa_Pembrolizumab_D-1103_BAnz.pdf#page=3) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-11378/2025-04-03_AM-RL-XII-XIIa_Pembrolizumab_D-1103_TrG.pdf#page=9) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-11378/2025-04-03_AM-RL-XII-XIIa_Pembrolizumab_D-1103_TrG.pdf#page=12)

### Keytruda · Adults with unresectable or metastatic urothelial carcinoma receiving first-line treatment · L3 · warning · Agency interpretation and analysis choice

**Clinical source discrepancy**

Reasons pp. 14 and 19 mention peripheral neuropathy among disadvantages but then explicitly say there were no suitable data. Decision pp. 8 and 17 also report no suitable data. No neuropathy estimate was used.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1103-keytruda.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7147/2025-04-03_AM-RL-XII-XIIa_Pembrolizumab_D-1103_BAnz.pdf#page=8) · [Decision p. 17](https://www.g-ba.de/downloads/39-261-7147/2025-04-03_AM-RL-XII-XIIa_Pembrolizumab_D-1103_BAnz.pdf#page=17) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-11378/2025-04-03_AM-RL-XII-XIIa_Pembrolizumab_D-1103_TrG.pdf#page=14) · [Reasons p. 19](https://www.g-ba.de/downloads/40-268-11378/2025-04-03_AM-RL-XII-XIIa_Pembrolizumab_D-1103_TrG.pdf#page=19)

### Keytruda · Adults with unresectable or metastatic urothelial carcinoma receiving first-line treatment · L3 · warning · Analysis population and denominators

**Check reported estimate against table**

Decision p. 7 gives quality-of-life denominators of 240 and 242 but event percentages are inconsistent with those counts. No rates were inferred.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1103-keytruda.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7147/2025-04-03_AM-RL-XII-XIIa_Pembrolizumab_D-1103_BAnz.pdf#page=7)

### Padcev · Adults with unresectable or metastatic urothelial carcinoma receiving first-line treatment who are eligible for platinum chemotherapy · L3 · warning · Statistical uncertainty

**Check statistical interpretation of Diarrhö (PT, schwere UEs)**

/decision_results/outcomes/29 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1107-padcev.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-7148/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_BAnz.pdf#page=9)

### Padcev · Adults with unresectable or metastatic urothelial carcinoma receiving first-line treatment who are eligible for platinum chemotherapy · L3 · warning · Statistical uncertainty

**Check statistical interpretation of Leber- und Gallenerkrankun gen (SOC, schwere UEs)**

/decision_results/outcomes/30 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1107-padcev.json) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-7148/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_BAnz.pdf#page=10)

### Padcev · Adults with unresectable or metastatic urothelial carcinoma receiving first-line treatment who are eligible for platinum chemotherapy · L3 · warning · Statistical uncertainty

**Check statistical interpretation of akute Nierenschädi- gung (PT, schwere UEs)**

/decision_results/outcomes/61 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1107-padcev.json) · [Decision p. 17](https://www.g-ba.de/downloads/39-261-7148/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_BAnz.pdf#page=17)

### Padcev · Adults with unresectable or metastatic urothelial carcinoma receiving first-line treatment who are eligible for platinum chemotherapy · L3 · warning · Analysis population and denominators

**Check analysis population**

Decision p. 3 reports 282 cisplatin-eligible patients. The denominators on decision p. 4 and reasons p. 8 support 482 (240 and 242), which are used here.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1107-padcev.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-7148/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7148/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_BAnz.pdf#page=4) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-11379/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_TrG.pdf#page=8)

### Padcev · Adults with unresectable or metastatic urothelial carcinoma receiving first-line treatment who are eligible for platinum chemotherapy · L3 · warning · Study identification or design

**Check reported estimate against table**

Reasons p. 12 calls the progression-free survival study EV-302 / KN-A38. Decision p. 3 and reasons p. 8 identify EV-302 / KN-A39.

Retain the study description and the cited variants. Do not join studies on an inconsistent identifier alone.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1107-padcev.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-7148/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_BAnz.pdf#page=3) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-11379/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_TrG.pdf#page=8) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-11379/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_TrG.pdf#page=12)

### Padcev · Adults with unresectable or metastatic urothelial carcinoma receiving first-line treatment who are eligible for platinum chemotherapy · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 4 prints a median survival difference of 18.1 months alongside medians of 36.7 and 18.4. The medians are retained without recomputing the difference.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1107-padcev.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7148/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_BAnz.pdf#page=4)

### Padcev · Adults with unresectable or metastatic urothelial carcinoma receiving first-line treatment who are eligible for platinum chemotherapy · L3 · warning · Reported counts, percentages or differences

**Safety result or definition**

Decision p. 8 prints 110/239 (38.5%) for discontinuation and p. 16 prints 122/201 (56.2%) for serious events. Both percentages conflict with the reported fractions. Values are retained as printed.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1107-padcev.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7148/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_BAnz.pdf#page=8) · [Decision p. 16](https://www.g-ba.de/downloads/39-261-7148/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_BAnz.pdf#page=16)

### Padcev · Adults with unresectable or metastatic urothelial carcinoma receiving first-line treatment who are eligible for platinum chemotherapy · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 13 reports 105/202 (50.5%) for nausea and vomiting, inconsistent with the percentage. Retained medians and effect estimate.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1107-padcev.json) · [Decision p. 13](https://www.g-ba.de/downloads/39-261-7148/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_BAnz.pdf#page=13)

### Padcev · Adults with unresectable or metastatic urothelial carcinoma receiving first-line treatment who are eligible for platinum chemotherapy · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

The pain interference analysis in reasons pp. 12 and 18 uses a revised 1.5-point threshold. The generic BPI footnotes in decision pp. 10 and 18 give 2 points. Only worst pain is quantified here.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1107-padcev.json) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-7148/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_BAnz.pdf#page=10) · [Decision p. 18](https://www.g-ba.de/downloads/39-261-7148/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_BAnz.pdf#page=18) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-11379/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_TrG.pdf#page=12) · [Reasons p. 18](https://www.g-ba.de/downloads/40-268-11379/2025-04-03_AM-RL-XII-XIIa_Enfortumab-Vedotin_D-1107_TrG.pdf#page=18)

### Truqap · Adults with oestrogen receptor-positive, HER2-negative, locally advanced or metastatic breast cancer and at least one PIK3CA, AKT1 or PTEN alteration after recurrence or progression during or after endocrine therapy · L3 · warning · Assessed population and treatment roles

**Clinical source discrepancy**

For group a1, reasons p. 16 reverses the arms relative to decision pp. 5–8. The tables assign 16 to capivasertib and 28 to control and are used here.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1110-truqap.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7143/2025-04-03_AM-RL-XII_Capivasertib_D-1110_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7143/2025-04-03_AM-RL-XII_Capivasertib_D-1110_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7143/2025-04-03_AM-RL-XII_Capivasertib_D-1110_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7143/2025-04-03_AM-RL-XII_Capivasertib_D-1110_BAnz.pdf#page=8) · [Reasons p. 16](https://www.g-ba.de/downloads/40-268-11374/2025-04-03_AM-RL-XII_Capivasertib_D-1110_TrG.pdf#page=16)

### Truqap · Adults with oestrogen receptor-positive, HER2-negative, locally advanced or metastatic breast cancer and at least one PIK3CA, AKT1 or PTEN alteration after recurrence or progression during or after endocrine therapy · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 10 prints the FAKTION capivasertib median survival interval as 23.3 to 0.7 months for a 38.9-month median. The bounds are retained as a source note only.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1110-truqap.json) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-7143/2025-04-03_AM-RL-XII_Capivasertib_D-1110_BAnz.pdf#page=10)

### Truqap · Adults with oestrogen receptor-positive, HER2-negative, locally advanced or metastatic breast cancer and at least one PIK3CA, AKT1 or PTEN alteration after recurrence or progression during or after endocrine therapy · L3 · warning · FAKTION contribution to pooled progression-free survival

**Check reported estimate against table**

Decision p. 13 footnote c restricts FAKTION to overall survival although decision p. 10 and reasons pp. 20–21 also include progression-free survival in the meta-analysis.

Preserve the meta-analysis cited in the decision and reasons, with the conflicting footnote. Do not extend the trial contribution to other outcomes.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1110-truqap.json) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-7143/2025-04-03_AM-RL-XII_Capivasertib_D-1110_BAnz.pdf#page=10) · [Decision p. 13](https://www.g-ba.de/downloads/39-261-7143/2025-04-03_AM-RL-XII_Capivasertib_D-1110_BAnz.pdf#page=13) · [Reasons p. 20](https://www.g-ba.de/downloads/40-268-11374/2025-04-03_AM-RL-XII_Capivasertib_D-1110_TrG.pdf#page=20) · [Reasons p. 21](https://www.g-ba.de/downloads/40-268-11374/2025-04-03_AM-RL-XII_Capivasertib_D-1110_TrG.pdf#page=21)

### Truqap · Adults with oestrogen receptor-positive, HER2-negative, locally advanced or metastatic breast cancer and at least one PIK3CA, AKT1 or PTEN alteration after recurrence or progression during or after endocrine therapy · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 12 labels severe events CTCAE grade 3 or 4 while footnote h on p. 13 defines grade ≥3. Both descriptions are recorded.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1110-truqap.json) · [Decision p. 12](https://www.g-ba.de/downloads/39-261-7143/2025-04-03_AM-RL-XII_Capivasertib_D-1110_BAnz.pdf#page=12) · [Decision p. 13](https://www.g-ba.de/downloads/39-261-7143/2025-04-03_AM-RL-XII_Capivasertib_D-1110_BAnz.pdf#page=13)

### Anzupgo · Adults with moderate to severe chronic hand eczema for whom topical corticosteroids are insufficient or unsuitable · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision pp. 4–5 reports 115/250 as 46.2%. The percentage differs from direct division. The reported analysis used multiple imputation. No percentage was recalculated.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-10-15-D-1121-anzupgo.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7145/2025-04-03_AM-RL-XII_Delgocitinib_D-1121_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7145/2025-04-03_AM-RL-XII_Delgocitinib_D-1121_BAnz.pdf#page=5)

### Vyloy · Adults receiving first-line treatment for locally advanced inoperable or metastatic HER2-negative, CLDN18.2-positive gastric or gastro-oesophageal junction adenocarcinoma · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 4 prints a GLOW median survival difference of 1.9 months alongside 14.3 and 12.2 months. Both published values and the stated difference have been retained.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-11-01-D-1111-vyloy.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7163/2025-04-17_AM-RL-XII_Zolbetuximab_D-1111_BAnz.pdf#page=4)

### Vyloy · Adults receiving first-line treatment for locally advanced inoperable or metastatic HER2-negative, CLDN18.2-positive gastric or gastro-oesophageal junction adenocarcinoma · L3 · warning · Reported counts, percentages or differences

**Safety result or definition**

Decision p. 6 prints 206/533 discontinuations as 39.0%. The published percentage has been retained.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2024-11-01-D-1111-vyloy.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7163/2025-04-17_AM-RL-XII_Zolbetuximab_D-1111_BAnz.pdf#page=6)

### Keytruda · Adult women with locally advanced cervical cancer, FIGO 2014 stages III–IVA, without previous definitive treatment · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 6 labels the aggregate severe adverse event row CTCAE grade 3 or 4. Reasons p. 9 refers to grade ≥3. The result uses the table definition.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2024-11-15-D-1123-keytruda.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7205/2025-05-15_AM-RL-XII_Pembrolizumab_D-1123_BAnz.pdf#page=6) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-11484/2025-05-15_AM-RL-XII_Pembrolizumab_D-1123_TrG.pdf#page=9)

### Keytruda · Adult women with locally advanced cervical cancer, FIGO 2014 stages III–IVA, without previous definitive treatment · L3 · warning · Agency interpretation and analysis choice

**Clinical source discrepancy**

The QLQ-CX24 sexual health and body image scales are marked unusable on decision pp. 6–7. Reasons p. 8 describes non-significant differences. The summary follows the decision.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2024-11-15-D-1123-keytruda.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7205/2025-05-15_AM-RL-XII_Pembrolizumab_D-1123_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7205/2025-05-15_AM-RL-XII_Pembrolizumab_D-1123_BAnz.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-11484/2025-05-15_AM-RL-XII_Pembrolizumab_D-1123_TrG.pdf#page=8)

### Carvykti · Adults with relapsed and refractory multiple myeloma, refractory to lenalidomide, with progression during their last treatment and prior exposure to an immunomodulator and a proteasome inhibitor after at least one previous therapy · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 7 labels aggregate severe adverse events grade 3 or 4, whereas reasons p. 20 describes grade ≥3. The numerical summary retains the table label.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2024-12-01-D-1074-carvykti.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7209/2025-05-15_AM-RL-XII_Ciltacabtagen-autoleucel_D-1074_BAnz.pdf#page=7) · [Reasons p. 20](https://www.g-ba.de/downloads/40-268-11488/2025-05-15_AM-RL-XII_Ciltacabtagen-autoleucel_D-1074_TrG.pdf#page=20)

### Kisqali · Patients receiving adjuvant therapy for hormone receptor-positive, HER2-negative early breast cancer at high risk of recurrence · L3 · warning · Statistical uncertainty

**Check statistical interpretation of Gesamtüberleben**

/decision_results/outcomes/0 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2024-12-15-D-1137-kisqali.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7240/2025-06-05_AM-RL-XII_Ribociclib_D-1137_BAnz.pdf#page=4)

### Kisqali · Patients receiving adjuvant therapy for hormone receptor-positive, HER2-negative early breast cancer at high risk of recurrence · L3 · warning · Statistical uncertainty

**Check statistical interpretation of Nierentoxizität (SMQ, schwere UE)**

/decision_results/outcomes/17 has a discordant confidence interval and p-value. Retain both printed values and check the tests.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2024-12-15-D-1137-kisqali.json) · [Decision p. 17](https://www.g-ba.de/downloads/39-261-7240/2025-06-05_AM-RL-XII_Ribociclib_D-1137_BAnz.pdf#page=17)

### Tevimbra · Adults with locally advanced or metastatic non-small cell lung cancer after platinum-based chemotherapy, with prior targeted therapy also indicated for EGFR-mutated or ALK-positive disease · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 5 labels the overall severe event row grade 3 or 4. Reasons pp. 11–12 use grade ≥ 3. The estimate follows the table.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2025-01-01-D-1128-tevimbra.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7262/2025-06-18_AM-RL-XII_Tislelizumab_D-1128_BAnz.pdf#page=5) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-11575/2025-06-18_AM-RL-XII_Tislelizumab_D-1128_TrG.pdf#page=11) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-11575/2025-06-18_AM-RL-XII_Tislelizumab_D-1128_TrG.pdf#page=12)

### Cerdelga · Children and adolescents aged 6 years or older weighing at least 15 kg with type 1 Gaucher disease stabilised on enzyme replacement therapy who are CYP2D6 poor, intermediate or extensive metabolisers · L3 · warning · Reported counts, percentages or differences

**Check analysis population**

Decision p. 4, supplementary week 104 bone pain results. The table shows 36 assessed and 33 pain-free but reports 64.7%, consistent with the full cohort denominator of 51. Only week 52 results were used.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2025-01-01-D-1136-cerdelga.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7266/2025-06-18_AM-RL-XII_Eliglustat_D-1136_BAnz.pdf#page=4)

### Palforzia · Children aged 1–3 years with confirmed peanut allergy · L3 · warning · Statistical uncertainty

**Estimate outside the printed confidence interval**

Decision p. 4, /trials/0/results/0/contrast. The printed risk ratio 12.32 falls outside the printed 95% CI 3.13–8.45. The PDF cell was visually confirmed. Retain both as printed pending source review.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2025-01-15-D-1132-palforzia.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7304/2025-07-03_AM-RL-XII_AR101_D-1132_BAnz.pdf#page=4)

### Casgevy · Patients aged 12 years or older with transfusion-dependent beta-thalassaemia who are eligible for haematopoietic stem cell transplantation and lack an HLA-compatible related donor · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 5 labels the safety row grade 3 or 4. Reasons p. 8 uses grade 3 or higher. The decision row and its counts are retained.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2025-01-15-D-1145-casgevy.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7305/2025-07-03_AM-RL-XII_Exagamglogen-autotemcel_D-1145_BAnz.pdf#page=5) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-11642/2025-07-03_AM-RL-XII_Exagamglogen-autotemcel_D-1145_TrG.pdf#page=8)

### Casgevy · Patients aged 12 years or older with severe sickle cell disease and recurrent vaso-occlusive crises who are eligible for haematopoietic stem cell transplantation and lack an HLA-compatible related donor · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 5 labels the safety row grade 3 or 4. Reasons p. 11 uses grade 3 or higher. The decision row and its counts are retained.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2025-01-15-D-1146-casgevy.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7306/2025-07-03_AM-RL-XII_Exagamglogen-autotemcel_D-1146_BAnz.pdf#page=5) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-11643/2025-07-03_AM-RL-XII_Exagamglogen-autotemcel_D-1146_TrG.pdf#page=11)

### Pedmarqsi · Patients aged 1 month to under 18 years requiring prevention of cisplatin-induced ototoxicity during treatment for a localised, non-metastatic solid tumour · L3 · warning · Agency interpretation and analysis choice

**Check reported estimate against table**

Decision pp. 4–5 notes discrepancies between dossier module 4A and the study report for survival and the missing-as-loss analysis. The study report figures selected by the G-BA are retained.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2025-02-01-D-1154-pedmarqsi.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7326/2025-07-17_AM-RL-XII_Natriumthiosulfat_D-1154_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7326/2025-07-17_AM-RL-XII_Natriumthiosulfat_D-1154_BAnz.pdf#page=5)

### Kevzara · Adults with polymyalgia rheumatica and inadequate response to glucocorticoids or relapse during glucocorticoid tapering · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Decision p. 6 gives the pain visual analogue scale range as 0–10, whereas reasons p. 13 gives 1–10. No range was inferred.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2025-02-15-D-1141-kevzara.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7386/2025-08-07_AM-RL-XII_Sarilumab_D-1141_BAnz.pdf#page=6) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-11804/2025-08-07_AM-RL-XII_Sarilumab_D-1141_TrG.pdf#page=13)

### Ofev · Children and adolescents aged 6–17 years with clinically significant progressive fibrosing interstitial lung disease, excluding systemic sclerosis-associated disease · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 4 reports one PedsQL deterioration (9.1%) with placebo N = 13. The percentage does not match the printed denominator. Both are retained.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2025-02-15-D-1156-ofev.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7378/2025-08-07_AM-RL-XII_Nintedanib_D-1156_BAnz.pdf#page=4)

### Obgemsa · Adults with overactive bladder · L3 · warning · Statistical uncertainty

**Clinical source discrepancy**

Decision p. 5 reports an OAB-q LF total score response risk ratio of 1.38 in people aged at least 65 years with a 95% interval of 0.99 to 1.92 and p = 0.049. Check the statistical methods before interpreting this subgroup.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2025-03-01-D-1116-obgemsa.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7397/2025-08-21_AM-RL-XII_Vibegron_D-1116_BAnz.pdf#page=5)

### Aquipta · Adults with at least four migraine days per month and an indication for prophylaxis · L3 · warning · Statistical uncertainty

**Clinical source discrepancy**

Decision p. 6 reports a supplementary ELEVATE estimate of −1.80 with a 95% interval from −2.91 to 0.69 and p = 0.002. The interval crosses zero. No alternative bound was inferred.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2025-03-01-D-1158-aquipta.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7396/2025-08-21_AM-RL-XII_Atogepant_D-1158_BAnz.pdf#page=6)

### Andembry · Adolescents aged 12 years or older and adults with recurrent hereditary angioedema attacks · L3 · warning · Analysis population and denominators

**Check analysis population**

Reasons p. 7 reports 64 randomised in VANGUARD but lists 39 and 26. Decision pp. 3–4 analyse 39 and 25.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2025-03-01-D-1169-andembry.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-7399/2025-08-21_AM-RL-XII_Garadacimab_D-1169_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7399/2025-08-21_AM-RL-XII_Garadacimab_D-1169_BAnz.pdf#page=4) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-11835/2025-08-21_AM-RL-XII_Garadacimab_D-1169_TrG.pdf#page=7)

### Andembry · Adolescents aged 12 years or older and adults with recurrent hereditary angioedema attacks · L3 · warning · Agency interpretation and analysis choice

**Safety result or definition**

Decision p. 8 reports no indirect discontinuation result, whereas reasons p. 10 describes no significant difference.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2025-03-01-D-1169-andembry.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7399/2025-08-21_AM-RL-XII_Garadacimab_D-1169_BAnz.pdf#page=8) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-11835/2025-08-21_AM-RL-XII_Garadacimab_D-1169_TrG.pdf#page=10)

### Blincyto · Infants aged at least one month and under one year with Philadelphia chromosome-negative, CD19-positive B-cell precursor acute lymphoblastic leukaemia refractory to treatment or relapsed after at least two prior therapies or after prior allogeneic haematopoietic stem cell transplantation · L3 · warning · Study identification or design

**Study name or treatment assignment**

The reasons identify the first-relapse study as 202120215 on p. 5 and 20120215 on p. 6. The latter matches the conclusion and is retained.

Retain the study description and the cited variants. Do not join studies on an inconsistent identifier alone.

[JSON](../data/DE/assessments/DE-GBA-2025-03-01-D-1177-blincyto.json) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-11837/2025-08-21_AM-RL-XII_Blinatumomab_D-1177_TrG.pdf#page=5) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-11837/2025-08-21_AM-RL-XII_Blinatumomab_D-1177_TrG.pdf#page=6)

### Lyvdelzi · Adults with primary biliary cholangitis and inadequate response or intolerance to ursodeoxycholic acid · L3 · warning · Agency interpretation and analysis choice

**Clinical source discrepancy**

Decision p. 4 counts one adjudicated hospitalisation with seladelpar and none with placebo. Reasons p. 5 describe admissions in both arms without separating adjudicated events.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2025-03-15-D-1170-lyvdelzi.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7422/2025-09-04_AM-RL-XII_Seladelpar_D-1170_BAnz.pdf#page=4) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-11861/2025-09-04_AM-RL-XII_Seladelpar_D-1170_TrG.pdf#page=5)

### Jaypirca · Adults with relapsed or refractory chronic lymphocytic leukaemia previously treated with a Bruton tyrosine kinase (BTK) inhibitor · L3 · warning · Statistical uncertainty

**Check statistical interpretation of Stoffwechsel- und Ernährungs- störungen (SOC, schwere UE)**

Decision p. 7 lists 5/56 (8.6%) for severe investigation findings on control, a count and percentage mismatch, and a hazard ratio of 0.09 (95% CI 0.01–1.12), p = 0.035 for severe metabolic and nutritional disorders on p. 8. Reasons p. 11 describes advantages. Neither specific estimate is used as a driver.

Retain the reported estimates, uncertainty and G-BA interpretation. Do not repair intervals or classify significance from a single statistic.

[JSON](../data/DE/assessments/DE-GBA-2025-04-15-D-1181-jaypirca.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7458/2025-10-02_AM-RL-XII_Pirtobrutinib_D-1181_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7458/2025-10-02_AM-RL-XII_Pirtobrutinib_D-1181_BAnz.pdf#page=8) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-11936/2025-10-02_AM-RL-XII_Pirtobrutinib_D-1181_TrG.pdf#page=11)

### Hetronifly · Adults with previously untreated extensive-stage small cell lung cancer · L3 · warning · Study identification or design

**IMpower133 trial arm labels differ between source passages**

Decision p. 3 labels IMpower133 as serplulimab in the heading. The table rows and reasons pp. 4–5 identify atezolizumab. Decision p. 7 footnote r also says IMpower244 before identifying the global IMpower133 cohort. The summary follows the trial descriptions and endpoint rows.

Retain the study description and the cited variants. Do not join studies on an inconsistent identifier alone.

[JSON](../data/DE/assessments/DE-GBA-2025-05-01-D-1193-hetronifly.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-7474/2025-10-16_AM-RL-XII_Serplulimab_D-1193_BAnz.pdf#page=3) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7474/2025-10-16_AM-RL-XII_Serplulimab_D-1193_BAnz.pdf#page=7) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-11976/2025-10-16_AM-RL-XII_Serplulimab_D-1193_TrG.pdf#page=4) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-11976/2025-10-16_AM-RL-XII_Serplulimab_D-1193_TrG.pdf#page=5)

### Rinvoq · Adults with giant cell arteritis · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

For SF-36, decision p. 6 footnote h gives response thresholds of 9.4 physical and 9.6 mental points. Reasons p. 10 gives 10 points for both. Both report no significant difference.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2025-05-15-D-1182-rinvoq.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7514/2025-11-06_AM-RL-XII_Upadacitinib_D-1182_BAnz.pdf#page=6) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-12042/2025-11-06_AM-RL-XII_Upadacitinib_D-1182_TrG.pdf#page=10)

### Datroway · Adults with inoperable or metastatic hormone receptor-positive breast cancer with HER2-negative disease including HER2-low after endocrine therapy and at least one chemotherapy line for advanced disease · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Decision pp. 6–7 appear to transpose footnotes f and h for PRO-CTCAE and keratitis. Reasons p. 14 separately explains missing questionnaires and incomplete keratitis reporting.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2025-06-01-D-1203-datroway.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7538/2025-11-20_AM-RL-XII_Datopotamab-deruxtecan_D-1203_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7538/2025-11-20_AM-RL-XII_Datopotamab-deruxtecan_D-1203_BAnz.pdf#page=7) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-12077/2025-11-20_AM-RL-XII_Datopotamab-deruxtecan_D-1203_TrG.pdf#page=14)

### Datroway · Adults with inoperable or metastatic hormone receptor-positive breast cancer with HER2-negative disease including HER2-low after endocrine therapy and at least one chemotherapy line for advanced disease · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 6 labels severe adverse events grade 3 or 4 while reasons p. 15 uses grade ≥3. The table definition is retained.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2025-06-01-D-1203-datroway.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7538/2025-11-20_AM-RL-XII_Datopotamab-deruxtecan_D-1203_BAnz.pdf#page=6) · [Reasons p. 15](https://www.g-ba.de/downloads/40-268-12077/2025-11-20_AM-RL-XII_Datopotamab-deruxtecan_D-1203_TrG.pdf#page=15)

### Datroway · Adults with inoperable or metastatic hormone receptor-positive breast cancer with HER2-negative disease including HER2-low after endocrine therapy and at least one chemotherapy line for advanced disease · L3 · warning · Outcome definition or method

**Clinical source discrepancy**

Reasons p. 12 identifies PGI-S while the summary on p. 15 names PGI-C. The detailed methods were used and no estimates were retained.

Use the supported endpoint-specific definition and preserve its qualification. Avoid extending it to a different scale, time point or severity category.

[JSON](../data/DE/assessments/DE-GBA-2025-06-01-D-1203-datroway.json) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-12077/2025-11-20_AM-RL-XII_Datopotamab-deruxtecan_D-1203_TrG.pdf#page=12) · [Reasons p. 15](https://www.g-ba.de/downloads/40-268-12077/2025-11-20_AM-RL-XII_Datopotamab-deruxtecan_D-1203_TrG.pdf#page=15)

### Retsevmo · Adults and adolescents aged 12 or older starting first-line treatment for advanced RET-mutant medullary thyroid carcinoma · L3 · warning · Reported counts, percentages or differences

**Check reported estimate against table**

Decision p. 5 prints a 4-month difference for global health with medians of 5.4 and 1.8 months. Retained the published medians and hazard ratio without recalculating the difference.

Keep the published figures in context and retain the stated omissions. Do not reconstruct a missing estimate or replace an agency value with arithmetic.

[JSON](../data/DE/assessments/DE-GBA-2025-06-01-D-1204-retsevmo.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7539/2025-11-20_AM-RL-XII_Selpercatinib_D-1204_BAnz.pdf#page=5)

### Opdivo · Adults starting first-line treatment for unresectable or metastatic colorectal cancer with mismatch repair deficiency (dMMR) or high microsatellite instability (MSI-H) · L1 · audit · Treatment name in the introductory sentence

**Study name or treatment assignment**

The opening study description on reasons p. 7 repeats nivolumab as its own partner. The explicit allocation on the same page and decision p. 2 identify ipilimumab.

Use the explicit allocation and decision naming ipilimumab. Preserve the repeated name in the audit note.

[JSON](../data/DE/assessments/DE-GBA-2025-06-15-D-1189-opdivo.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-7596/2025-12-18_AM-RL-XII_Nivolumab_D-1189_BAnz.pdf#page=2) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-12195/2025-12-18_AM-RL-XII_Nivolumab_D-1189_TrG.pdf#page=7)

### Opdivo · Adults with oesophageal or gastro-oesophageal junction cancer with pathological residual disease after neoadjuvant chemoradiotherapy receiving adjuvant treatment · L3 · warning · Agency interpretation and analysis choice

**Check reported estimate against table**

Decision p. 4 gives 334 versus 185 recurrence endpoint events. Footnote d on p. 6 reports 329 versus 183 in the trial report and different component counts, with no impact on the disease-free survival effect. Main table values retained.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2025-07-01-D-1212-opdivo.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7592/2025-12-18_AM-RL-XII_Nivolumab_D-1212_BAnz.pdf#page=4) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7592/2025-12-18_AM-RL-XII_Nivolumab_D-1212_BAnz.pdf#page=6)

### Opdivo · Adults with oesophageal or gastro-oesophageal junction cancer with pathological residual disease after neoadjuvant chemoradiotherapy receiving adjuvant treatment · L3 · warning · Severity threshold

**Safety result or definition**

Decision p. 5 and the heading on reasons p. 8 specify grade 3 or 4, while the following sentence says grade ≥3. Main table definition retained.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2025-07-01-D-1212-opdivo.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7592/2025-12-18_AM-RL-XII_Nivolumab_D-1212_BAnz.pdf#page=5) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-12191/2025-12-18_AM-RL-XII_Nivolumab_D-1212_TrG.pdf#page=8)

### Ondexxya · Adults taking apixaban or rivaroxaban who need reversal of anticoagulation for life-threatening or uncontrolled bleeding · L3 · warning · Serious thrombotic events

**Check statistical interpretation of Thrombotische Ereignisse (SUEs)**

Decision p. 5 reports a serious thrombotic event risk ratio of 1.94 (95% CI 0.99–3.79), p = 0.047. Retain both despite the interval including one and preserve the significant disadvantage in Reasons p. 12.

Keep the reported interval and p-value together and follow the G-BA interpretation. The interval includes one and the nominal p-value is below 0.05.

[JSON](../data/DE/assessments/DE-GBA-2025-07-01-D-1217-ondexxya.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7646/2026-01-22_AM-RL-XII_Andexanet-alfa_D-1217_BAnz.pdf#page=5) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-12270/2026-01-22_AM-RL-XII_Andexanet-alfa_D-1217_TrG.pdf#page=12)

### Ondexxya · Adults taking apixaban or rivaroxaban who need reversal of anticoagulation for life-threatening or uncontrolled bleeding · L1 · audit · Subgroup and outcome denominators

**Subgroup and outcome denominators**

Reasons p. 8 reports 241 versus 233 people in the apixaban or rivaroxaban subgroup. Decision pp. 4–6 use 239 versus 232 for mortality, procedures and safety, and 218 versus 216 for functional impairment. Retain the respective subgroup and analysis counts.

Preserve the subgroup size and the distinct analysis populations with their endpoints.

[JSON](../data/DE/assessments/DE-GBA-2025-07-01-D-1217-ondexxya.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7646/2026-01-22_AM-RL-XII_Andexanet-alfa_D-1217_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7646/2026-01-22_AM-RL-XII_Andexanet-alfa_D-1217_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7646/2026-01-22_AM-RL-XII_Andexanet-alfa_D-1217_BAnz.pdf#page=6) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-12270/2026-01-22_AM-RL-XII_Andexanet-alfa_D-1217_TrG.pdf#page=8)

### Skyclarys · Adults and adolescents aged 16 years or older with Friedreich ataxia · L3 · warning · MOXIe total mFARS change columns

**Clinical source discrepancy**

In the mFARS total row on decision p. 4 the change columns repeat 50 and 52, the sample sizes. Retained baseline values and the published contrast without inferring arm-specific changes.

Use the published contrast and baseline values. Do not read the repeated sample sizes as arm-specific changes.

[JSON](../data/DE/assessments/DE-GBA-2025-07-01-D-1218-skyclarys.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7594/2025-12-18_AM-RL-XII_Omaveloxolon_D-1218_BAnz.pdf#page=4)

### Imfinzi · Adults with limited-stage small cell lung cancer without progression after platinum-based chemoradiotherapy · L3 · warning · Pneumonitis significance

**Pneumonitis significance**

Decision p. 7 reports pneumonitis risk ratio 1.26 (95% CI 1.00–1.61), p = 0.055. Reasons p. 8 calls this a statistically significant disadvantage. Retain both and the overall neutral safety assessment on Reasons p. 9.

Preserve the nominal p-value and the committee’s assessment of overall safety. Do not infer significance from the narrative alone.

[JSON](../data/DE/assessments/DE-GBA-2025-08-01-D-1226-imfinzi.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7653/2026-01-22_AM-RL-XII_Durvalumab_D-1226_BAnz.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-12277/2026-01-22_AM-RL-XII_Durvalumab_D-1226_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-12277/2026-01-22_AM-RL-XII_Durvalumab_D-1226_TrG.pdf#page=9)

### Imfinzi · Adults with limited-stage small cell lung cancer without progression after platinum-based chemoradiotherapy · L3 · warning · Severity grading

**Severity grading**

Decision pp. 6–7 specify CTCAE grades 3 and 4 and report grade 5 separately in the footnotes. Reasons p. 8 refers to grade ≥3. Use grades 3 and 4 for the displayed severe event estimates.

Keep grade 5 events separate where presented in the decision.

[JSON](../data/DE/assessments/DE-GBA-2025-08-01-D-1226-imfinzi.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7653/2026-01-22_AM-RL-XII_Durvalumab_D-1226_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7653/2026-01-22_AM-RL-XII_Durvalumab_D-1226_BAnz.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-12277/2026-01-22_AM-RL-XII_Durvalumab_D-1226_TrG.pdf#page=8)

### Imfinzi · Adults with resectable muscle-invasive bladder cancer eligible for platinum-based chemotherapy in the perioperative setting · L3 · warning · Death component of the failure composite

**Death component of the failure composite**

Decision p. 4 marks the death component of the failure composite with footnote f. Decision p. 8 notes differing figures in Module 4 and the study report. Use the published composite and overall survival estimates and omit the disputed component from inference.

Retain the composite and overall survival. Omit the disputed component count from inference.

[JSON](../data/DE/assessments/DE-GBA-2025-08-01-D-1227-imfinzi.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7656/2026-01-22_AM-RL-XII_Durvalumab_D-1227_BAnz.pdf#page=4) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7656/2026-01-22_AM-RL-XII_Durvalumab_D-1227_BAnz.pdf#page=8)

### Nubeqa · Adult men with metastatic hormone-sensitive prostate cancer · L3 · warning · Severe adverse event heading

**Severe adverse event heading**

Decision p. 6 labels severe events grade ≥3. Reasons p. 11 uses grades 3–4 in the heading but grade ≥3 in the interpretation. Use the decision threshold.

Use the decision threshold for results and preserve the discrepancy in the heading.

[JSON](../data/DE/assessments/DE-GBA-2025-08-15-D-1233-nubeqa.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7696/2026-02-19_AM-RL-XII-XIIa_Darolutamid_D-1233_BAnz.pdf#page=6) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-12357/2026-02-19_AM-RL-XII-XIIa_Darolutamid_D-1233_TrG.pdf#page=11)

### Leqembi · Adults with clinically diagnosed mild cognitive impairment or mild dementia due to Alzheimer’s disease, confirmed amyloid pathology and zero or one copy of ApoE ε4 · L3 · warning · Symptomatic ARIA

**Check statistical interpretation of symptomatische ARIA Ereignissej**

Decision p. 8 reports a confidence interval including one despite p = 0.034 for symptomatic amyloid-related imaging abnormalities in mild dementia. Reasons p. 17 acknowledges the discrepancy and records a disadvantage. Preserve both statistics and that interpretation.

Keep the reported interval and p-value together and follow the G-BA interpretation. The interval includes one and the nominal p-value is below 0.05.

[JSON](../data/DE/assessments/DE-GBA-2025-09-01-D-1054-leqembi.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7692/2026-02-19_AM-RL-XII_Lecanemab_D-1054_BAnz.pdf#page=8) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-12353/2026-02-19_AM-RL-XII_Lecanemab_D-1054_TrG.pdf#page=17)

### Leqembi · Adults with clinically diagnosed mild cognitive impairment or mild dementia due to Alzheimer’s disease, confirmed amyloid pathology and zero or one copy of ApoE ε4 · L3 · warning · Symptomatic ARIA in mild cognitive impairment

**Symptomatic ARIA in mild cognitive impairment**

Decision p. 5 reports a confidence interval including one despite p = 0.016 for symptomatic amyloid-related imaging abnormalities in mild cognitive impairment. Reasons p. 15 acknowledges the discrepancy and records a disadvantage. Preserve both statistics and that interpretation.

Preserve the interval and nominal test with the agency interpretation for mild cognitive impairment.

[JSON](../data/DE/assessments/DE-GBA-2025-09-01-D-1054-leqembi.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7692/2026-02-19_AM-RL-XII_Lecanemab_D-1054_BAnz.pdf#page=5) · [Reasons p. 15](https://www.g-ba.de/downloads/40-268-12353/2026-02-19_AM-RL-XII_Lecanemab_D-1054_TrG.pdf#page=15)

### Tivdak · Adult women with recurrent or metastatic cervical cancer and progression during or after prior systemic therapy · L1 · audit · Tisotumab vedotin name

**Tisotumab vedotin name**

Reasons pp. 11 and 13 call the drug Trastuzumab vedotin in two evidence-gap passages. Decision pp. 2–3 and Reasons pp. 10–11 and 14 identify tisotumab vedotin and confirm the findings. Use the decision name.

Use the name in the final decision. The passages concern the same assessment.

[JSON](../data/DE/assessments/DE-GBA-2025-09-01-D-1236-tivdak.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-7694/2026-02-19_AM-RL-XII_Tisotumab-vedotin_D-1236_BAnz.pdf#page=2) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-7694/2026-02-19_AM-RL-XII_Tisotumab-vedotin_D-1236_BAnz.pdf#page=3) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-12355/2026-02-19_AM-RL-XII_Tisotumab-vedotin_D-1236_TrG.pdf#page=10) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-12355/2026-02-19_AM-RL-XII_Tisotumab-vedotin_D-1236_TrG.pdf#page=11) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-12355/2026-02-19_AM-RL-XII_Tisotumab-vedotin_D-1236_TrG.pdf#page=13)

### Tivdak · Adult women with recurrent or metastatic cervical cancer and progression during or after prior systemic therapy · L3 · warning · Trial analysis status

**Trial analysis status**

Reasons p. 12 describes 24 July 2023 as both final and a prespecified interim analysis. Record it as the submitted cut only. The later 16 January 2024 analysis was unavailable for this assessment.

Use the calendar date of the submitted analysis. Do not substitute the later data cut.

[JSON](../data/DE/assessments/DE-GBA-2025-09-01-D-1236-tivdak.json) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-12355/2026-02-19_AM-RL-XII_Tisotumab-vedotin_D-1236_TrG.pdf#page=12)

### Tevimbra · Adults receiving first-line treatment for metastatic nasopharyngeal carcinoma or recurrent disease unsuitable for curative surgery or radiotherapy · L3 · warning · Severe immune-mediated events

**Check statistical interpretation of Immun- vermittelte schwere UEs**

Decision p. 7 reports a hazard ratio of 6.98 (95% CI 0.86–56.74), p = 0.034 for severe immune-mediated adverse events. Retain both figures and the significant disadvantage described in Reasons p. 8.

Keep the reported interval and p-value together and follow the G-BA interpretation. The interval includes one and the nominal p-value is below 0.05.

[JSON](../data/DE/assessments/DE-GBA-2025-10-01-D-1250-tevimbra.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7733/2026-03-19_AM-RL-XII_Tislelizumab_D-1250_BAnz.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-12452/2026-03-19_AM-RL-XII_Tislelizumab_D-1250_TrG.pdf#page=8)

### Enhertu · Adults with advanced HER2-positive gastric or gastro-oesophageal junction adenocarcinoma after trastuzumab-based first-line treatment · L3 · warning · Severe adverse event definitions

**Severe adverse event definitions**

Decision p. 5 labels overall severe adverse events CTCAE grade 3 or 4. Reasons p. 9 uses grade ≥3. Preserve the published table heading and the G-BA finding of no significant overall difference.

Use the table threshold for counts. Preserve the finding of no significant overall difference.

[JSON](../data/DE/assessments/DE-GBA-2025-10-01-D-1257-enhertu.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7732/2026-03-19_AM-RL-XII_Trastuzumab-deruxtecan_D-1257_BAnz.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-12451/2026-03-19_AM-RL-XII_Trastuzumab-deruxtecan_D-1257_TrG.pdf#page=9)

### Kisunla · Adults with clinically diagnosed mild cognitive impairment or mild dementia due to Alzheimer’s disease, confirmed amyloid pathology and either one or no APOE ε4 alleles · L3 · warning · Infusion reaction estimates

**Infusion reaction estimates**

Decision p. 7 prints infusion reaction risk ratios of 13.76 (95% CI 0.80 to >100, p = 0.015) and 15.56 (95% CI 0.91 to >100, p = 0.007). Both intervals include one despite the reported p-values. Reasons p. 19 interprets a significant disadvantage. Retain both tests and the agency interpretation.

Record both intervals and tests. Retain the committee’s interpretation of harm.

[JSON](../data/DE/assessments/DE-GBA-2025-11-01-D-1254-kisunla.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7776/2026-04-16_AM-RL-XII_Donanemab_D-1254_BAnz.pdf#page=7) · [Reasons p. 19](https://www.g-ba.de/downloads/40-268-12549/2026-04-16_AM-RL-XII_Donanemab_D-1254_TrG.pdf#page=19)

### Omjjara · Adults with moderate or severe anaemia and primary myelofibrosis, post-polycythaemia vera myelofibrosis or post-essential thrombocythaemia myelofibrosis requiring treatment of disease-related splenomegaly or symptoms, either JAK inhibitor-naive or previously treated with ruxolitinib · L3 · warning · Severe adverse event definition

**Severe adverse event definition**

Decision p. 8 labels severe events as CTCAE grades 3 or 4. Reasons p. 12 uses grade ≥3. Retain the decision definition for these counts.

Keep grades 3 or 4 for the table and retain the wider grade definition in the reasons.

[JSON](../data/DE/assessments/DE-GBA-2025-11-01-D-1259-omjjara.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7777/2026-04-16_AM-RL-XII_Momelotinib_D-1259_BAnz.pdf#page=8) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-12550/2026-04-16_AM-RL-XII_Momelotinib_D-1259_TrG.pdf#page=12)

### Ayvakyt · Adults with indolent systemic mastocytosis and moderate to severe symptoms inadequately controlled by symptomatic treatment · L3 · warning · Skin symptom response

**Skin symptom response**

Decision p. 4 gives 70/141 alongside 51.1% for skin symptom response with avapritinib. Reasons p. 8 confirms the direction. Retain the printed values and risk ratio without inferring a corrected percentage.

Keep the printed 70/141 and 51.1% together. Use the reported comparison without deriving a revised response rate.

[JSON](../data/DE/assessments/DE-GBA-2025-11-01-D-1261-ayvakyt.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7810/2026-05-07_AM-RL-XII_Avapritinib_D-1261_BAnz.pdf#page=4) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-12605/2026-05-07_AM-RL-XII_Avapritinib_D-1261_TrG.pdf#page=8)

### Voranigo · Adults and adolescents aged at least 12 years weighing ≥40 kg with predominantly non-enhancing grade 2 astrocytoma or oligodendroglioma harbouring an IDH1-R132 or IDH2-R172 mutation, treated only by surgery and without immediate need for radiotherapy or chemotherapy · L3 · warning · Severe adverse event definition

**Severe adverse event definition**

Decision p. 6 defines severe events as CTCAE grade 3 or 4. Reasons p. 9 uses grade ≥3. Keep the table definition for the numerical estimate.

Use the CTCAE grades 3 or 4 definition for the table and preserve the broader wording in the reasons.

[JSON](../data/DE/assessments/DE-GBA-2025-11-15-D-1256-voranigo.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7807/2026-05-07_AM-RL-XII_Vorasidenib_D-1256_BAnz.pdf#page=6) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-12602/2026-05-07_AM-RL-XII_Vorasidenib_D-1256_TrG.pdf#page=9)

### Voranigo · Adults and adolescents aged at least 12 years weighing ≥40 kg with predominantly non-enhancing grade 2 astrocytoma or oligodendroglioma harbouring an IDH1-R132 or IDH2-R172 mutation, treated only by surgery and without immediate need for radiotherapy or chemotherapy · L3 · warning · FACT-Br analysis denominators

**FACT-Br analysis denominators**

For 156 and 143 participants the table gives 19 and 20 events, respectively, with percentages of 11.3% and 12.3%. These do not reconcile with the displayed denominators.

Keep the event counts, analysis sizes and hazard ratio without substituting a percentage.

[JSON](../data/DE/assessments/DE-GBA-2025-11-15-D-1256-voranigo.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7807/2026-05-07_AM-RL-XII_Vorasidenib_D-1256_BAnz.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-12602/2026-05-07_AM-RL-XII_Vorasidenib_D-1256_TrG.pdf#page=9) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-12602/2026-05-07_AM-RL-XII_Vorasidenib_D-1256_TrG.pdf#page=11)

### Koselugo · Children and adolescents aged 3 to under 18 years with symptomatic, inoperable plexiform neurofibromas associated with neurofibromatosis type 1 · L3 · warning · Supplementary global impression of change

**Supplementary global impression of change**

The table pairs 15/29 with 44.1% before cycle 13 and 8/13 with 57.1% before cycle 25 for tumour pain. The percentages do not match the denominators.

Retain the source rows here and omit these supplementary percentages from the clinical findings.

[JSON](../data/DE/assessments/DE-GBA-2025-11-15-D-1265-koselugo.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7808/2026-05-07_AM-RL-XII_Selumetinib_D-1265_BAnz.pdf#page=4)

### Koselugo · Adults with symptomatic, inoperable plexiform neurofibromas associated with neurofibromatosis type 1 · L3 · warning · PGIS chronic pain response

**PGIS chronic pain response**

Decision p. 5 lists 20/56 alongside 51.8% for chronic pain improvement on PGIS with selumetinib. Reasons p. 9 supports a pain advantage. Retain the separate numerical rating scale estimates and omit the inconsistent PGIS counts.

Omit the disputed count from comparative analysis. Distinguish the numerical rating scale result.

[JSON](../data/DE/assessments/DE-GBA-2025-11-15-D-1266-koselugo.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7809/2026-05-07_AM-RL-XII_Selumetinib_D-1266_BAnz.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-12604/2026-05-07_AM-RL-XII_Selumetinib_D-1266_TrG.pdf#page=9)

### Koselugo · Adults with symptomatic, inoperable plexiform neurofibromas associated with neurofibromatosis type 1 · L1 · audit · Footnote on severe adverse events

**Footnote on severe adverse events**

The grade row points to an EQ-5D footnote. The adjacent adverse event definition and reasons support grade 3 or higher.

Keep grade 3 or higher for the severe event analysis.

[JSON](../data/DE/assessments/DE-GBA-2025-11-15-D-1266-koselugo.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7809/2026-05-07_AM-RL-XII_Selumetinib_D-1266_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7809/2026-05-07_AM-RL-XII_Selumetinib_D-1266_BAnz.pdf#page=7) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-12604/2026-05-07_AM-RL-XII_Selumetinib_D-1266_TrG.pdf#page=11)

### Koselugo · Adults with symptomatic, inoperable plexiform neurofibromas associated with neurofibromatosis type 1 · L3 · warning · Severe infections

**Severe infections**

The risk ratio of 6.25 has a 95% confidence interval of 0.77 to 50.65 and p = 0.048. The reasons identify a disadvantage.

Keep the test and interval together. This estimate remains outside the main summary.

[JSON](../data/DE/assessments/DE-GBA-2025-11-15-D-1266-koselugo.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7809/2026-05-07_AM-RL-XII_Selumetinib_D-1266_BAnz.pdf#page=7) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-12604/2026-05-07_AM-RL-XII_Selumetinib_D-1266_TrG.pdf#page=11)

### Scemblix · Adults with Philadelphia chromosome-positive chronic myeloid leukaemia in chronic phase, first line or after one prior tyrosine kinase inhibitor · L3 · warning · Bosutinib in ASC4FIRST

**Bosutinib in ASC4FIRST**

Decision p. 12 footnote a omits bosutinib from ASC4FIRST. Decision pp. 2–3 and Reasons p. 9 explicitly include bosutinib. The comparison follows the updated analysis.

Retain the comparator in the updated analysis and the final decision.

[JSON](../data/DE/assessments/DE-GBA-2025-12-01-D-1267-scemblix.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-7819/2026-05-21_AM-RL-XII_Asciminib_D-1267_BAnz.pdf#page=2) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-7819/2026-05-21_AM-RL-XII_Asciminib_D-1267_BAnz.pdf#page=3) · [Decision p. 12](https://www.g-ba.de/downloads/39-261-7819/2026-05-21_AM-RL-XII_Asciminib_D-1267_BAnz.pdf#page=12) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-12638/2026-05-21_AM-RL-XII_Asciminib_D-1267_TrG.pdf#page=9)

### Scemblix · Adults with Philadelphia chromosome-positive chronic myeloid leukaemia in chronic phase, first line or after one prior tyrosine kinase inhibitor · L3 · warning · Severe adverse event threshold

**Severe adverse event threshold**

Decision pp. 3 and 11 describe grade 3 or 4 adverse events. Reasons p. 12 uses grade ≥3. The estimate follows the decision table.

Preserve the decision threshold with each estimate.

[JSON](../data/DE/assessments/DE-GBA-2025-12-01-D-1267-scemblix.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-7819/2026-05-21_AM-RL-XII_Asciminib_D-1267_BAnz.pdf#page=3) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-7819/2026-05-21_AM-RL-XII_Asciminib_D-1267_BAnz.pdf#page=11) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-12638/2026-05-21_AM-RL-XII_Asciminib_D-1267_TrG.pdf#page=12)

### Scemblix · Adults with Philadelphia chromosome-positive chronic myeloid leukaemia in chronic phase, first line or after one prior tyrosine kinase inhibitor · L3 · warning · Reported symptom and event percentages

**Reported symptom and event percentages**

Decision p. 5 reports 50/201 as 25.9% for fatigue and 24/201 as 11.7% for nausea and vomiting. Decision p. 11 reports 191/200 as 95.9% for any adverse event, repeated in Reasons p. 11. These counts and percentages do not reconcile. The affected estimates are omitted.

Keep the original values in this note and omit the disputed estimates from inference.

[JSON](../data/DE/assessments/DE-GBA-2025-12-01-D-1267-scemblix.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7819/2026-05-21_AM-RL-XII_Asciminib_D-1267_BAnz.pdf#page=5) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-7819/2026-05-21_AM-RL-XII_Asciminib_D-1267_BAnz.pdf#page=11) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-12638/2026-05-21_AM-RL-XII_Asciminib_D-1267_TrG.pdf#page=11)

### Fabhalta · Adults with complement 3 glomerulopathy · L1 · audit · SF-36 component labels

**SF-36 component labels**

Decision p. 5 labels both physical and mental SF-36 summaries MCS. Reasons p. 9 distinguishes physical PCS from mental MCS. Retain the separate domains, both unusable.

Keep PCS and MCS distinct. Neither domain provided usable evidence.

[JSON](../data/DE/assessments/DE-GBA-2025-12-15-D-1270-fabhalta.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7847/2026-06-04_AM-RL-XII_Iptacopan_D-1270_BAnz.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-12677/2026-06-04_AM-RL-XII_Iptacopan_D-1270_TrG.pdf#page=9)

### Opdivo · Adults with completely resected muscle-invasive urothelial carcinoma, tumour-cell PD-L1 ≥1% and a high recurrence risk who are ineligible for cisplatin or have already received neoadjuvant cisplatin chemotherapy · L3 · warning · Immune-mediated serious adverse events

**Check statistical interpretation of immunvermittelte SUEn**

Decision p. 14 reports a serious immune-mediated event hazard ratio of 2.49 (95% CI 0.97–6.37), p = 0.049. Keep the Cox interval and log-rank test with the disadvantage identified on Reasons p. 10.

Keep the reported interval and p-value together and follow the G-BA interpretation. The interval includes one and the nominal p-value is below 0.05.

[JSON](../data/DE/assessments/DE-GBA-2025-12-15-D-1280-opdivo.json) · [Decision p. 14](https://www.g-ba.de/downloads/39-261-7849/2026-06-04_AM-RL-XII_Nivolumab_D-1280_BAnz.pdf#page=14) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-12679/2026-06-04_AM-RL-XII_Nivolumab_D-1280_TrG.pdf#page=10)

### Opdivo · Adults with completely resected muscle-invasive urothelial carcinoma, tumour-cell PD-L1 ≥1% and a high recurrence risk who are ineligible for cisplatin or have already received neoadjuvant cisplatin chemotherapy · L3 · warning · Severe gastrointestinal disorders

**Check statistical interpretation of Erkrankungen des Gastrointestinal- trakts (SOC, schwere UEk)**

Decision p. 14 reports a severe gastrointestinal event hazard ratio of 0.44 (95% CI 0.19–1.01), p = 0.047. Retain the Cox interval and log-rank test with the advantage identified on Reasons p. 11.

Keep the reported interval and p-value together and follow the G-BA interpretation. The interval includes one and the nominal p-value is below 0.05.

[JSON](../data/DE/assessments/DE-GBA-2025-12-15-D-1280-opdivo.json) · [Decision p. 14](https://www.g-ba.de/downloads/39-261-7849/2026-06-04_AM-RL-XII_Nivolumab_D-1280_BAnz.pdf#page=14) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-12679/2026-06-04_AM-RL-XII_Nivolumab_D-1280_TrG.pdf#page=11)

### Opdivo · Adults with completely resected muscle-invasive urothelial carcinoma, tumour-cell PD-L1 ≥1% and a high recurrence risk who are ineligible for cisplatin or have already received neoadjuvant cisplatin chemotherapy · L3 · warning · EQ-5D deterioration on nivolumab

**EQ-5D deterioration on nivolumab**

Decision p. 12 prints 68/126 (53.5%) for EQ-5D deterioration on nivolumab. The percentage and count disagree. Keep the printed values and use the time-to-event analysis interpreted in Reasons p. 10.

Preserve the published count, percentage and comparative finding separately. Do not replace the percentage by division.

[JSON](../data/DE/assessments/DE-GBA-2025-12-15-D-1280-opdivo.json) · [Decision p. 12](https://www.g-ba.de/downloads/39-261-7849/2026-06-04_AM-RL-XII_Nivolumab_D-1280_BAnz.pdf#page=12) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-12679/2026-06-04_AM-RL-XII_Nivolumab_D-1280_TrG.pdf#page=10)

### Opdivo · Adults with completely resected muscle-invasive urothelial carcinoma, tumour-cell PD-L1 ≥1% and a high recurrence risk who are ineligible for cisplatin or have already received neoadjuvant cisplatin chemotherapy · L3 · warning · Diarrhoea event rate

**Diarrhoea event rate**

The nivolumab row pairs 41/127 with 33.6%. The counts and percentage do not reconcile.

Retain the finding of no significant difference and omit the disputed percentage from the evidence summary.

[JSON](../data/DE/assessments/DE-GBA-2025-12-15-D-1280-opdivo.json) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-7849/2026-06-04_AM-RL-XII_Nivolumab_D-1280_BAnz.pdf#page=11) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-12679/2026-06-04_AM-RL-XII_Nivolumab_D-1280_TrG.pdf#page=9)

### Minjuvi · Adults with relapsed or refractory grade 1–3a follicular lymphoma after at least one systemic line. · L3 · warning · Severe-event labels

**Severe-event labels**

The overall tables use grades 3 or 4. The reasons use grade ≥3 for specific severe events.

Keep the table definition for totals. Preserve the specific-event labels separately.

[JSON](../data/DE/assessments/DE-GBA-2026-01-15-D-1274-minjuvi.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7902/2026-07-02_AM-RL-XII_Tafasitamab_D-1274_BAnz.pdf#page=7) · [Decision p. 12](https://www.g-ba.de/downloads/39-261-7902/2026-07-02_AM-RL-XII_Tafasitamab_D-1274_BAnz.pdf#page=12) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-12759/2026-07-02_AM-RL-XII_Tafasitamab_D-1274_TrG.pdf#page=8)

### Minjuvi · Adults with relapsed or refractory grade 1–3a follicular lymphoma after at least one systemic line. · L3 · warning · Statistical tests and confidence intervals for selected harms

**Statistical tests and confidence intervals for selected harms**

Printed p-values below 0.05 coexist with intervals crossing 1 for COVID-19 pneumonia after one line and febrile neutropenia and gastrointestinal disorders after at least two. The agency reports post hoc stratified testing.

Preserve both and use the agency interpretation of no overall harm difference.

[JSON](../data/DE/assessments/DE-GBA-2026-01-15-D-1274-minjuvi.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7902/2026-07-02_AM-RL-XII_Tafasitamab_D-1274_BAnz.pdf#page=7) · [Decision p. 12](https://www.g-ba.de/downloads/39-261-7902/2026-07-02_AM-RL-XII_Tafasitamab_D-1274_BAnz.pdf#page=12) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-12759/2026-07-02_AM-RL-XII_Tafasitamab_D-1274_TrG.pdf#page=8)

### Dawnzera · Adults and adolescents aged 12 or older with recurrent hereditary angioedema attacks requiring routine prophylaxis. · L3 · warning · Indirect discontinuation estimate

**Indirect discontinuation estimate**

The decision reports n. b. for the indirect comparison, while the reasons describe no significant difference.

Leave /trials/0/safety/3/contrast null and preserve both statements.

[JSON](../data/DE/assessments/DE-GBA-2026-03-01-D-1284-dawnzera.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-7964/2026-08-20_AM-RL-XII_Donidalorsen_D-1284_BAnz.pdf#page=9) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-12869/2026-08-20_AM-RL-XII_Donidalorsen_D-1284_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-12869/2026-08-20_AM-RL-XII_Donidalorsen_D-1284_TrG.pdf#page=10)

### Dawnzera · Adults and adolescents aged 12 or older with recurrent hereditary angioedema attacks requiring routine prophylaxis. · L3 · warning · APeX-2 placebo denominator for any adverse event

**APeX-2 placebo denominator for any adverse event**

The supplementary row gives 30 (76.9%) with N=40, while the serious event and discontinuation rows give N=39.

Do not substitute denominators. Retain 39 for the specific safety estimates and omit the supplementary aggregate.

[JSON](../data/DE/assessments/DE-GBA-2026-03-01-D-1284-dawnzera.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7964/2026-08-20_AM-RL-XII_Donidalorsen_D-1284_BAnz.pdf#page=8) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-7964/2026-08-20_AM-RL-XII_Donidalorsen_D-1284_BAnz.pdf#page=9) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-12869/2026-08-20_AM-RL-XII_Donidalorsen_D-1284_TrG.pdf#page=7)

### Tepezza · Adults with moderate to severe thyroid eye disease. · L3 · warning · GO-QoL visual function footnotes

**GO-QoL visual function footnotes**

The decision attaches h to the p-value and k to the placebo changes. Footnote k describes an unrounded p-value below 0.05 and h describes follow-up availability. The reasons explicitly call the effect significant.

Keep printed p = 0.050 and the G-BA interpretation in the chronic group. Do not reassign footnotes.

[JSON](../data/DE/assessments/DE-GBA-2026-03-01-D-1296-tepezza.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7969/2026-08-20_AM-RL-XII_Teprotumumab_D-1296_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7969/2026-08-20_AM-RL-XII_Teprotumumab_D-1296_BAnz.pdf#page=7) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-12874/2026-08-20_AM-RL-XII_Teprotumumab_D-1296_TrG.pdf#page=12)

### Verzenios · Premenopausal and postmenopausal women with hormone receptor-positive, HER2-negative, node-positive early breast cancer at high risk of recurrence, for adjuvant treatment. · L3 · warning · Premenopausal EQ-5D VAS footnote

**Premenopausal EQ-5D VAS footnote**

The table cites footnote e (0–52 symptom scale) for EQ-5D VAS despite a baseline of 77.9. Footnote f describes health status on a 0–100 scale.

Keep the reported EQ-5D change in /trials/0/patient_reported_outcomes/1 without assigning a scale range.

[JSON](../data/DE/assessments/DE-GBA-2026-03-01-D-1303-verzenios.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7965/2026-08-20_AM-RL-XII_Abemaciclib_D-1303_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7965/2026-08-20_AM-RL-XII_Abemaciclib_D-1303_BAnz.pdf#page=6) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-12870/2026-08-20_AM-RL-XII_Abemaciclib_D-1303_TrG.pdf#page=11)

### Inluriyo · Adults with ER-positive, HER2-negative, locally advanced or metastatic breast cancer with an activating ESR1 mutation after disease progression on endocrine therapy. · L3 · warning · First-line tamoxifen restrictions

**First-line tamoxifen restrictions**

The decision limits premenopausal use to women without previous (neo)adjuvant tamoxifen. The reasons also discuss retreatment with ovarian suppression after a gap exceeding 12 months.

Retain the decision restriction for /patient_groups/0/agency_comparators/0.

[JSON](../data/DE/assessments/DE-GBA-2026-03-15-D-1313-inluriyo.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-7993/2026-09-03_AM-RL-XII_Imlunestrant_D-1313_BAnz.pdf#page=2) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-12907/2026-09-03_AM-RL-XII_Imlunestrant_D-1313_TrG.pdf#page=8)

### Inluriyo · Adults with ER-positive, HER2-negative, locally advanced or metastatic breast cancer with an activating ESR1 mutation after disease progression on endocrine therapy. · L3 · warning · Later-line survival table footnotes

**Later-line survival table footnotes**

Page 9 labels the comparator fulvestrant with footnote a and the p-value with d. The legend on page 11 has only a–c, with a describing statistics. The reasons confirm one exemestane recipient.

Use the full comparative arm for /trials/0/results/3 and avoid inferring analysis stratification.

[JSON](../data/DE/assessments/DE-GBA-2026-03-15-D-1313-inluriyo.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-7993/2026-09-03_AM-RL-XII_Imlunestrant_D-1313_BAnz.pdf#page=9) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-7993/2026-09-03_AM-RL-XII_Imlunestrant_D-1313_BAnz.pdf#page=11) · [Reasons p. 19](https://www.g-ba.de/downloads/40-268-12907/2026-09-03_AM-RL-XII_Imlunestrant_D-1313_TrG.pdf#page=19) · [Reasons p. 23](https://www.g-ba.de/downloads/40-268-12907/2026-09-03_AM-RL-XII_Imlunestrant_D-1313_TrG.pdf#page=23)

### Akeega · Adults with metastatic hormone-sensitive prostate cancer and germline or somatic BRCA1/2 mutations. · L3 · warning · Definition of severe adverse events

**Definition of severe adverse events**

The overall severe event row specifies CTCAE grade 3 or 4 on decision p. 7. The reasons use grade ≥3 on pp. 11–13. The specific events in the decision use ≥3 on p. 8.

Use decision grades for the numbers and preserve the broader description in the reasons.

[JSON](../data/DE/assessments/DE-GBA-2026-03-15-D-1314-akeega.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7997/2026-09-03_AM-RL-XII_Niraparib-Abirateronacetat_D-1314_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7997/2026-09-03_AM-RL-XII_Niraparib-Abirateronacetat_D-1314_BAnz.pdf#page=8) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-12914/2026-09-03_AM-RL-XII_Niraparib-Abirateronacetat_D-1314_TrG.pdf#page=11) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-12914/2026-09-03_AM-RL-XII_Niraparib-Abirateronacetat_D-1314_TrG.pdf#page=12) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-12914/2026-09-03_AM-RL-XII_Niraparib-Abirateronacetat_D-1314_TrG.pdf#page=13)

### Akeega · Adults with metastatic hormone-sensitive prostate cancer and germline or somatic BRCA1/2 mutations. · L3 · warning · Counts for components of symptomatic progression

**Counts for components of symptomatic progression**

Control counts for cancer morbidity, radiotherapy and new systemic treatment are 4, 7 and 4 in the table, versus 5, 8 and 6 in footnotes d, e and g. Counts may reflect first versus any component events, but the distinction is not explicit in the decision.

Retain both sets in this note. Use the reported composite without adding component counts.

[JSON](../data/DE/assessments/DE-GBA-2026-03-15-D-1314-akeega.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7997/2026-09-03_AM-RL-XII_Niraparib-Abirateronacetat_D-1314_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7997/2026-09-03_AM-RL-XII_Niraparib-Abirateronacetat_D-1314_BAnz.pdf#page=5) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7997/2026-09-03_AM-RL-XII_Niraparib-Abirateronacetat_D-1314_BAnz.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-12914/2026-09-03_AM-RL-XII_Niraparib-Abirateronacetat_D-1314_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-12914/2026-09-03_AM-RL-XII_Niraparib-Abirateronacetat_D-1314_TrG.pdf#page=10)

### Zynyz · Adults receiving first-line treatment for metastatic or recurrent locally advanced Merkel cell carcinoma unsuitable for curative surgery or radiotherapy. · L3 · warning · Severity grade of adverse events

**Severity grade of adverse events**

The decision on p. 4 labels 32/101 severe adverse events CTCAE grade 3 or 4. The reasons on p. 6 use grade ≥3 for the same count.

Both labels are retained.

[JSON](../data/DE/assessments/DE-GBA-2026-04-01-D-1286-zynyz.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8044/2026-10-01_AM-RL-XII_Retifanlimab_D-1286_BAnz.pdf#page=4) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-12996/2026-10-01_AM-RL-XII_Retifanlimab_D-1286_TrG.pdf#page=6)

### Zynyz · Adults receiving first-line therapy for metastatic or inoperable locally recurrent squamous cell carcinoma of the anal canal · L3 · warning · POD1UM-303 severe event ratio and discontinuation denominator

**POD1UM-303 severe event ratio and discontinuation denominator**

Decision p. 5 gives a risk ratio of 1.08 for grade ≥3 events, which differs from the crude ratio from the published counts. It also lists 5 control discontinuations (3.3%) with N = 154, whereas the other safety rows use 152 controls.

Keep the printed effect measure, discontinuation count and percentages. A crude calculation cannot establish the analysis method.

[JSON](../data/DE/assessments/DE-GBA-2026-04-01-D-1287-zynyz.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-8046/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_BAnz.pdf#page=5) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-12999/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_TrG.pdf#page=7)

### Kerendia · Adults with symptomatic chronic heart failure and preserved (LVEF ≥50%) or mildly reduced (LVEF 40–49%) ejection fraction · L3 · warning · Inconsistent methods for selected safety outcomes

**Inconsistent methods for selected safety outcomes**

Decision p. 7 footnote m reports differing descriptions of the statistical method in Module 4 A and appendix H for serious events, discontinuations and serious renal or urinary events.

Retain all estimates as published without choosing between methods.

[JSON](../data/DE/assessments/DE-GBA-2026-05-01-D-1315-kerendia.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-8055/2026-10-15_AM-RL-XII_Finerenon_D-1315_BAnz.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-8055/2026-10-15_AM-RL-XII_Finerenon_D-1315_BAnz.pdf#page=7) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-13025/2026-10-15_AM-RL-XII_Finerenon_D-1315_TrG.pdf#page=12)

### Kerendia · Adults with symptomatic chronic heart failure and preserved (LVEF ≥50%) or mildly reduced (LVEF 40–49%) ejection fraction · L3 · warning · First atrial fibrillation in controls

**First atrial fibrillation in controls**

Decision p. 4 pairs 99 events in 1,373 controls with 7.6%. The printed proportion does not match the fraction.

Keep the published fraction and percentage side by side. Do not recompute either value.

[JSON](../data/DE/assessments/DE-GBA-2026-05-01-D-1315-kerendia.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8055/2026-10-15_AM-RL-XII_Finerenon_D-1315_BAnz.pdf#page=4) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-13025/2026-10-15_AM-RL-XII_Finerenon_D-1315_TrG.pdf#page=10)

### Vyloy · Adults receiving first-line treatment for locally advanced inoperable or metastatic HER2-negative, CLDN18.2-positive adenocarcinoma of the stomach or gastro-oesophageal junction · L3 · warning · Oesophageal site restrictions in the gastric and gastro-oesophageal junction comparator list

**Oesophageal site restrictions in the gastric and gastro-oesophageal junction comparator list**

Decision pp. 2–3 and reasons pp. 4–5 restrict three chemotherapy options to oesophageal adenocarcinoma although group b is defined by gastric or gastro-oesophageal junction primary sites.

Retain the exact site restrictions on each option. The evaluated comparison was CAPOX.

[JSON](../data/DE/assessments/DE-GBA-2026-05-15-D-1329-vyloy.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-8092/2026-11-05_AM-RL-XII_Zolbetuximab_D-1329.pdf#page=2) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-8092/2026-11-05_AM-RL-XII_Zolbetuximab_D-1329.pdf#page=3) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-13082/2026-11-05_AM-RL-XII_Zolbetuximab_D-1329_TrG.pdf#page=4) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-13082/2026-11-05_AM-RL-XII_Zolbetuximab_D-1329_TrG.pdf#page=5)

### Enflonsia · Newborns and infants in their first RSV season with an indication for secondary prophylaxis of RSV lower respiratory tract disease. · L3 · warning · Severe event grade definition

**Severe event grade definition**

The decision reports CTCAE grade 3 or 4 through day 42. The reasons heading uses grade ≥3.

Use the grade definition printed in the decision table and retain the separate heading in this note.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1268-enflonsia.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8115/2026-11-19_AM-RL-XII_Clesrovimab_D-1268.pdf#page=4) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-13113/2026-11-19_AM-RL-XII_Clesrovimab_D-1268_TrG.pdf#page=9)

### Besponsa · Children aged ≥1 year with CD22-positive B-cell precursor ALL in first relapse after allogeneic transplantation, very high-risk first relapse, second or later relapse, or refractory disease. All relevant BCR-ABL-directed options should have been exhausted in Ph-positive disease. · L3 · warning · Discontinuation rate in ITCC-059 stratum 1A

**Discontinuation rate in ITCC-059 stratum 1A**

The decision reports 6/13 (46.2%) and the reasons report 6 (61.5%).

Preserve both and use the final decision table for the structured rate.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1323-besponsa.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-8119/2026-11-19_AM-RL-XII_Inotuzumab-ozogamicin_D-1323.pdf#page=5) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-13117/2026-11-19_AM-RL-XII_Inotuzumab-ozogamicin_D-1323_TrG.pdf#page=8)

### Besponsa · Children aged ≥1 year with CD22-positive B-cell precursor ALL in first relapse after allogeneic transplantation, very high-risk first relapse, second or later relapse, or refractory disease. All relevant BCR-ABL-directed options should have been exhausted in Ph-positive disease. · L3 · warning · Severity definition in ITCC-059

**Severity definition in ITCC-059**

The decision gives CTCAE grades 3 or 4. The reasons give CTCAE grade ≥3 with identical counts.

Use the decision definition and retain the reasons label separately.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1323-besponsa.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-8119/2026-11-19_AM-RL-XII_Inotuzumab-ozogamicin_D-1323.pdf#page=5) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-13117/2026-11-19_AM-RL-XII_Inotuzumab-ozogamicin_D-1323_TrG.pdf#page=8)

### Blincyto · Adults with CD19-positive relapsed or refractory B-cell precursor ALL. In Ph-positive disease, at least two tyrosine kinase inhibitors should have failed and no alternative treatment options remain. · L3 · warning · Complete MRD remission row

**Complete MRD remission row**

The supplementary row reports 64/271 (23.6%) versus 12/134 (9.0%) alongside a risk ratio of 1.00 (95% CI 0.69–1.45, p = 0.98). The reported contrast appears inconsistent with the displayed proportions.

Preserve the printed estimates without recalculation. This row is distinct from MRD remission over the first two cycles and does not inform the finding.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1324-blincyto.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-8121/2026-11-19_AM-RL-XII_Blinatumomab_D-1324.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-8121/2026-11-19_AM-RL-XII_Blinatumomab_D-1324.pdf#page=8) · [Reasons p. 19](https://www.g-ba.de/downloads/40-268-13119/2026-11-19_AM-RL-XII_Blinatumomab_D-1324_TrG.pdf#page=19)

### Blincyto · Adults with newly diagnosed Ph-negative, CD19-positive B-cell precursor ALL undergoing consolidation · L3 · warning · Relapse definition

**Relapse definition**

The decision says >5% otherwise unexplained marrow blasts. The reasons say 5% without an inequality.

Use >5% for the marrow component of relapse. The other relapse criteria remain unchanged.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1328-blincyto.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=7) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=11)

### Blincyto · Adults with newly diagnosed Ph-negative, CD19-positive B-cell precursor ALL undergoing consolidation · L3 · warning · Severe adverse event definition

**Severe adverse event definition**

The table heading says CTCAE grade 3 or 4. The written reasons use grade ≥3. The decision footnote specifies grade ≥3 for neurological toxicity.

Use CTCAE grade ≥3. For blood and lymphatic system disorders and for metabolism and nutrition disorders the trial captured only grades 4 and 5. Keep the published counts.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1328-blincyto.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=7) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=12)

### Retsevmo · Children aged 2 to under 12 with advanced RET fusion-positive thyroid cancer refractory to radioiodine where radioiodine is appropriate. · L3 · warning · Assessed age range differs in summary

**Assessed age range differs in summary**

Reasons p. 8 §2.1.4 describes the assessed indication as adults and children aged ≥2. Decision p. 2, reasons p. 4 and the conclusion on reasons p. 8 limit the assessment to children aged 2 to <12.

The record uses the decision population.

[JSON](../data/DE/assessments/DE-GBA-2026-06-15-D-1332-retsevmo.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-8165/2026-12-03_AM-RL-XII_Selpercatinib_D-1332.pdf#page=2) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-13187/2026-12-03_AM-RL-XII_Selpercatinib_D-1332_TrG.pdf#page=4) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-13187/2026-12-03_AM-RL-XII_Selpercatinib_D-1332_TrG.pdf#page=8)

### Agamree · Patients aged 2 to <4 years with Duchenne muscular dystrophy · L3 · warning · Severe adverse event definition

**Severe adverse event definition**

The table heading gives CTCAE grade 3. The written reasons specify grade ≥3. Both report zero severe events.

Use CTCAE grade ≥3. Preserve the 0/10 severe events and the separate 0/10 serious events.

[JSON](../data/DE/assessments/DE-GBA-2026-06-15-D-1345-agamree.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8157/2026-12-03_AM-RL-XII_Vamorolon_D-1345.pdf#page=4) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-13174/2026-12-03_AM-RL-XII_Vamorolon_D-1345_TrG.pdf#page=6)

## Population wording

### Kalydeco · Children aged 2–5 years weighing 7 to under 25 kg with cystic fibrosis and a class III CFTR gating mutation of G551D, G1244E, G1349D, G178R, G551S, S1251N, S1255P, S549N or S549R · L3 · warning · Eligibility and subgroup wording

**Check population or comparator**

Reasons p. 5 identifies study 102 as enrolling ages 12 and older. Reasons p. 8 also describes ages 12–18. Follow Decision p. 6 for the broader transferred population and keep the narrower age reference for growth.

Use the formal decision for population scope. Keep differing descriptions in context without expanding or narrowing eligibility.

[JSON](../data/DE/assessments/DE-GBA-2019-09-01-D-479-kalydeco.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4177/2020-02-20_AM-RL-XII_Ivacaftor_D-479_BAnz.pdf#page=6) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-6368/2020-02-20_AM-RL-XII_Ivacaftor_D-479_TrG.pdf#page=5) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-6368/2020-02-20_AM-RL-XII_Ivacaftor_D-479_TrG.pdf#page=8)

### Trulicity · Adults with type 2 diabetes and inadequate glycaemic control despite diet and exercise · L3 · warning · Eligibility and subgroup wording

**Check population or comparator**

Decision p. 3 defines the insulin-treated group without renal impairment. Reasons pp. 22–23 describe prior non-insulin treatment in the summary but assess insulin-treated patients in AWARD-4. Keep the decision scope.

Use the formal decision for population scope. Keep differing descriptions in context without expanding or narrowing eligibility.

[JSON](../data/DE/assessments/DE-GBA-2020-02-01-D-511-trulicity.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4373/2020-07-16_AM-RL-XII_Dulaglutid_D-511_BAnz.pdf#page=3) · [Reasons p. 22](https://www.g-ba.de/downloads/40-268-6732/2020-07-16_AM-RL-XII_Dulaglutid_D-511_TrG.pdf#page=22) · [Reasons p. 23](https://www.g-ba.de/downloads/40-268-6732/2020-07-16_AM-RL-XII_Dulaglutid_D-511_TrG.pdf#page=23)

### Kisqali · Postmenopausal women with hormone receptor-positive, HER2-negative locally advanced or metastatic breast cancer receiving initial or subsequent endocrine therapy · L3 · warning · Analysis population or denominator

**Check population or comparator**

Decision pp. 3 and 10 give subgroup totals of 572 and 139 versus a full survival population of 726. Retain the separate sets without assuming exhaustive subgroup coverage.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2020-03-01-D-518-kisqali.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4428/2020-08-20_AM-RL-XII_Ribociclib_D-518_BAnz.pdf#page=3) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-4428/2020-08-20_AM-RL-XII_Ribociclib_D-518_BAnz.pdf#page=10)

### Evenity · Postmenopausal women with established osteoporosis and markedly increased fracture risk · L3 · warning · Analysis population or denominator

**Check population or comparator**

Decision p. 11 gives 106 and 113 deaths in all randomised women without a hazard ratio. Preserve the distinct safety-population contrast from Decision p. 3.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2020-03-15-D-516-evenity.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4441/2020-09-03_AM-RL-XII_Romosozumab_D-516_BAnz.pdf#page=3) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-4441/2020-09-03_AM-RL-XII_Romosozumab_D-516_BAnz.pdf#page=11)

### Rybelsus, Ozempic · Adults with type 2 diabetes inadequately controlled by diet and exercise with or without previous medication · L2 · applied amendment · Rybelsus and Ozempic comparator and safety correction

**Check population or comparator**

Decision p. 3 originally included human insulin for b1 and b2. The correction of 5 August 2021 removed it and deleted the conflicting neutral safety sentence on Decision p. 6. Retain the corrected comparators and safety disadvantage in this historical record.

Apply the 5 August 2021 correction to b1 and b2 and retain the historical status.

[JSON](../data/DE/assessments/DE-GBA-2020-11-01-D-597-rybelsus-ozempic.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4791/2021-04-15_AM-RL-XII_Semaglutid_D-597_BAnz.pdf#page=3) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4791/2021-04-15_AM-RL-XII_Semaglutid_D-597_BAnz.pdf#page=6) · [Amendment 2 p. 1](https://www.g-ba.de/downloads/39-261-4965/2021-08-05_AM-RL-XII_Semaglutid_D-597_BAnz.pdf#page=1) · [Amendment 2 p. 2](https://www.g-ba.de/downloads/39-261-4965/2021-08-05_AM-RL-XII_Semaglutid_D-597_BAnz.pdf#page=2)

### Repatha · Children aged 10–17 with heterozygous familial hypercholesterolaemia or children aged 10–11 with homozygous disease · L3 · warning · Eligibility and subgroup wording

**Check population or comparator**

Decision p. 3 defines group a2 after exhaustion of options. Reasons pp. 11–12 use the opposite wording in the no-data sentence. Reasons p. 13 confirms the apheresis comparator. Retain the decision scope.

Use the formal decision for population scope. Keep differing descriptions in context without expanding or narrowing eligibility.

[JSON](../data/DE/assessments/DE-GBA-2022-01-01-D-758-repatha.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5467/2022-06-16_AM-RL-XII_Evolocumab_D-758_BAnz.pdf#page=3) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-8576/2022-06-16_AM-RL-XII_Evolocumab_D-758_TrG.pdf#page=11) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-8576/2022-06-16_AM-RL-XII_Evolocumab_D-758_TrG.pdf#page=12) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-8576/2022-06-16_AM-RL-XII_Evolocumab_D-758_TrG.pdf#page=13)

### Abecma · Adults with relapsed and refractory multiple myeloma after at least three prior therapies including an immunomodulator, a proteasome inhibitor and an anti-CD38 antibody, with progression on the last therapy · L3 · warning · Analysis population or denominator

**Check population or comparator**

Decision p. 3 describes an authorised-dose population as having received therapy. Reasons pp. 5–6 distinguish intended-dose cohorts of 136 and 42 from 124 and 38 infused. Keep these denominators separate.

Keep the published endpoint-specific sets and arm order. Do not infer missing denominators or interchange analysis populations.

[JSON](../data/DE/assessments/DE-GBA-2022-01-01-D-779-abecma.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5470/2022-06-16_AM-RL-XII_Idecabtagen%20vicleucel_D-779_BAnz.pdf#page=3) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-8579/2022-06-16_AM-RL-XII_Idecabtagen%20vicleucel_D-779_TrG.pdf#page=5) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-8579/2022-06-16_AM-RL-XII_Idecabtagen%20vicleucel_D-779_TrG.pdf#page=6)

### Verzenios · Adults with hormone receptor-positive, HER2-negative, node-positive early breast cancer at high risk of recurrence · L2 · applied amendment · Verzenios eligible populations a1 and a2

**Check population or comparator**

Decision p. 17 originally reports 4470–4130 and 2360–5220 eligible women. Amendment2 p. 1 replaces these with 2360–4130 and 4470–5220 respectively. Use the correction.

Use the corrected ranges in the second amendment.

[JSON](../data/DE/assessments/DE-GBA-2022-05-01-D-811-verzenios.json) · [Decision p. 17](https://www.g-ba.de/downloads/39-261-5662/2022-10-20_AM-RL-XII_Abemaciclib_D-811_BAnz.pdf#page=17) · [Amendment 2 p. 1](https://www.g-ba.de/downloads/39-261-5719/2022-11-08_AM-RL-XII_Abemaciclib_D-811_BAnz.pdf#page=1)

### Zerbaxa · Adults in the licensed infection groups · L3 · warning · Schedule group labels

**Different group lettering in the dosing table**

The treatment schedule labels complicated urinary infection b and pyelonephritis c. The decision labels pyelonephritis b and complicated urinary infection c.

Match by clinical population and keep the decision labels. Do not join by letter alone.

[JSON](../data/DE/assessments/DE-GBA-2022-05-01-D-815-zerbaxa.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5701/2022-11-03_AM-RL-XII_Ceftolozan-Tazobactam_D-815_BAnz.pdf#page=3) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-8972/2022-11-03_AM-RL-XII_Ceftolozan-Tazobactam_D-815_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-8972/2022-11-03_AM-RL-XII_Ceftolozan-Tazobactam_D-815_TrG.pdf#page=10)

### Zavicefta · Adults and children aged at least three months, with bacteraemia restricted to adults in the licensed infection groups · L3 · warning · Schedule group labels

**Different group lettering in the dosing table**

The schedule labels Gram-negative infections A and bacteraemia E. The decision lists those as e and d. Its groups a, b and c correspond to B, C and D in the schedule.

Match by clinical population and keep the decision labels. Do not join by letter alone.

[JSON](../data/DE/assessments/DE-GBA-2022-05-01-D-816-zavicefta.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5703/2022-11-03_AM-RL-XII_Ceftazidim-Avibactam_D-816_BAnz.pdf#page=3) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-8974/2022-11-03_AM-RL-XII_Ceftazidim-Avibactam_D-816_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-8974/2022-11-03_AM-RL-XII_Ceftazidim-Avibactam_D-816_TrG.pdf#page=10)

### Amvuttra · Adults with hereditary transthyretin amyloidosis and stage 1 or 2 polyneuropathy · L3 · warning · Assessed population and treatment roles

**Check population or comparator**

Decision p. 2 and Reasons p. 5 allow tafamidis for stage 1 or patisiran. Reasons p. 9 mentions only patisiran in the summary. Preserve both comparator options and restrict the rating to patisiran.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-877-amvuttra.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-5953/2023-04-06_AM-RL-XII_Vutrisiran_D-877_BAnz.pdf#page=2) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-9413/2023-04-06_AM-RL-XII_Vutrisiran_D-877_TrG.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9413/2023-04-06_AM-RL-XII_Vutrisiran_D-877_TrG.pdf#page=9)

### Carvykti · Adults with relapsed and refractory multiple myeloma progressing during their last treatment after at least three treatments including an immunomodulator, a proteasome inhibitor and an anti-CD38 antibody · L3 · warning · Analysis population and denominators

**Check population or comparator**

Decision p. 3 gives 516 for CARTITUDE-4, while Reasons p. 6 gives 419 in the intention-to-treat population. Retain only the agreed 49-patient subset and leave the full trial count unset.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2023-02-15-D-919-carvykti.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6126/2023-08-17_AM-RL-XII_Ciltacabtagen%20autoleucel_D-919_BAnz.pdf#page=3) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-9716/2023-08-17_AM-RL-XII_Ciltacabtagen%20autoleucel_D-919_TrG.pdf#page=6)

### Orkambi · Children aged 1 to under 2 years with cystic fibrosis homozygous for the F508del mutation in CFTR · L3 · warning · Timing, eligibility or historical scope

**Check population or comparator**

Reasons p. 9 calls the previous finding from age 12 an indication of considerable added benefit. Reasons p. 10 calls it a hint. Omit the disputed historical grade. Decision p. 2 gives a hint of non-quantifiable added benefit for children aged 1 to under 2.

Use the decision or the analysis-specific description identified in the note. Do not impute unreported dates, earlier ratings or subgroup membership.

[JSON](../data/DE/assessments/DE-GBA-2023-07-15-D-947-orkambi.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-6408/2024-01-18_AM-RL-XII_Lumacaftor-Ivacaftor_D-947_BAnz.pdf#page=2) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-10145/2024-01-18_AM-RL-XII_Lumacaftor-Ivacaftor_D-947_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-10145/2024-01-18_AM-RL-XII_Lumacaftor-Ivacaftor_D-947_TrG.pdf#page=10)

### Columvi · Adults with relapsed or refractory diffuse large B-cell lymphoma after at least two lines of systemic treatment · L3 · warning · Analysis population and denominators

**Check population or comparator**

Reasons p. 5 reports 155 people treated in the three relevant cohorts. Decision p. 5 lists 154 in the safety set including one misclassified patient and excluding an untreated patient. Retain the endpoint-specific populations and leave the overall treatment count unset.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2023-08-01-D-963-columvi.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6450/2024-02-01_AM-RL-XII_Glofitamab_D-963_BAnz.pdf#page=5) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-10194/2024-02-01_AM-RL-XII_Glofitamab_D-963_TrG.pdf#page=5)

### Galafold · Adults and adolescents aged at least 12 with confirmed Fabry disease (alpha-galactosidase A deficiency) and a mutation amenable to migalastat · L3 · warning · Analysis population and denominators

**Check population or comparator**

Reasons p. 6 reports 60 randomised participants. Decision pp. 3–5 uses 34 and 18 for the available endpoints. Keep the randomised and endpoint populations separate without inferring reasons for the difference.

Keep the endpoint-specific denominators. Separate the randomised, treated and evaluable populations and avoid back-calculating missing counts.

[JSON](../data/DE/assessments/DE-GBA-2023-08-15-D-967-galafold.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6479/2024-02-15_AM-RL-XII_Migalastat_D-967_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6479/2024-02-15_AM-RL-XII_Migalastat_D-967_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6479/2024-02-15_AM-RL-XII_Migalastat_D-967_BAnz.pdf#page=5) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-10244/2024-02-15_AM-RL-XII_Migalastat_D-967_TrG.pdf#page=6)

### Kymriah · Adults with relapsed or refractory diffuse large B-cell lymphoma after at least two systemic treatment lines · L3 · warning · Agency interpretation and analysis choice

**Check population or comparator**

Decision p. 3 gives 108 deaths for JULIET with follow-up. Reasons p. 6 gives 107 for JULIET alone. Kept the combined count and identified its scope.

Preserve the finding selected by the G-BA and the distinctions between analyses. Keep supplementary and omitted figures out of decision drivers.

[JSON](../data/DE/assessments/DE-GBA-2023-09-01-D-977-kymriah.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6477/2024-02-15_AM-RL-XII_Tisagenlecleucel_D-977_BAnz.pdf#page=3) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-10242/2024-02-15_AM-RL-XII_Tisagenlecleucel_D-977_TrG.pdf#page=6)

### Kymriah · Adults with relapsed or refractory diffuse large B-cell lymphoma after at least two systemic treatment lines · L3 · warning · Severity threshold

**Check population or comparator**

Decision p. 5 reports grade ≥3 safety events using period-specific denominators of 115 and 100 after infusion. Reasons p. 8 calls these grade 3/4 and refers to the intention-to-treat population. Retained the decision table definitions and denominators.

Retain the G-BA table and its study-specific definition. Preserve the competing wording and check the event grades before pooling.

[JSON](../data/DE/assessments/DE-GBA-2023-09-01-D-977-kymriah.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6477/2024-02-15_AM-RL-XII_Tisagenlecleucel_D-977_BAnz.pdf#page=5) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-10242/2024-02-15_AM-RL-XII_Tisagenlecleucel_D-977_TrG.pdf#page=8)

### Olumiant · Children and adolescents aged 2–17 with moderate to severe atopic dermatitis eligible for systemic treatment · L3 · warning · Assessed population and treatment roles

**Check population or comparator**

Decision p. 2 defines groups a and b by severity at ages 2–11. Decision p. 4 reports combined severity estimates by age instead. Reasons pp. 9–10 explain the use of earlier dupilumab estimates with partly different populations. Kept the published age-specific figures in notes and left severity-specific counts blank.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2023-11-15-D-989-olumiant.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-6583/2024-05-02_AM-RL-XII_Baricitinib_D-989_BAnz.pdf#page=2) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6583/2024-05-02_AM-RL-XII_Baricitinib_D-989_BAnz.pdf#page=4) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-10455/2024-05-02_AM-RL-XII_Baricitinib_D-989_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-10455/2024-05-02_AM-RL-XII_Baricitinib_D-989_TrG.pdf#page=10)

### Elucirem · Adults and children aged at least 2 years requiring contrast-enhanced MRI to improve detection and visualisation of pathology with blood–brain barrier disruption or vascular abnormalities · L1 · audit · Study name spelling

**Check population or comparator**

Reasons pp. 6–7 refer to the body imaging study as both PROMIS and PROMISE. Use PROMISE from the detailed eligibility description and retain a single trial.

Use PROMISE for the body imaging study and retain both spellings for lookup.

[JSON](../data/DE/assessments/DE-GBA-2024-04-01-D-1050-elucirem.json) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-10797/2024-09-19_AM-RL-XII_Gadopiclenol_D-1050_TrG.pdf#page=6) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-10797/2024-09-19_AM-RL-XII_Gadopiclenol_D-1050_TrG.pdf#page=7)

### Truqap · Adults with oestrogen receptor-positive, HER2-negative, locally advanced or metastatic breast cancer and at least one PIK3CA, AKT1 or PTEN alteration after recurrence or progression during or after endocrine therapy · L3 · warning · Assessed population and treatment roles

**Population, comparator or finding**

For group a2, reasons p. 20 mentions placebo plus fulvestrant in the conclusion although decision p. 3 specifies tamoxifen or palbociclib plus a non-steroidal aromatase inhibitor. The decision controls.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1110-truqap.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-7143/2025-04-03_AM-RL-XII_Capivasertib_D-1110_BAnz.pdf#page=3) · [Reasons p. 20](https://www.g-ba.de/downloads/40-268-11374/2025-04-03_AM-RL-XII_Capivasertib_D-1110_TrG.pdf#page=20)

### Kisqali · Patients receiving adjuvant therapy for hormone receptor-positive, HER2-negative early breast cancer at high risk of recurrence · L3 · warning · Assessed population and treatment roles

**Population, comparator or finding**

For men, reasons pp. 16 and 18 state that no data were submitted but then say added benefit is established. Decision pp. 3 and 18 and reasons p. 10 support the retained finding of no proven added benefit.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2024-12-15-D-1137-kisqali.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-7240/2025-06-05_AM-RL-XII_Ribociclib_D-1137_BAnz.pdf#page=3) · [Decision p. 18](https://www.g-ba.de/downloads/39-261-7240/2025-06-05_AM-RL-XII_Ribociclib_D-1137_BAnz.pdf#page=18) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-11537/2025-06-05_AM-RL-XII_Ribociclib_D-1137_TrG.pdf#page=10) · [Reasons p. 16](https://www.g-ba.de/downloads/40-268-11537/2025-06-05_AM-RL-XII_Ribociclib_D-1137_TrG.pdf#page=16) · [Reasons p. 18](https://www.g-ba.de/downloads/40-268-11537/2025-06-05_AM-RL-XII_Ribociclib_D-1137_TrG.pdf#page=18)

### Tevimbra · Adults with locally advanced or metastatic non-small cell lung cancer after platinum-based chemotherapy, with prior targeted therapy also indicated for EGFR-mutated or ALK-positive disease · L3 · warning · Assessed population and treatment roles

**Population, comparator or finding**

Decision p. 2 heads both findings as against docetaxel although it restricts docetaxel to PD-L1-negative disease. Reasons pp. 7 and 9 confirm the restriction. Only the below-1% subgroup has a docetaxel comparison.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2025-01-01-D-1128-tevimbra.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-7262/2025-06-18_AM-RL-XII_Tislelizumab_D-1128_BAnz.pdf#page=2) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-11575/2025-06-18_AM-RL-XII_Tislelizumab_D-1128_TrG.pdf#page=7) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-11575/2025-06-18_AM-RL-XII_Tislelizumab_D-1128_TrG.pdf#page=9)

### Casgevy · Patients aged 12 years or older with severe sickle cell disease and recurrent vaso-occlusive crises who are eligible for haematopoietic stem cell transplantation and lack an HLA-compatible related donor · L3 · warning · Assessed population and treatment roles

**Donor wording differs by section**

Decision pp. 2 and 7 and reasons p. 4 use HLA-compatible in the authorised indication and HLA-identical in the rated patient group. The two fields follow their respective source wording.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2025-01-15-D-1146-casgevy.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-7306/2025-07-03_AM-RL-XII_Exagamglogen-autotemcel_D-1146_BAnz.pdf#page=2) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7306/2025-07-03_AM-RL-XII_Exagamglogen-autotemcel_D-1146_BAnz.pdf#page=7) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-11643/2025-07-03_AM-RL-XII_Exagamglogen-autotemcel_D-1146_TrG.pdf#page=4)

### Prevymis · CMV-seropositive recipients aged 0 to under 18 years weighing at least 5 kg who need prophylaxis against cytomegalovirus (CMV) reactivation and disease after allogeneic haematopoietic stem cell transplantation · L3 · warning · Assessed population and treatment roles

**Population, comparator or finding**

Decision p. 2 and reasons p. 6 specify at least 5 kg. The summary on reasons p. 9 says 15 kg. The population follows the final decision.

Use the formal decision for the rated population and comparator. Keep the trial allocation, authorised wording and other contexts distinct.

[JSON](../data/DE/assessments/DE-GBA-2025-05-15-D-1184-prevymis.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-7516/2025-11-06_AM-RL-XII_Letermovir_D-1184_BAnz.pdf#page=2) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-12044/2025-11-06_AM-RL-XII_Letermovir_D-1184_TrG.pdf#page=6) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-12044/2025-11-06_AM-RL-XII_Letermovir_D-1184_TrG.pdf#page=9)

### Hympavzi · Adults and adolescents aged ≥12 years weighing ≥35 kg with haemophilia B and factor IX inhibitors who require routine prophylaxis of bleeding episodes. · L3 · warning · Haemophilia B severity

**Haemophilia B severity**

The written reasons refer to severe haemophilia B. The final decision has no separate severity threshold.

Keep both descriptions. The formal population remains the basis for analysis. The word “severe” stays in the explanatory note.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1334-hympavzi.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-8114/2026-11-19_AM-RL-XII_Marstacimab_D-1334.pdf#page=2) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-8114/2026-11-19_AM-RL-XII_Marstacimab_D-1334.pdf#page=3) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-13112/2026-11-19_AM-RL-XII_Marstacimab_D-1334_TrG.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-13112/2026-11-19_AM-RL-XII_Marstacimab_D-1334_TrG.pdf#page=8)

### Rhapsido · Adults with chronic spontaneous urticaria and an inadequate response to H1 antihistamines · L3 · warning · Urticaria severity

**Urticaria severity**

The reasons describe moderate to severe disease in the costing discussion. The decision’s indication and cost table cover adults who responded inadequately to H1 antihistamines.

Apply the published standard annual costs to the full assessed population. Keep the narrower wording as context.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1336-rhapsido.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-8117/2026-11-19_AM-RL-XII_Remibrutinib_D-1336.pdf#page=2) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8117/2026-11-19_AM-RL-XII_Remibrutinib_D-1336.pdf#page=4) · [Reasons p. 3](https://www.g-ba.de/downloads/40-268-13115/2026-11-19_AM-RL-XII_Remibrutinib_D-1336_TrG.pdf#page=3) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-13115/2026-11-19_AM-RL-XII_Remibrutinib_D-1336_TrG.pdf#page=8)

## Published costs

### Tevimbra · Adults with resectable non-small cell lung cancer at high risk of recurrence undergoing neoadjuvant and adjuvant treatment · L1 · audit · Name of assessed drug in the costing text

**Name of assessed drug in the costing text**

The calculation text calls nivolumab the assessed medicine. The decision identifies tislelizumab and lists nivolumab among the alternatives.

Use tislelizumab for the intervention and keep the comparator rows as printed.

[JSON](../data/DE/assessments/DE-GBA-2025-10-01-D-1251-tevimbra.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-7734/2026-03-19_AM-RL-XII_Tislelizumab_D-1251_BAnz.pdf#page=2) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7734/2026-03-19_AM-RL-XII_Tislelizumab_D-1251_BAnz.pdf#page=5) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-12453/2026-03-19_AM-RL-XII_Tislelizumab_D-1251_TrG.pdf#page=10) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-12453/2026-03-19_AM-RL-XII_Tislelizumab_D-1251_TrG.pdf#page=11)

### Tepezza · Adults with moderate to severe thyroid eye disease. · L3 · warning · Methylprednisolone monotherapy upper bounds

**Methylprednisolone monotherapy upper bounds**

First-line and second-line upper bounds differ (€463.33 and €463.40). The reasons report the same upper annual consumption, 12 × 250 mg plus 6 × 1,000 mg, in both groups.

Keep each group’s printed upper bound.

[JSON](../data/DE/assessments/DE-GBA-2026-03-01-D-1296-tepezza.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7969/2026-08-20_AM-RL-XII_Teprotumumab_D-1296_BAnz.pdf#page=8) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-7969/2026-08-20_AM-RL-XII_Teprotumumab_D-1296_BAnz.pdf#page=9) · [Reasons p. 19](https://www.g-ba.de/downloads/40-268-12874/2026-08-20_AM-RL-XII_Teprotumumab_D-1296_TrG.pdf#page=19) · [Reasons p. 20](https://www.g-ba.de/downloads/40-268-12874/2026-08-20_AM-RL-XII_Teprotumumab_D-1296_TrG.pdf#page=20)

### Mounjaro · Children and adolescents aged 10 to under 18 years with inadequate glycaemic control despite previous medication, diet and exercise. · L3 · warning · Upper bound with tirzepatide and metformin

**Upper bound with tirzepatide and metformin**

The human NPH, human premix and intensified human insulin regimens have the same €5,707.97 upper subtotal before metformin. With metformin the basal NPH row ends at €5,775.77 on p. 4 and the premix and intensified rows end at €5,775.78 on p. 5.

Keep all three upper bounds as printed.

[JSON](../data/DE/assessments/DE-GBA-2026-03-01-D-1301-mounjaro.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7971/2026-08-20_AM-RL-XII_Tirzepatid_D-1301_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-7971/2026-08-20_AM-RL-XII_Tirzepatid_D-1301_BAnz.pdf#page=5)

### Elucirem · Children from birth to under 2 years needing contrast-enhanced MRI to visualise blood–brain barrier disruption and/or vascular abnormalities in the indicated body regions. · L3 · warning · Contrast agent in footnote 3

**Contrast agent in footnote 3**

Reasons p. 9 links the gadopiclenol consumption row to footnote 3, which names gadoteridol. The decision p. 4 lists separate annual costs for the two agents and these are retained.

Retain the published decision figures without recalculation.

[JSON](../data/DE/assessments/DE-GBA-2026-03-01-D-1312-elucirem.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7966/2026-08-20_AM-RL-XII_Gadopiclenol_D-1312_BAnz.pdf#page=4) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-12871/2026-08-20_AM-RL-XII_Gadopiclenol_D-1312_TrG.pdf#page=9)

### Inluriyo · Adults with ER-positive, HER2-negative, locally advanced or metastatic breast cancer with an activating ESR1 mutation after disease progression on endocrine therapy. · L3 · warning · Tamoxifen omitted from the b2 costing table

**Tamoxifen omitted from the b2 costing table**

The b2 comparator list includes tamoxifen on decision p. 4 and the reasons report 365 × 20 mg per year on p. 41. The b2 cost table on decision p. 19 contains no tamoxifen amount.

Leave the b2 tamoxifen cost null. Other groups have separate figures.

[JSON](../data/DE/assessments/DE-GBA-2026-03-15-D-1313-inluriyo.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7993/2026-09-03_AM-RL-XII_Imlunestrant_D-1313_BAnz.pdf#page=4) · [Decision p. 19](https://www.g-ba.de/downloads/39-261-7993/2026-09-03_AM-RL-XII_Imlunestrant_D-1313_BAnz.pdf#page=19) · [Reasons p. 41](https://www.g-ba.de/downloads/40-268-12907/2026-09-03_AM-RL-XII_Imlunestrant_D-1313_TrG.pdf#page=41)

### Exdensur · People aged 12 or older with severe asthma and type 2 inflammation marked by elevated blood eosinophils, inadequately controlled despite high-dose inhaled corticosteroids and another maintenance drug. · L3 · warning · Inhaler costs differ between arms

**Inhaler costs differ between arms**

Decision pp. 5–6 lists different annual costs for mometasone furoate (€295.77 vs €311.22) and formoterol (€325.96–626.18 vs €313.09–626.18), despite identical consumption and pack prices across arms in the reasons pp. 14–16, 18. Both values are retained.

Retain the published decision figures without recalculation.

[JSON](../data/DE/assessments/DE-GBA-2026-04-01-D-1310-exdensur.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-8038/2026-10-01_AM-RL-XII_Depemokimab_D-1310_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-8038/2026-10-01_AM-RL-XII_Depemokimab_D-1310_BAnz.pdf#page=6) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-12990/2026-10-01_AM-RL-XII_Depemokimab_D-1310_TrG.pdf#page=14) · [Reasons p. 15](https://www.g-ba.de/downloads/40-268-12990/2026-10-01_AM-RL-XII_Depemokimab_D-1310_TrG.pdf#page=15) · [Reasons p. 16](https://www.g-ba.de/downloads/40-268-12990/2026-10-01_AM-RL-XII_Depemokimab_D-1310_TrG.pdf#page=16) · [Reasons p. 18](https://www.g-ba.de/downloads/40-268-12990/2026-10-01_AM-RL-XII_Depemokimab_D-1310_TrG.pdf#page=18)

### Exdensur · People aged 12 or older with severe asthma and type 2 inflammation marked by elevated blood eosinophils, inadequately controlled despite high-dose inhaled corticosteroids and another maintenance drug. · L3 · warning · Fluticasone and salmeterol strengths

**Fluticasone and salmeterol strengths**

Reasons p. 16 gives fluticasone/salmeterol 500/50 µg for consumption, while p. 18 gives 50/500 µg for pack pricing. Decision p. 6 supplies the annual amount as printed.

Retain the published decision figures without recalculation.

[JSON](../data/DE/assessments/DE-GBA-2026-04-01-D-1310-exdensur.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-8038/2026-10-01_AM-RL-XII_Depemokimab_D-1310_BAnz.pdf#page=6) · [Reasons p. 16](https://www.g-ba.de/downloads/40-268-12990/2026-10-01_AM-RL-XII_Depemokimab_D-1310_TrG.pdf#page=16) · [Reasons p. 18](https://www.g-ba.de/downloads/40-268-12990/2026-10-01_AM-RL-XII_Depemokimab_D-1310_TrG.pdf#page=18)

### Vyloy · Adults receiving first-line treatment for locally advanced inoperable or metastatic HER2-negative, CLDN18.2-positive adenocarcinoma of the stomach or gastro-oesophageal junction · L3 · warning · Platinum agent in preparation charges

**Platinum agent in preparation charges**

The oxaliplatin plus capecitabine comparator on p. 15 has a preparation row headed oxaliplatin plus capecitabine on p. 18 that names cisplatin.

Preserve the printed label and €1,740 fee separately from the drug total.

[JSON](../data/DE/assessments/DE-GBA-2026-05-15-D-1329-vyloy.json) · [Decision p. 15](https://www.g-ba.de/downloads/39-261-8092/2026-11-05_AM-RL-XII_Zolbetuximab_D-1329.pdf#page=15) · [Decision p. 18](https://www.g-ba.de/downloads/39-261-8092/2026-11-05_AM-RL-XII_Zolbetuximab_D-1329.pdf#page=18)

### Vyloy · Adults receiving first-line treatment for locally advanced inoperable or metastatic HER2-negative, CLDN18.2-positive adenocarcinoma of the stomach or gastro-oesophageal junction · L3 · warning · 5-FU preparation counts and charges

**5-FU preparation counts and charges**

At €100 per unit, p. 18 lists 87.0 with €1,870 twice. Page 19 lists 36.5 with €36,500 for epirubicin/cisplatin/5-FU and 8.7 with €8,700 for docetaxel/cisplatin/5-FU. The stated counts and totals do not reconcile.

Preserve the listed service charges separately without substituting calculated amounts.

[JSON](../data/DE/assessments/DE-GBA-2026-05-15-D-1329-vyloy.json) · [Decision p. 18](https://www.g-ba.de/downloads/39-261-8092/2026-11-05_AM-RL-XII_Zolbetuximab_D-1329.pdf#page=18) · [Decision p. 19](https://www.g-ba.de/downloads/39-261-8092/2026-11-05_AM-RL-XII_Zolbetuximab_D-1329.pdf#page=19)

### Vyloy · Adults receiving first-line treatment for locally advanced inoperable or metastatic HER2-negative, CLDN18.2-positive adenocarcinoma of the stomach or gastro-oesophageal junction · L3 · warning · Docetaxel comparator scope

**Docetaxel comparator scope**

The comparator list on p. 3 includes docetaxel plus cisplatin and 5-FU without the oesophageal adenocarcinoma restriction printed for that regimen in the cost and preparation tables.

Retain the qualification on the economic rows and keep the clinical comparator list separate.

[JSON](../data/DE/assessments/DE-GBA-2026-05-15-D-1329-vyloy.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-8092/2026-11-05_AM-RL-XII_Zolbetuximab_D-1329.pdf#page=3) · [Decision p. 17](https://www.g-ba.de/downloads/39-261-8092/2026-11-05_AM-RL-XII_Zolbetuximab_D-1329.pdf#page=17) · [Decision p. 19](https://www.g-ba.de/downloads/39-261-8092/2026-11-05_AM-RL-XII_Zolbetuximab_D-1329.pdf#page=19)

### Blincyto · Children aged ≥1 month with Ph-negative, CD19-positive B-cell precursor ALL that is refractory or has relapsed after at least two previous therapies or after allogeneic haematopoietic stem cell transplantation. · L3 · warning · Lauer-Taxe price date

**Lauer-Taxe price date**

The decision specifies 15 October 2026. The reasons specify 15 September 2026 for the principal drug prices.

Use the date printed with the decision totals and record both dates.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1325-blincyto.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-8124/2026-11-19_AM-RL-XII_Blinatumomab_D-1325.pdf#page=7) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-13123/2026-11-19_AM-RL-XII_Blinatumomab_D-1325_TrG.pdf#page=13) · [Reasons p. 29](https://www.g-ba.de/downloads/40-268-13123/2026-11-19_AM-RL-XII_Blinatumomab_D-1325_TrG.pdf#page=29)

### Blincyto · Children aged ≥1 month with Ph-negative, CD19-positive B-cell precursor ALL that is refractory or has relapsed after at least two previous therapies or after allogeneic haematopoietic stem cell transplantation. · L3 · warning · Additional services for tisagenlecleucel

**Additional services for tisagenlecleucel**

The decision lists €511.16–978.40 under tisagenlecleucel on p. 6 but states that additional services do not apply on p. 7. The reasons describe lymphodepletion and screening.

Preserve the specific service range separately and record the general statement.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1325-blincyto.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-8124/2026-11-19_AM-RL-XII_Blinatumomab_D-1325.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-8124/2026-11-19_AM-RL-XII_Blinatumomab_D-1325.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-8124/2026-11-19_AM-RL-XII_Blinatumomab_D-1325.pdf#page=7) · [Reasons p. 30](https://www.g-ba.de/downloads/40-268-13123/2026-11-19_AM-RL-XII_Blinatumomab_D-1325_TrG.pdf#page=30)

### Blincyto · Children aged ≥1 month with Ph-negative, CD19-positive B-cell precursor ALL that is refractory or has relapsed after at least two previous therapies or after allogeneic haematopoietic stem cell transplantation. · L3 · warning · Consolidation block label

**Consolidation block label**

The subtotal of €1,162.71–2,260.47 below the R2 items is labelled R1, as is the preceding €895.93–1,962.48 subtotal.

Keep the printed combination and overall protocol totals. Do not relabel either cell.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1325-blincyto.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-8124/2026-11-19_AM-RL-XII_Blinatumomab_D-1325.pdf#page=7)

### Blincyto · Adults with newly diagnosed Ph-negative, CD19-positive B-cell precursor ALL undergoing consolidation · L3 · warning · Intensive GMALL chemotherapy

**Intensive GMALL chemotherapy**

The seven stage totals exceed each published bound by €393.78. The etoposide line shows €787.56 while the reasons list two 500 mg vials at €196.89 each.

Retain the published comparator total for the consolidation phase of €20,670.81–€33,000.81. Keep the stated consumption separately.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1328-blincyto.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=9) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=10) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=17) · [Reasons p. 21](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=21) · [Reasons p. 26](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=26)

### Winlevi · Adolescents aged 12 to under 18 with facial acne vulgaris and adults with acne vulgaris · L3 · warning · Annual cream cost

**Annual cream cost**

The lower annual price corresponds to 12 packs of 60 g. The consumption table gives 365 × 2 g at the lower bound.

Retain €1,069.68 annually for adolescents and €1,069.68–€2,711.34 for adults. Each topical comparator remains patient-specific.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1335-winlevi.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8113/2026-11-19_AM-RL-XII_Clascoteron_D-1335.pdf#page=4) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-13111/2026-11-19_AM-RL-XII_Clascoteron_D-1335_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-13111/2026-11-19_AM-RL-XII_Clascoteron_D-1335_TrG.pdf#page=10)

### Rhapsido · Adults with chronic spontaneous urticaria and an inadequate response to H1 antihistamines · L3 · warning · Remibrutinib annual consumption

**Remibrutinib annual consumption**

The duration table lists 365 days. The consumption row lists 35 days, one 25 mg tablet per day, 50 mg daily and 730 tablets per year.

Retain €21,130.05 per year and the separate consumption and duration entries as printed.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1336-rhapsido.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8117/2026-11-19_AM-RL-XII_Remibrutinib_D-1336.pdf#page=4) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-13115/2026-11-19_AM-RL-XII_Remibrutinib_D-1336_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-13115/2026-11-19_AM-RL-XII_Remibrutinib_D-1336_TrG.pdf#page=9)

### Rhapsido · Adults with chronic spontaneous urticaria and an inadequate response to H1 antihistamines · L3 · warning · Levocetirizine pack price

**Levocetirizine pack price**

The printed net pack price of €16.32 does not reconcile with €21.98 less the displayed rebates of €1.10 and €3.89.

Use the published annual antihistamine range of €62.01–€690.73. The add-on is optional with remibrutinib and required with omalizumab.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1336-rhapsido.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8117/2026-11-19_AM-RL-XII_Remibrutinib_D-1336.pdf#page=4) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-13115/2026-11-19_AM-RL-XII_Remibrutinib_D-1336_TrG.pdf#page=10) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-13115/2026-11-19_AM-RL-XII_Remibrutinib_D-1336_TrG.pdf#page=11)

### Retsevmo · Children aged 2 to <12 years with advanced RET-mutant medullary thyroid carcinoma · L3 · warning · Cabozantinib cost inputs for ages 2 to under 5

**Cabozantinib cost inputs for ages 2 to under 5**

The stated body surface area at age four of 1.08 m² and the cost model assumption of 40 mg/m² do not reproduce the listed 30 mg upper bound.

Retain the G-BA annual cost of €56,600.43 and published consumption for this comparator only at ages 2 to under 5.

[JSON](../data/DE/assessments/DE-GBA-2026-06-15-D-1330-retsevmo.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8155/2026-12-03_AM-RL-XII_Selpercatinib_D-1330.pdf#page=4) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-13173/2026-12-03_AM-RL-XII_Selpercatinib_D-1330_TrG.pdf#page=11) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-13173/2026-12-03_AM-RL-XII_Selpercatinib_D-1330_TrG.pdf#page=12) · [Reasons p. 16](https://www.g-ba.de/downloads/40-268-13173/2026-12-03_AM-RL-XII_Selpercatinib_D-1330_TrG.pdf#page=16)

### Agamree · Patients aged 2 to <4 years with Duchenne muscular dystrophy · L3 · warning · Weight assumptions in annual costs

**Weight assumptions in annual costs**

The stated average weights of 15.3 and 17.6 kg at 6 mg/kg do not reproduce the 84–108 mg range in the consumption table.

Retain €27,023.34–€34,744.30 annually and the original age-specific consumption figures.

[JSON](../data/DE/assessments/DE-GBA-2026-06-15-D-1345-agamree.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-8157/2026-12-03_AM-RL-XII_Vamorolon_D-1345.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-13174/2026-12-03_AM-RL-XII_Vamorolon_D-1345_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-13174/2026-12-03_AM-RL-XII_Vamorolon_D-1345_TrG.pdf#page=10)

## Dates

### Dawnzera · Adults and adolescents aged 12 or older with recurrent hereditary angioedema attacks requiring routine prophylaxis. · L1 · audit · Date of decision being corrected

**Date of decision being corrected**

The procedural timeline in the amendment reasons p. 4 refers to a decision of 18 June 2026. The amendment p. 1 and its reasons p. 2 identify the assessment decision of 20 August 2026.

The original and amended decisions identify 20 August 2026 as the decision date. Do not use the other date in the amendment timetable.

[JSON](../data/DE/assessments/DE-GBA-2026-03-01-D-1284-dawnzera.json) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-7964/2026-08-20_AM-RL-XII_Donidalorsen_D-1284_BAnz.pdf#page=11) · [Amendment p. 1](https://www.g-ba.de/downloads/39-261-8084/2026-10-27_AM-RL-XII_Donidalorsen_D-1284_Therapiekosten_BAnz.pdf#page=1) · [Amendment p. 2](https://www.g-ba.de/downloads/39-261-8084/2026-10-27_AM-RL-XII_Donidalorsen_D-1284_Therapiekosten_BAnz.pdf#page=2) · [Amendment reasons p. 2](https://www.g-ba.de/downloads/40-268-13062/2026-10-27_AM-RL-XII_Donidalorsen_D-1284_Therapiekosten_TrG.pdf#page=2) · [Amendment reasons p. 4](https://www.g-ba.de/downloads/40-268-13062/2026-10-27_AM-RL-XII_Donidalorsen_D-1284_Therapiekosten_TrG.pdf#page=4)

### Tepezza · Adults with moderate to severe thyroid eye disease. · L3 · warning · Authorisation date follows procedure start

**Authorisation date follows procedure start**

The decision labels the authorisation 2026-06-19. The reasons describe an earlier dossier submission and give the market entry date as 2026-03-01.

Preserve the decision date, authorisation wording and market-entry date separately. Do not infer the date of first EU authorisation.

[JSON](../data/DE/assessments/DE-GBA-2026-03-01-D-1296-tepezza.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-7969/2026-08-20_AM-RL-XII_Teprotumumab_D-1296_BAnz.pdf#page=2) · [Reasons p. 2](https://www.g-ba.de/downloads/40-268-12874/2026-08-20_AM-RL-XII_Teprotumumab_D-1296_TrG.pdf#page=2)

### Blenrep · Adults with relapsed or refractory multiple myeloma after at least one previous treatment including lenalidomide. · L3 · warning · Authorisation date follows procedure start

**Authorisation date follows procedure start**

The decision labels the authorisation 2026-07-23. The reasons describe an earlier dossier submission and give the market entry date as 2026-04-01.

Retain the date printed on the decision. The authorisation and market-entry dates describe different events and cannot be used interchangeably.

[JSON](../data/DE/assessments/DE-GBA-2026-04-01-D-1244-blenrep.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-8042/2026-10-01_AM-RL-XII_Belantamab-Mafodotin_D-1244_BAnz.pdf#page=2) · [Reasons p. 2](https://www.g-ba.de/downloads/40-268-12994/2026-10-01_AM-RL-XII_Belantamab-Mafodotin_D-1244_TrG.pdf#page=2)

### Myqorzo · Adults with symptomatic obstructive hypertrophic cardiomyopathy in NYHA class II or III. · L1 · audit · Different price bases for the medicine and additional service

**Different price bases for the medicine and additional service**

Drug prices use 15 September 2026. The additional-service section specifies 15 September 2025 and Q3 2025 EBM.

Preserve both bases separately. Different components may use different dates.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1321-myqorzo.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-8111/2026-11-19_AM-RL-XII_Aficamten_D-1321.pdf#page=8) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-13109/2026-11-19_AM-RL-XII_Aficamten_D-1321_TrG.pdf#page=10) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-13109/2026-11-19_AM-RL-XII_Aficamten_D-1321_TrG.pdf#page=12) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-13109/2026-11-19_AM-RL-XII_Aficamten_D-1321_TrG.pdf#page=13)

### Besponsa · Children aged ≥1 year with CD22-positive B-cell precursor ALL in first relapse after allogeneic transplantation, very high-risk first relapse, second or later relapse, or refractory disease. All relevant BCR-ABL-directed options should have been exhausted in Ph-positive disease. · L1 · audit · Date of benefit decision

**Date of benefit decision**

The indication heading in the reasons on p. 4 cites 6 October 2026. The cover and decision give 19 November 2026.

Use the final decision date.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1323-besponsa.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-8119/2026-11-19_AM-RL-XII_Inotuzumab-ozogamicin_D-1323.pdf#page=2) · [Reasons p. 1](https://www.g-ba.de/downloads/40-268-13117/2026-11-19_AM-RL-XII_Inotuzumab-ozogamicin_D-1323_TrG.pdf#page=1) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-13117/2026-11-19_AM-RL-XII_Inotuzumab-ozogamicin_D-1323_TrG.pdf#page=4)

### Namuscla · Children aged 6–11 years weighing ≥20 kg and adolescents aged 12–17 years with non-dystrophic myotonia · L1 · audit · Assessment publication date

**Assessment publication date**

The decision footnote gives 2 November 2026. The written reasons and public procedure page give 15 September 2026. The final decision date is 3 December 2026 in both sources.

Original G-BA assessment, publication date on the cover. Confirmed date 2026-09-15.

[JSON](../data/DE/assessments/DE-GBA-2026-06-15-D-1322-namuscla.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-8156/2026-12-03_AM-RL-XII_Mexiletin_D-1322.pdf#page=3) · [Reasons p. 3](https://www.g-ba.de/downloads/40-268-13175/2026-12-03_AM-RL-XII_Mexiletin_D-1322_TrG.pdf#page=3) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-13175/2026-12-03_AM-RL-XII_Mexiletin_D-1322_TrG.pdf#page=11) · [Confirmation](https://www.g-ba.de/downloads/92-975-9977/2026-09-15_Nutzenbewertung-GBA_Mexiletin_D-1322.pdf#page=1)

### Agamree · Patients aged 2 to <4 years with Duchenne muscular dystrophy · L1 · audit · Hearing date

**Hearing date**

The narrative gives 26 October 2026 and the timetable gives 27 October. The final decision date is unaffected.

G-BA stenographic transcript, date of the oral hearing on the cover. Confirmed date 2026-10-26.

[JSON](../data/DE/assessments/DE-GBA-2026-06-15-D-1345-agamree.json) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-13174/2026-12-03_AM-RL-XII_Vamorolon_D-1345_TrG.pdf#page=11) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-13174/2026-12-03_AM-RL-XII_Vamorolon_D-1345_TrG.pdf#page=12) · [Confirmation](https://www.g-ba.de/downloads/91-1031-1366/2026-10-26_Wortprotokoll_Vamorolon_D-1345.pdf#page=1)

## Amended results

### Vazkepa · Statin-treated adults with triglycerides ≥150 mg/dL at high cardiovascular risk due to established cardiovascular disease or diabetes with at least one further cardiovascular risk factor · L2 · applied amendment · REDUCE-IT placebo adverse event correction

**G-BA corrected REDUCE-IT morbidity and harms**

Total adverse events in the placebo arm changed from 3,343 of 4,089 to 3,326 of 4,090.

Use the corrected values and retain the original source extracts.

[JSON](../data/DE/assessments/DE-GBA-2021-09-01-D-726-vazkepa.json) · [Amendment 1 p. 1](https://www.g-ba.de/downloads/39-261-5420/2022-05-05_AM-RL-XII_Icosapent-Ethyl_D-726_BAnz.pdf#page=1) · [Amendment 1 p. 2](https://www.g-ba.de/downloads/39-261-5420/2022-05-05_AM-RL-XII_Icosapent-Ethyl_D-726_BAnz.pdf#page=2) · [Amendment 1 reasons p. 2](https://www.g-ba.de/downloads/40-268-8496/2022-05-05_AM-RL-XII_Icosapent-Ethyl_D-726_TrG.pdf#page=2) · [Amendment 1 reasons p. 3](https://www.g-ba.de/downloads/40-268-8496/2022-05-05_AM-RL-XII_Icosapent-Ethyl_D-726_TrG.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5286/2022-02-17_AM-RL-XII_Icosapent-Ethyl_D-726_BAnz.pdf#page=4)

## Decision date

### Atectura Breezhaler · Adults and adolescents aged at least 12 with asthma inadequately controlled on inhaled corticosteroids and inhaled short-acting beta₂ agonists · L1 · audit · Signed decision date and register entry

**Procedure date checked against decision**

Register date absent and signed decision dated 2020-09-03.

Use the signed decision date for annual batching. Retain the register entry for traceability.

[JSON](../data/DE/assessments/DE-GBA-2020-07-01-D-547-atectura-breezhaler.json) · [Decision p. 1](https://www.g-ba.de/downloads/39-261-4448/2020-09-03_AM-RL-IX-XII_Kombinationen-Glucocorticoide_G1S3_BAnz.pdf#page=1)

### Enerzair Breezhaler · Adults with uncontrolled asthma despite maintenance LABA and high-dose inhaled corticosteroid and at least one exacerbation in the preceding year · L1 · audit · Signed decision date and register entry

**Procedure date checked against decision**

Register date 04.02.2020 and signed decision dated 2021-02-04.

Use the signed decision date for annual batching. Retain the register entry for traceability.

[JSON](../data/DE/assessments/DE-GBA-2020-08-15-D-571-enerzair-breezhaler.json) · [Decision p. 1](https://www.g-ba.de/downloads/39-261-4694/2021-02-04_AM-RL-XII_Indacaterol-Glycopyrronium-Mometason_D-571_BAnz.pdf#page=1)

### Vazkepa · Statin-treated adults with triglycerides ≥150 mg/dL at high cardiovascular risk due to established cardiovascular disease or diabetes with at least one further cardiovascular risk factor · L1 · audit · Signed decision date and register entry

**Procedure date checked against decision**

The register lists the later amendment of 5 May 2022. The initial decision dates from 17 February 2022.

Use the signed decision date for annual batching. Retain the register entry for traceability.

[JSON](../data/DE/assessments/DE-GBA-2021-09-01-D-726-vazkepa.json) · [Decision p. 1](https://www.g-ba.de/downloads/39-261-5286/2022-02-17_AM-RL-XII_Icosapent-Ethyl_D-726_BAnz.pdf#page=1) · [Amendment 1 p. 1](https://www.g-ba.de/downloads/39-261-5420/2022-05-05_AM-RL-XII_Icosapent-Ethyl_D-726_BAnz.pdf#page=1)

### Ninlaro · Adults with multiple myeloma after at least one previous treatment · L1 · audit · Signed decision date and register entry

**Procedure date checked against decision**

Register date 21.04.2021 and signed decision dated 2022-04-21.

Use the signed decision date for annual batching. Retain the register entry for traceability.

[JSON](../data/DE/assessments/DE-GBA-2021-11-01-D-753-ninlaro.json) · [Decision p. 1](https://www.g-ba.de/downloads/39-261-5385/2022-04-21_AM-RL-XII_Ixazomib_D-753_BAnz.pdf#page=1)

### Tezspire · Adults and adolescents aged ≥12 years with severe asthma uncontrolled despite high-dose inhaled corticosteroids plus another maintenance drug · L1 · audit · Signed decision date

**Procedure date checked against decision**

Register date 23.05.2023 and signed decision dated 2023-05-12.

Use the signed decision date for annual batching. Retain the register entry for traceability.

[JSON](../data/DE/assessments/DE-GBA-2022-11-15-D-882-tezspire.json) · [Decision p. 1](https://www.g-ba.de/downloads/39-261-6006/2023-05-12_AM-RL-XII_Tezepelumab_D-882_BAnz.pdf#page=1)

## Economic

### Zerbaxa · Patients under 18 with complicated intra-abdominal infection, acute pyelonephritis or complicated urinary tract infection · L3 · warning · Cost table or consumption basis

**Reversed group labels in the costing schedule**

Decision pp. 3–6 and Reasons p. 4 identify group b as acute pyelonephritis and c as complicated urinary tract infection. Reasons pp. 8–9 reverse these labels for costing. Keep the decision order and prices. Both use 7–14 days.

Keep G-BA headline amounts, units and printed consumption. Consult the corresponding source row before reuse. Do not infer a replacement quantity, total or eligibility restriction.

[JSON](../data/DE/assessments/DE-GBA-2022-08-15-D-851-zerbaxa.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5862/2023-02-02_AM-RL-XII_Ceftolozan-Tazobactam_D-851_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5862/2023-02-02_AM-RL-XII_Ceftolozan-Tazobactam_D-851_BAnz.pdf#page=4) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5862/2023-02-02_AM-RL-XII_Ceftolozan-Tazobactam_D-851_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5862/2023-02-02_AM-RL-XII_Ceftolozan-Tazobactam_D-851_BAnz.pdf#page=6) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-9245/2023-02-02_AM-RL-XII_Ceftolozan-Tazobactam_D-851_TrG.pdf#page=4) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9245/2023-02-02_AM-RL-XII_Ceftolozan-Tazobactam_D-851_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9245/2023-02-02_AM-RL-XII_Ceftolozan-Tazobactam_D-851_TrG.pdf#page=9)

### Xydalba · Adults and children aged at least 3 months with acute bacterial skin and skin structure infections · L3 · warning · Cost table or consumption basis

**Cost scope or consumption**

Reasons p. 9 shows both 171 mg and 173.3 mg in the infant consumption row. Retain the reported cost and refer to the original table for the conflicting quantities.

Keep G-BA headline amounts, units and printed consumption. Consult the corresponding source row before reuse. Do not infer a replacement quantity, total or eligibility restriction.

[JSON](../data/DE/assessments/DE-GBA-2023-08-01-D-971-xydalba.json) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-10201/2024-02-01_AM-RL-XII_Dalbavancin_D-971_TrG.pdf#page=9)

### Kaftrio · Children aged 2–5 years with cystic fibrosis and one CFTR F508del allele and a second CFTR variant other than a minimal-function, gating (including R117H) or residual-function mutation, or an unknown second variant · L3 · warning · Cost table or consumption basis

**Cost scope or consumption**

Decision pp. 2–3 assess ages 2–5. Decision p. 4 gives a cost heading of 2 to ≤6 years. Keep ages 2–5 for eligibility and retain the cost heading separately.

Keep G-BA headline amounts, units and printed consumption. Consult the corresponding source row before reuse. Do not infer a replacement quantity, total or eligibility restriction.

[JSON](../data/DE/assessments/DE-GBA-2023-12-01-D-1021-kaftrio.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-6613/2024-05-16_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-1021_BAnz.pdf#page=2) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6613/2024-05-16_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-1021_BAnz.pdf#page=3) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-6613/2024-05-16_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-1021_BAnz.pdf#page=4)

## Official action

### Tavneos · Adults with severe active granulomatosis with polyangiitis (GPA) or microscopic polyangiitis (MPA) · L2 · applied amendment · Withdrawal of the Tavneos finding

**Withdrawal of the Tavneos finding**

The G-BA revoked the 5 March 2026 assessment of avacopan with effect from 17 September 2026.

Preserve the decision for the historical record and exclude it from any current assessment.

[JSON](../data/DE/assessments/DE-GBA-2025-09-15-D-1232-tavneos.json) · [Decision p. 1](https://www.g-ba.de/downloads/39-261-7719/2026-03-05_AM-RL-XII_Avacopan_D-1232_BAnz.pdf#page=1) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-7719/2026-03-05_AM-RL-XII_Avacopan_D-1232_BAnz.pdf#page=2) · [Amendment 1 p. 1](https://www.g-ba.de/downloads/39-261-8021/2026-09-17_AM-RL-XII_Avacopan_D-1232_Aufhebung_BAnz.pdf#page=1)

### Enhertu · Adults with advanced HER2-positive gastric or gastro-oesophageal junction adenocarcinoma after trastuzumab-based first-line treatment · L2 · applied amendment · Enhertu ancillary services

**Enhertu ancillary services**

The amended table replaces the €259.00 entry for additional statutory services with €580.52 for the combination and adds €775.51 under monotherapies.

Retain the amended service rows separately from drug costs.

[JSON](../data/DE/assessments/DE-GBA-2025-10-01-D-1257-enhertu.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7732/2026-03-19_AM-RL-XII_Trastuzumab-deruxtecan_D-1257_BAnz.pdf#page=7) · [Amendment 1 p. 2](https://www.g-ba.de/downloads/39-261-7817/2026-05-12_AM-RL-XII_Trastuzumab-deruxtecan_D-1257_BAnz.pdf#page=2)

### Imaavy · Patients aged at least 12 years with AChR or MuSK antibody-positive generalised myasthenia gravis eligible for treatment in addition to standard therapy · L2 · applied amendment · Imaavy comparator costs

**Imaavy comparator costs**

The 25 August amendment replaces the tables for groups a and c. The eculizumab range changes from €480,305.71–€640,407.62 to €505,338.29–€673,784.38.

Apply the revised eculizumab range only in groups a and c and retain the original amounts in superseded rows.

[JSON](../data/DE/assessments/DE-GBA-2026-01-01-D-1282-imaavy.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7869/2026-06-18_AM-RL-XII_Nipocalimab_D-1282_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7869/2026-06-18_AM-RL-XII_Nipocalimab_D-1282_BAnz.pdf#page=8) · [Amendment 1 p. 1](https://www.g-ba.de/downloads/39-261-7986/2026-08-25_AM-RL-XII_Nipocalimab_D-1282_Therapiekosten_BAnz.pdf#page=1) · [Amendment 1 p. 2](https://www.g-ba.de/downloads/39-261-7986/2026-08-25_AM-RL-XII_Nipocalimab_D-1282_Therapiekosten_BAnz.pdf#page=2)

### Loqtorzi · Adults with recurrent disease unsuitable for surgery or radiotherapy, or metastatic disease, receiving first-line treatment · L2 · applied amendment · Loqtorzi validity period

**Loqtorzi validity period**

The 19 November amendment removes the 15 January 2027 expiry in the 2 July decision for nasopharyngeal carcinoma.

Use the revised validity period for this indication only. Preserve the original clinical finding.

[JSON](../data/DE/assessments/DE-GBA-2026-01-15-D-1272-loqtorzi.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7903/2026-07-02_AM-RL-XII_Toripalimab_D-1272_BAnz.pdf#page=6) · [Amendment p. 1](https://www.g-ba.de/downloads/39-261-8118/2026-11-19_AM-RL-XII_Toripalimab_D-1272.pdf#page=1) · [Amendment p. 2](https://www.g-ba.de/downloads/39-261-8118/2026-11-19_AM-RL-XII_Toripalimab_D-1272.pdf#page=2)

### Dawnzera · Adults and adolescents aged 12 or older with recurrent hereditary angioedema attacks requiring routine prophylaxis. · L2 · applied amendment · Dawnzera annual treatment costs

**Dawnzera annual treatment costs**

The replacement table gives one annual range of €143,407.02–€286,814.04. The earlier table had a €179,258.78 lower bound for the first year.

Use the replacement table effective 29 October 2026 for every comparator presentation. Keep comparator costs separate.

[JSON](../data/DE/assessments/DE-GBA-2026-03-01-D-1284-dawnzera.json) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-7964/2026-08-20_AM-RL-XII_Donidalorsen_D-1284_BAnz.pdf#page=11) · [Amendment p. 1](https://www.g-ba.de/downloads/39-261-8084/2026-10-27_AM-RL-XII_Donidalorsen_D-1284_Therapiekosten_BAnz.pdf#page=1) · [Amendment p. 2](https://www.g-ba.de/downloads/39-261-8084/2026-10-27_AM-RL-XII_Donidalorsen_D-1284_Therapiekosten_BAnz.pdf#page=2)

## Price dates

### Lynparza · Adults with HER2-negative locally advanced or metastatic breast cancer and a germline BRCA1/2 mutation, previously treated with an anthracycline and a taxane in the neoadjuvant, adjuvant or metastatic setting or unsuitable for them. Hormone receptor-positive disease must have progressed during or after endocrine therapy unless endocrine treatment was unsuitable. · L3 · warning · Pricing basis

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

Decision p. 7 gives 2019-12-15. Reasons p. 11 gives 2019-11-15. Reasons p. 15 gives 2019-12-15. Check the price date for each item.

Retain the published totals and component-specific dates. Do not infer a single date across items or reprice the assessment.

[JSON](../data/DE/assessments/DE-GBA-2019-07-15-D-459-lynparza.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-4134/2020-01-16_AM-RL-XII_Olaparib_D-459_BAnz.pdf#page=7) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-6287/2020-01-16_AM-RL-XII_Olaparib_D-459-TrG.pdf#page=11) · [Reasons p. 15](https://www.g-ba.de/downloads/40-268-6287/2020-01-16_AM-RL-XII_Olaparib_D-459-TrG.pdf#page=15)

### Tecentriq · Adults with metastatic non-squamous non-small cell lung cancer, requiring prior appropriate targeted therapy in EGFR-mutated or ALK-positive disease · L3 · warning · Pricing basis

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the published totals and component-specific dates. Do not infer a single date across items or reprice the assessment.

[JSON](../data/DE/assessments/DE-GBA-2019-10-01-D-473-tecentriq.json) · [Amendment 1 p. 2](https://www.g-ba.de/downloads/39-261-4320/2020-06-04_AM-RL-XII_Atezolizumab_D-473_BAnz.pdf#page=2) · [Amendment 1 p. 5](https://www.g-ba.de/downloads/39-261-4320/2020-06-04_AM-RL-XII_Atezolizumab_D-473_BAnz.pdf#page=5) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-6477/2020-04-02_AM-RL-XII_Atezolizumab_nAWG_D-473_TrG.pdf#page=12) · [Reasons p. 18](https://www.g-ba.de/downloads/40-268-6477/2020-04-02_AM-RL-XII_Atezolizumab_nAWG_D-473_TrG.pdf#page=18)

### Braftovi · Adults with BRAF V600E-mutant metastatic colorectal cancer after at least one systemic treatment · L3 · warning · Pricing basis

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

Decision p. 11 gives 2020-12-01. Reasons p. 13 gives 2020-11-01. Reasons p. 22 gives 2020-12-01. Check the price date for each item.

Retain the published totals and component-specific dates. Do not infer a single date across items or reprice the assessment.

[JSON](../data/DE/assessments/DE-GBA-2020-07-01-D-551-braftovi.json) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-4609/2020-12-17_AM-RL-XII_Encorafenib_D-551_BAnz.pdf#page=11) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-7149/2020-12-17_AM-RL-XII_Encorafenib_D-551_TrG.pdf#page=13) · [Reasons p. 22](https://www.g-ba.de/downloads/40-268-7149/2020-12-17_AM-RL-XII_Encorafenib_D-551_TrG.pdf#page=22)

### Reblozyl · Adults with transfusion-dependent anaemia from very low-, low- or intermediate-risk myelodysplastic syndromes with ring sideroblasts and unsatisfactory response or ineligibility for erythropoietin-based therapy · L3 · warning · Pricing basis

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

Decision p. 11 gives 2021-01-01. Reasons p. 11 gives 2020-12-01. Reasons p. 13 gives 2021-01-01. Check the price date for each item.

Retain the published totals and component-specific dates. Do not infer a single date across items or reprice the assessment.

[JSON](../data/DE/assessments/DE-GBA-2020-08-01-D-561-reblozyl.json) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-4666/2021-01-21_AM-RL-XII_Luspatercept_MDS_D-561_BAnz.pdf#page=11) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-7239/2021-01-21_AM-RL-XII_Luspatercept_MDS_D-561_TrG.pdf#page=11) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-7239/2021-01-21_AM-RL-XII_Luspatercept_MDS_D-561_TrG.pdf#page=13)

### Kanuma · People with lysosomal acid lipase deficiency · L3 · warning · Pricing basis

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

Decision p. 16 gives 2021-04-15. Decision p. 17 gives 2021-05-15. Reasons p. 17 gives 2021-05-15. Reasons p. 18 gives 2021-05-15. Check the price date for each item.

Retain the published totals and component-specific dates. Do not infer a single date across items or reprice the assessment.

[JSON](../data/DE/assessments/DE-GBA-2020-12-01-D-606-kanuma.json) · [Decision p. 16](https://www.g-ba.de/downloads/39-261-4860/2021-06-03_AM-RL-XII_Sebelipase-alfa_D-606_BAnz.pdf#page=16) · [Decision p. 17](https://www.g-ba.de/downloads/39-261-4860/2021-06-03_AM-RL-XII_Sebelipase-alfa_D-606_BAnz.pdf#page=17) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-7570/2021-06-03_AM-RL-XII_Sebelipase-alfa_D-606_TrG.pdf#page=17) · [Reasons p. 18](https://www.g-ba.de/downloads/40-268-7570/2021-06-03_AM-RL-XII_Sebelipase-alfa_D-606_TrG.pdf#page=18)

### Oxlumo · Children, adolescents and adults with primary hyperoxaluria type 1 · L3 · warning · Pricing basis

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

Decision p. 10 gives 2021-06-01. Reasons p. 15 gives 2021-05-01. Reasons p. 17 gives 2021-05-01. Check the price date for each item.

Retain the published totals and component-specific dates. Do not infer a single date across items or reprice the assessment.

[JSON](../data/DE/assessments/DE-GBA-2021-01-01-D-622-oxlumo.json) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-4910/2021-07-01_AM-RL-XII_Lumasiran_D-622_BAnz.pdf#page=10) · [Reasons p. 15](https://www.g-ba.de/downloads/40-268-7656/2021-07-01_AM-RL-XII_Lumasiran_D-622_TrG.pdf#page=15) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-7656/2021-07-01_AM-RL-XII_Lumasiran_D-622_TrG.pdf#page=17)

### Elzonris · Adults receiving first-line treatment for blastic plasmacytoid dendritic cell neoplasm · L3 · warning · Pricing basis

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

Decision p. 9 gives 2021-10-15. Reasons p. 11 gives 2021-11-15. Reasons p. 13 gives 2021-11-15. Check the price date for each item.

Retain the published totals and component-specific dates. Do not infer a single date across items or reprice the assessment.

[JSON](../data/DE/assessments/DE-GBA-2021-06-15-D-667-elzonris.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5157/2021-12-02_AM-RL-XII_Tagraxofusp_D-667_BAnz.pdf#page=9) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-8075/2021-12-02_AM-RL-XII_Tagraxofusp_D-667_TrG.pdf#page=11) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-8075/2021-12-02_AM-RL-XII_Tagraxofusp_D-667_TrG.pdf#page=13) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-8075/2021-12-02_AM-RL-XII_Tagraxofusp_D-667_TrG.pdf#page=13)

### Sunosi · Adults with excessive daytime sleepiness due to obstructive sleep apnoea inadequately controlled by primary therapy · L3 · warning · Pricing basis

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

Decision p. 4 gives 2022-03-01. Reasons p. 8 gives 2022-01-15. Reasons p. 10 gives 2022-03-01. Check the price date for each item.

Retain the published totals and component-specific dates. Do not infer a single date across items or reprice the assessment.

[JSON](../data/DE/assessments/DE-GBA-2021-10-01-D-739-sunosi.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5334/2022-03-18_AM-RL-XII_Solriamfetol_D-739_BAnz.pdf#page=4) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-8359/2022-03-18_AM-RL-XII_Solriamfetol_D-739_TrG.pdf#page=8) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-8359/2022-03-18_AM-RL-XII_Solriamfetol_D-739_TrG.pdf#page=10)

### Dupixent · Children aged 6–11 with severe asthma and type 2 inflammation evidenced by raised blood eosinophils and/or exhaled nitric oxide, uncontrolled despite medium- to high-dose inhaled corticosteroids and a further controller · L3 · warning · Pricing basis

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

Decision p. 4 gives 2022-09-15. Reasons p. 12 gives 2022-09-01. Reasons p. 17 gives 2022-09-01. Check the price date for each item.

Retain the published totals and component-specific dates. Do not infer a single date across items or reprice the assessment.

[JSON](../data/DE/assessments/DE-GBA-2022-04-15-D-804-dupixent.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5645/2022-10-06_AM-RL-XII_Dupilumab_D-804_BAnz.pdf#page=4) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-8871/2022-10-06_AM-RL-XII_Dupilumab_D-804_TrG.pdf#page=12) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-8871/2022-10-06_AM-RL-XII_Dupilumab_D-804_TrG.pdf#page=17)

### Recarbrio · Adults in the licensed infection groups · L3 · warning · Pricing basis

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

Decision p. 6 gives 2022-10-15. Reasons p. 7 gives 2022-09-15. Reasons p. 9 gives 2022-10-15. Check the price date for each item.

Retain the published totals and component-specific dates. Do not infer a single date across items or reprice the assessment.

[JSON](../data/DE/assessments/DE-GBA-2022-05-01-D-814-recarbrio.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5699/2022-11-03_AM-RL-XII_Imipenem-Cilastatin-Relebactam_D-814_BAnz.pdf#page=6) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5699/2022-11-03_AM-RL-XII_Imipenem-Cilastatin-Relebactam_D-814_BAnz.pdf#page=6) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-8970/2022-11-03_AM-RL-XII_Imipenem-Cilastatin-Relebactam_D-814_TrG.pdf#page=7) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-8970/2022-11-03_AM-RL-XII_Imipenem-Cilastatin-Relebactam_D-814_TrG.pdf#page=9)

### Kymriah · Adults with relapsed or refractory follicular lymphoma after at least two systemic treatments · L3 · warning · Pricing basis

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

Decision p. 9 gives 2022-11-01. Reasons p. 13 gives 2022-10-01. Reasons p. 14 gives 2022-11-01. Check the price date for each item.

Retain the published totals and component-specific dates. Do not infer a single date across items or reprice the assessment.

[JSON](../data/DE/assessments/DE-GBA-2022-06-01-D-831-kymriah.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-5751/2022-12-01_AM-RL-XII_Tisagenlecleucel_D-831_BAnz.pdf#page=9) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-9076/2022-12-01_AM-RL-XII_Tisagenlecleucel_D-831_TrG.pdf#page=13) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-9076/2022-12-01_AM-RL-XII_Tisagenlecleucel_D-831_TrG.pdf#page=14)

### Zokinvy · People aged ≥12 months with genetically confirmed Hutchinson-Gilford progeria syndrome or processing-deficient progeroid laminopathy associated with a heterozygous LMNA mutation with progerin-like protein accumulation or homozygous or compound heterozygous ZMPSTE24 mutations · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-870-zokinvy.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5949/2023-04-06_AM-RL-XII_Lonafarnib_D-870_BAnz.pdf#page=6) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-9409/2023-04-06_AM-RL-XII_Lonafarnib_D-870_TrG.pdf#page=11) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-9409/2023-04-06_AM-RL-XII_Lonafarnib_D-870_TrG.pdf#page=13)

### Evusheld · Adults and adolescents aged ≥12 years weighing ≥40 kg with COVID-19, no need for supplemental oxygen and a high risk of severe disease · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-881-evusheld.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-5973/2023-04-20_AM-RL-XII_Tixagevimab-Cilgavimab_D-881_BAnz.pdf#page=8) · [Reasons p. 16](https://www.g-ba.de/downloads/40-268-9441/2023-04-20_AM-RL-XII_Tixagevimab-Cilgavimab_D-881_TrG.pdf#page=16) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-9441/2023-04-20_AM-RL-XII_Tixagevimab-Cilgavimab_D-881_TrG.pdf#page=17)

### Triumeq · Children under 12 years with HIV-1 weighing at least 14 kg · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2023-03-01-D-907-triumeq.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-6128/2023-08-17_AM-RL-XII_Dolutegravir-Abacavir-Lamivudin_D-907_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6128/2023-08-17_AM-RL-XII_Dolutegravir-Abacavir-Lamivudin_D-907_BAnz.pdf#page=8) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-6128/2023-08-17_AM-RL-XII_Dolutegravir-Abacavir-Lamivudin_D-907_BAnz.pdf#page=8) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-9718/2023-08-17_AM-RL-XII_Dolutegravir-Abacavir-Lamivudin_D-907_TrG.pdf#page=11) · [Reasons p. 21](https://www.g-ba.de/downloads/40-268-9718/2023-08-17_AM-RL-XII_Dolutegravir-Abacavir-Lamivudin_D-907_TrG.pdf#page=21)

### Kerendia · Adults with stage 1 or 2 chronic kidney disease with albuminuria associated with type 2 diabetes · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2023-03-01-D-909-kerendia.json) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-6130/2023-08-17_AM-RL-XII_Finerenon_D-909_BAnz.pdf#page=11) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-9720/2023-08-17_AM-RL-XII_Finerenon_D-909_TrG.pdf#page=14) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-9720/2023-08-17_AM-RL-XII_Finerenon_D-909_TrG.pdf#page=17)

### Sotyktu · Adults with moderate to severe plaque psoriasis eligible for systemic therapy · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2023-04-15-D-934-sotyktu.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6208/2023-10-05_AM-RL-XII_Deucravacitinib_D-934_BAnz.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9832/2023-10-05_AM-RL-XII_Deucravacitinib_D-934_TrG.pdf#page=9) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-9832/2023-10-05_AM-RL-XII_Deucravacitinib_D-934_TrG.pdf#page=14)

### Vanflyta · Adults with newly diagnosed FLT3-ITD-positive acute myeloid leukaemia · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2024-02-01-D-1038-vanflyta.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-6758/2024-08-01_AM-RL-XII_Quizartinib_D-1038_BAnz.pdf#page=6) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-10708/2024-08-01_AM-RL-XII_Quizartinib_D-1038_TrG.pdf#page=12) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-10708/2024-08-01_AM-RL-XII_Quizartinib_D-1038_TrG.pdf#page=17)

### Tecentriq · Adults with advanced non-small cell lung cancer unsuitable for platinum chemotherapy, receiving first-line treatment · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2024-10-01-D-1112-tecentriq.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7117/2025-03-20_AM-RL-XII_Atezolizumab_D-1112_BAnz.pdf#page=7) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7117/2025-03-20_AM-RL-XII_Atezolizumab_D-1112_BAnz.pdf#page=8) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-11314/2025-03-20_AM-RL-XII_Atezolizumab_D-1112_TrG.pdf#page=14) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-11314/2025-03-20_AM-RL-XII_Atezolizumab_D-1112_TrG.pdf#page=17)

### Fasenra · Adults requiring add-on treatment for relapsing or refractory eosinophilic granulomatosis with polyangiitis · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2024-12-01-D-1120-fasenra.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7207/2025-05-15_AM-RL-XII-XIIa_Benralizumab_D-1120_BAnz.pdf#page=8) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7207/2025-05-15_AM-RL-XII-XIIa_Benralizumab_D-1120_BAnz.pdf#page=8) · [Reasons p. 16](https://www.g-ba.de/downloads/40-268-11486/2025-05-15_AM-RL-XII-XIIa_Benralizumab_D-1120_TrG.pdf#page=16) · [Reasons p. 20](https://www.g-ba.de/downloads/40-268-11486/2025-05-15_AM-RL-XII-XIIa_Benralizumab_D-1120_TrG.pdf#page=20)

### Yselty · Adult women of reproductive age needing symptom relief for endometriosis after medical or surgical treatment · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2024-12-15-D-1147-yselty.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-7239/2025-06-05_AM-RL-XII_Linzagolix_D-1147_BAnz.pdf#page=4) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-11536/2025-06-05_AM-RL-XII_Linzagolix_D-1147_TrG.pdf#page=9) · [Reasons p. 13](https://www.g-ba.de/downloads/40-268-11536/2025-06-05_AM-RL-XII_Linzagolix_D-1147_TrG.pdf#page=13)

### Palforzia · Children aged 1–3 years with confirmed peanut allergy · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2025-01-15-D-1132-palforzia.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7304/2025-07-03_AM-RL-XII_AR101_D-1132_BAnz.pdf#page=6) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-11641/2025-07-03_AM-RL-XII_AR101_D-1132_TrG.pdf#page=12) · [Reasons p. 15](https://www.g-ba.de/downloads/40-268-11641/2025-07-03_AM-RL-XII_AR101_D-1132_TrG.pdf#page=15)

### Pedmarqsi · Patients aged 1 month to under 18 years requiring prevention of cisplatin-induced ototoxicity during treatment for a localised, non-metastatic solid tumour · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2025-02-01-D-1154-pedmarqsi.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-7326/2025-07-17_AM-RL-XII_Natriumthiosulfat_D-1154_BAnz.pdf#page=8) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-11701/2025-07-17_AM-RL-XII_Natriumthiosulfat_D-1154_TrG.pdf#page=14) · [Reasons p. 16](https://www.g-ba.de/downloads/40-268-11701/2025-07-17_AM-RL-XII_Natriumthiosulfat_D-1154_TrG.pdf#page=16)

### Rybrevant · Adults with advanced non-small cell lung cancer and activating EGFR exon 20 insertion mutations receiving first-line therapy · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2025-02-01-D-1161-rybrevant.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7333/2025-07-17_AM-RL-XII_Amivantamab_D-1161_BAnz.pdf#page=6) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-11715/2025-07-17_AM-RL-XII_Amivantamab_D-1161_TrG.pdf#page=12) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-11715/2025-07-17_AM-RL-XII_Amivantamab_D-1161_TrG.pdf#page=17)

### Kevzara · Adults with polymyalgia rheumatica and inadequate response to glucocorticoids or relapse during glucocorticoid tapering · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2025-02-15-D-1141-kevzara.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-7386/2025-08-07_AM-RL-XII_Sarilumab_D-1141_BAnz.pdf#page=7) · [Reasons p. 16](https://www.g-ba.de/downloads/40-268-11804/2025-08-07_AM-RL-XII_Sarilumab_D-1141_TrG.pdf#page=16) · [Reasons p. 19](https://www.g-ba.de/downloads/40-268-11804/2025-08-07_AM-RL-XII_Sarilumab_D-1141_TrG.pdf#page=19)

### Ofev · Children and adolescents aged 6–17 years with clinically significant progressive fibrosing interstitial lung disease, excluding systemic sclerosis-associated disease · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2025-02-15-D-1156-ofev.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-7378/2025-08-07_AM-RL-XII_Nintedanib_D-1156_BAnz.pdf#page=6) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-11796/2025-08-07_AM-RL-XII_Nintedanib_D-1156_TrG.pdf#page=12) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-11796/2025-08-07_AM-RL-XII_Nintedanib_D-1156_TrG.pdf#page=14)

### Welireg · Adults with advanced clear cell renal cell carcinoma after at least two treatments including a PD-1 or PD-L1 inhibitor and at least two VEGF-directed therapies · L3 · warning · Price date by component

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The observed sets differ. Check the date for each medicine, population and service separately.

Retain the G-BA figures and separately cited medicine, service and fee schedule dates. Do not reprice or select a common date by assumption.

[JSON](../data/DE/assessments/DE-GBA-2025-04-01-D-1174-welireg.json) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-7440/2025-09-18_AM-RL-XII_Belzutifan_D-1174_BAnz.pdf#page=10) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-11901/2025-09-18_AM-RL-XII_Belzutifan_D-1174_TrG.pdf#page=14) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-11901/2025-09-18_AM-RL-XII_Belzutifan_D-1174_TrG.pdf#page=17)

### Opdivo · Adults with completely resected muscle-invasive urothelial carcinoma, tumour-cell PD-L1 ≥1% and a high recurrence risk who are ineligible for cisplatin or have already received neoadjuvant cisplatin chemotherapy · L1 · audit · Opdivo price dates by population

**The decision and reasoning each report Lauer-Taxe dates. The sets differ.**

The price date for the earlier population is 1 October 2022. The reassessed population has a separate price date of 1 April 2026.

The dates on pp. 16 and 18 relate to the earlier population. Group b on p. 19 uses 1 April 2026, consistent with the written reasons.

[JSON](../data/DE/assessments/DE-GBA-2025-12-15-D-1280-opdivo.json) · [Decision p. 18](https://www.g-ba.de/downloads/39-261-7849/2026-06-04_AM-RL-XII_Nivolumab_D-1280_BAnz.pdf#page=18) · [Decision p. 19](https://www.g-ba.de/downloads/39-261-7849/2026-06-04_AM-RL-XII_Nivolumab_D-1280_BAnz.pdf#page=19) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-12679/2026-06-04_AM-RL-XII_Nivolumab_D-1280_TrG.pdf#page=14) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-12679/2026-06-04_AM-RL-XII_Nivolumab_D-1280_TrG.pdf#page=17)

## Printed cost cell

### Keytruda · Adults with previously untreated advanced renal cell carcinoma · L3 · warning · Printed cost cell

**The combined initial and follow-up treatment range is printed in descending order.**

The combined initial and follow-up treatment range is printed in descending order.

Keep the printed G-BA figures. Check the original cell before using the range or total in a calculation.

[JSON](../data/DE/assessments/DE-GBA-2019-12-01-D-502-keytruda.json) · [Decision p. 11](https://www.g-ba.de/downloads/39-261-4289/2020-05-14_AM-RL-XII_Pembrolizumab-RCC_D-502_BAnz.pdf#page=11) · [Decision p. 13](https://www.g-ba.de/downloads/39-261-4289/2020-05-14_AM-RL-XII_Pembrolizumab-RCC_D-502_BAnz.pdf#page=13)

### Spravato · Adults with treatment-resistant major depression who have not responded to at least two different antidepressant regimens during the current moderate to severe episode · L3 · warning · Printed cost cell

**The Bupropion range is printed in descending order.**

The Bupropion range is printed in descending order.

Keep the printed G-BA figures. Check the original cell before using the range or total in a calculation.

[JSON](../data/DE/assessments/DE-GBA-2021-03-01-D-658-spravato.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-4982/2021-08-19_AM-RL-XII_Esketamin-TRD_D-658_BAnz.pdf#page=6)

### Empliciti · Adults with relapsed and refractory multiple myeloma after at least two therapies including lenalidomide and a proteasome inhibitor, with progression on the last therapy · L1 · audit · Currency display

**A published price cell has no explicit currency symbol for at least one amount.**

A published price cell has no explicit currency symbol for at least one amount.

Keep the published amount and the currency of its table. Preserve the symbol placement in the source.

[JSON](../data/DE/assessments/DE-GBA-2021-07-01-D-708-empliciti.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-5174/2021-12-16_AM-RL-XII_Elotuzumab_D-708_BAnz.pdf#page=8)

### Aubagio · Children aged 10 to <18 with relapsing-remitting multiple sclerosis who have either never received disease-modifying treatment or have received it and do not have highly active disease · L3 · warning · Printed cost cell

**The Teriflunomid range is printed in descending order.**

The Teriflunomid range is printed in descending order.

Keep the printed G-BA figures. Check the original cell before using the range or total in a calculation.

[JSON](../data/DE/assessments/DE-GBA-2021-08-01-D-700-aubagio.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5235/2022-01-20_AM-RL-XII_Teriflunomid_D-700_BAnz.pdf#page=4)

### Klisyri · Adults with non-hyperkeratotic, non-hypertrophic actinic keratosis (Olsen grade I) on the face or scalp · L1 · audit · Currency display

**A published price cell has no explicit currency symbol for at least one amount.**

A published price cell has no explicit currency symbol for at least one amount.

Keep the published amount and the currency of its table. Preserve the symbol placement in the source.

[JSON](../data/DE/assessments/DE-GBA-2021-09-01-D-722-klisyri.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5287/2022-02-17_AM-RL-XII_Tirbanibulin_D-722_BAnz.pdf#page=4)

### Xeljanz · Patients aged ≥2 years with active polyarticular juvenile idiopathic arthritis or juvenile psoriatic arthritis after inadequate DMARD response · L3 · warning · Printed cost cell

**The printed total contains the broken reference “Fehler! Textmarke nicht definiert.”.**

The printed total contains the broken reference “Fehler! Textmarke nicht definiert.”.

Keep the printed G-BA figures. Check the original cell before using the range or total in a calculation.

[JSON](../data/DE/assessments/DE-GBA-2021-09-15-D-729-xeljanz.json) · [Decision p. 8](https://www.g-ba.de/downloads/39-261-5315/2022-03-03_AM-RL-XII_Tofacitinib_D-729-BAnz.pdf#page=8)

### Skyrizi · Adults with active psoriatic arthritis and inadequate response or intolerance to at least one DMARD · L1 · audit · Currency display

**The euro symbol for Golimumab appears at the beginning of the next service row.**

The euro symbol for Golimumab appears at the beginning of the next service row.

Keep the published amount and the currency of its table. Preserve the symbol placement in the source.

[JSON](../data/DE/assessments/DE-GBA-2021-12-01-D-744-skyrizi.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5439/2022-05-19_AM-RL-XII_Risankizumab_D-744_BAnz.pdf#page=5) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5439/2022-05-19_AM-RL-XII_Risankizumab_D-744_BAnz.pdf#page=6)

### Tavneos · Adults with severe active granulomatosis with polyangiitis or microscopic polyangiitis · L1 · audit · Currency display

**A published price cell has no explicit currency symbol for at least one amount.**

A published price cell has no explicit currency symbol for at least one amount.

Keep the published amount and the currency of its table. Preserve the symbol placement in the source.

[JSON](../data/DE/assessments/DE-GBA-2022-02-15-D-778-tavneos.json) · [Amendment 1 p. 2](https://www.g-ba.de/downloads/39-261-5637/2022-09-27_AM-RL-XII_Avacopan_D-778_BAnz.pdf#page=2)

### Retsevmo · Adults receiving first-line therapy for advanced RET fusion-positive non-small cell lung cancer with tumour PD-L1 expression above or below the 50% threshold, including 50% in the higher group · L1 · audit · Currency display

**A published price cell has no explicit currency symbol for at least one amount.**

A published price cell has no explicit currency symbol for at least one amount.

Keep the published amount and the currency of its table. Preserve the symbol placement in the source.

[JSON](../data/DE/assessments/DE-GBA-2022-07-01-D-832-retsevmo.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-5770/2022-12-15_AM-RL-XII_Selpercatinib_D-832_BAnz.pdf#page=6)

### Tabrecta · Adults requiring systemic therapy for advanced non-small-cell lung cancer with MET exon 14 skipping after immunotherapy, platinum-based chemotherapy or both · L1 · audit · Currency symbol

**A published price cell has no explicit currency symbol for at least one amount.**

A published price cell has no explicit currency symbol for at least one amount.

Use the currency of the published table. Preserve the figure as printed.

[JSON](../data/DE/assessments/DE-GBA-2022-08-15-D-855-tabrecta.json) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-5860/2023-02-02_AM-RL-XII_Capmatinib_D-855_BAnz.pdf#page=10)

### Spravato · Adults with treatment-resistant major depression who have not responded to at least two different antidepressant treatments during the current moderate to severe episode · L1 · audit · Currency symbol

**A published price cell has no explicit currency symbol for at least one amount.**

A published price cell has no explicit currency symbol for at least one amount.

Use the currency of the published table. Preserve the figure as printed.

[JSON](../data/DE/assessments/DE-GBA-2023-03-15-D-930-spravato.json) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-6170/2023-09-21_AM-RL-XII_Esketamin_D-930_BAnz.pdf#page=10)

### Trulicity · Children and adolescents aged 10–17 with type 2 diabetes inadequately controlled despite diet, exercise and at least one glucose-lowering medicine · L1 · audit · Currency symbol

**A published price cell has no explicit currency symbol for at least one amount.**

A published price cell has no explicit currency symbol for at least one amount.

Use the currency of the published table. Preserve the figure as printed.

[JSON](../data/DE/assessments/DE-GBA-2023-04-01-D-918-trulicity.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-6172/2023-09-21_AM-RL-XII-XIIa_Dulaglutid_D-918_BAnz.pdf#page=5)

### Breyanzi · Adults with diffuse large B-cell lymphoma, high-grade B-cell lymphoma, primary mediastinal large B-cell lymphoma or grade 3B follicular lymphoma refractory to first-line treatment or relapsing within 12 months of its completion · L1 · audit · Currency symbol

**A published price cell has no explicit currency symbol for at least one amount.**

A published price cell has no explicit currency symbol for at least one amount.

Use the currency of the published table. Preserve the figure as printed.

[JSON](../data/DE/assessments/DE-GBA-2023-06-01-D-951-breyanzi.json) · [Decision p. 17](https://www.g-ba.de/downloads/39-261-6278/2023-11-16_AM-RL-XII_Lisocabtagen-maraleucel_D-951_BAnz.pdf#page=17)

## Scope wording

### Kalydeco · Infants aged 6 to <12 months with cystic fibrosis and a class III CFTR gating mutation of G551D, G1244E, G1349D, G178R, G551S, S1251N, S1255P, S549N or S549R · L1 · audit · Mutation spelling

**G551S and G5515 appear on the same page**

The marketing authorisation and assessment population say G551S. The scope paragraph prints G5515.

Retain the original scope wording and use G551S for the assessed population.

[JSON](../data/DE/assessments/DE-GBA-2019-12-15-D-500-kalydeco.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-4319/2020-06-04_AM-RL-XII_Ivacaftor_D-500_BAnz.pdf#page=2)

## Subgroup wording

### Dovato · Adults and adolescents aged at least 12 years weighing at least 40 kg with HIV-1 and no known or suspected resistance to integrase inhibitors or lamivudine · L3 · warning · Prior treatment in group c

**The summary switches the prior-treatment label for Dovato group c**

Written reasons p. 14 call the adolescents in c treatment-experienced in the closing sentence. The heading, reasons p. 12 and the decision classify them as treatment-naive.

Use the group c explanation on p. 12. Keep group d separate.

[JSON](../data/DE/assessments/DE-GBA-2019-08-01-D-465-dovato.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4157/2020-02-06_AM-RL-XII_Dolutegravir-Lamivudin_D-465_BAnz.pdf#page=3) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-6322/2020-02-06_AM-RL-XII_Dolutegravir-Lamivudin_D-465_TrG.pdf#page=12) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-6322/2020-02-06_AM-RL-XII_Dolutegravir-Lamivudin_D-465_TrG.pdf#page=14)

## Trial identifiers

### Besremi · Adults with polycythaemia vera without symptomatic splenomegaly · L1 · audit · Study spelling

**Check the study identifier in the cited passages**

CONTINUATION-PV | CONTINATION-PV

Keep the study label used in the assessment and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2019-09-15-D-475-besremi.json) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-6400/2020-03-05_AM-RL-XII_Ropeginterferon_D-475_TrG.pdf#page=5) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-6400/2020-03-05_AM-RL-XII_Ropeginterferon_D-475_TrG.pdf#page=7)

### Epidyolex · Patients aged two years and older with Lennox–Gastaut syndrome receiving clobazam · L3 · warning · Study identity

**Check the study identifier in the cited passages**

GWEP1414 | GWEP1423 | GWEP1424 | GWEP1332

Keep the study labels and their contexts. Do not infer that different numerical identifiers refer to one study.

[JSON](../data/DE/assessments/DE-GBA-2019-10-15-D-485-epidyolex.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-4246/2020-04-02_AM-RL-XII_Cannabidiol-Lennox-Gastaut_D-485_BAnz.pdf#page=2) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-6483/2020-04-02_AM-RL-XII_Cannabidiol-Lennox-Gastaut_D-485_TrG.pdf#page=4) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-6483/2020-04-02_AM-RL-XII_Cannabidiol-Lennox-Gastaut_D-485_TrG.pdf#page=4) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-6483/2020-04-02_AM-RL-XII_Cannabidiol-Lennox-Gastaut_D-485_TrG.pdf#page=7) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-6483/2020-04-02_AM-RL-XII_Cannabidiol-Lennox-Gastaut_D-485_TrG.pdf#page=7)

### Kisqali · Postmenopausal women with hormone receptor-positive, HER2-negative locally advanced or metastatic breast cancer receiving initial or subsequent endocrine therapy · L1 · audit · Study spelling

**Check the study identifier in the cited passages**

MONALEESA-3 | MONALEESAS-3

Keep the study label used in the assessment and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2020-03-01-D-518-kisqali.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4428/2020-08-20_AM-RL-XII_Ribociclib_D-518_BAnz.pdf#page=3) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-6812/2020-08-20_AM-RL-XII_Ribociclib_D-518-TrG.pdf#page=7) · [Reasons p. 14](https://www.g-ba.de/downloads/40-268-6812/2020-08-20_AM-RL-XII_Ribociclib_D-518-TrG.pdf#page=14)

### Imbruvica · Adults with previously untreated chronic lymphocytic leukaemia · L3 · warning · Study identity

**Check the study identifier in the cited passages**

ECOG-E1912 | ECOG-E12

Keep the study labels and their contexts. Do not infer that different numerical identifiers refer to one study.

[JSON](../data/DE/assessments/DE-GBA-2020-10-01-D-598-imbruvica.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-4771/2021-04-01_AM-RL-XII_Ibrutinib_D-598_BAnz.pdf#page=3) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-7422/2021-04-01_AM-RL-XII_Ibrutinib_D-598_TrG.pdf#page=6) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-7422/2021-04-01_AM-RL-XII_Ibrutinib_D-598_TrG.pdf#page=8)

### Calquence · Adults with chronic lymphocytic leukaemia after at least one previous therapy · L1 · audit · Study spelling

**Check the study identifier in the cited passages**

ASCEND | ASCNED

Keep the study label used in the assessment and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2020-12-01-D-594-calquence.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-4963/2021-08-05_AM-RL-XII_Acalabrutinib_D-594_BAnz.pdf#page=4) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-7739/2021-08-05_AM-RL-XII_Acalabrutinib_D-594_TrG.pdf#page=8) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-7739/2021-08-05_AM-RL-XII_Acalabrutinib_D-594_TrG.pdf#page=10)

### Veklury · Adults and adolescents aged ≥12 weighing at least 40 kg needing low-flow or high-flow oxygen or non-invasive ventilation · L1 · audit · Study spelling

**Check the study identifier in the cited passages**

ACTT-1 | ATCC-1

Keep the study label used in the assessment and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2021-04-01-D-665-veklury.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-5021/2021-09-16_AM-RL-XII_Remdesivir_D-665_BAnz.pdf#page=5) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-7846/2021-09-16_AM-RL-XII_Remdesivir_D-665_TrG.pdf#page=6) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-7846/2021-09-16_AM-RL-XII_Remdesivir_D-665_TrG.pdf#page=11)

### Bosulif · Adults with newly diagnosed Philadelphia chromosome-positive chronic myeloid leukaemia in chronic phase · L1 · audit · Study spelling

**Check the study identifier in the cited passages**

BFORE | BFRORE

Keep the study label used in the assessment and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2021-06-01-D-692-bosulif.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5130/2021-11-19_AM-RL-XII_Bosutinib_D-692_BAnz.pdf#page=3) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-8039/2021-11-19_AM-RL-XII_Bosutinib_D-692_TrG.pdf#page=5) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-8039/2021-11-19_AM-RL-XII_Bosutinib_D-692_TrG.pdf#page=6)

### Blincyto · Children aged 1 to <18 years receiving consolidation for high-risk first relapse of Philadelphia chromosome-negative, CD19-positive B-cell precursor acute lymphoblastic leukaemia · L3 · warning · Study identity

**Check the study identifier in the cited passages**

20120215 | 20210215

Keep the study labels and their contexts. Do not infer that different numerical identifiers refer to one study.

[JSON](../data/DE/assessments/DE-GBA-2021-08-01-D-703-blincyto.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5233/2022-01-20_AM-RL-XII_Blinatumomab_D-703_BAnz.pdf#page=4) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-8180/2022-01-20_AM-RL-XII_Blinatumomab_D-703_TrG.pdf#page=4) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-8180/2022-01-20_AM-RL-XII_Blinatumomab_D-703_TrG.pdf#page=7)

### Darzalex · Adults with newly diagnosed systemic light-chain (AL) amyloidosis · L1 · audit · Study spelling

**Check the study identifier in the cited passages**

ANDROMEDA | ANDORMEDA | ANDROEMDA

Keep the study label used in the assessment and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2021-08-01-D-715-darzalex.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5236/2022-01-20_AM-RL-XII_Daratumumab_D-715_BAnz.pdf#page=3) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-8183/2022-01-20_AM-RL-XII_Daratumumab_D-715_TrG.pdf#page=6) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-8183/2022-01-20_AM-RL-XII_Daratumumab_D-715_TrG.pdf#page=8) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-8183/2022-01-20_AM-RL-XII_Daratumumab_D-715_TrG.pdf#page=10)

### Verquvo · Adults with symptomatic chronic heart failure and reduced ejection fraction stabilised after recent decompensation requiring intravenous therapy · L1 · audit · Study spelling

**Check the study identifier in the cited passages**

VICTORIA | VICOTRIA

Keep the study label used in the assessment and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2021-09-15-D-724-verquvo.json) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-8323/2022-03-03_AM-RL-XII_Vericiguat_D-724_TrG.pdf#page=7) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5312/2022-03-03_AM-RL-XII_Vericiguat_D-724_BAnz.pdf#page=3)

### Kaftrio · Children aged 6–11 years with cystic fibrosis homozygous for CFTR F508del · L3 · warning · Study identity

**Check the study identifier in the cited passages**

VX18-445-106 | VX19-445-106

Keep the study labels and their contexts. Do not infer that different numerical identifiers refer to one study.

[JSON](../data/DE/assessments/DE-GBA-2022-02-15-D-774-kaftrio.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5566/2022-08-04_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-774_BAnz.pdf#page=3) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-8721/2022-08-04_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-774_TrG.pdf#page=6) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-8721/2022-08-04_AM-RL-XII_Ivacaftor-Tezacaftor-Elexacaftor_D-774_TrG.pdf#page=9)

### Kalydeco · Children aged 6–11 years with cystic fibrosis homozygous for CFTR F508del · L3 · warning · Study identity

**Check the study identifier in the cited passages**

VX18-445-106 | VX19-445-106

Keep the study labels and their contexts. Do not infer that different numerical identifiers refer to one study.

[JSON](../data/DE/assessments/DE-GBA-2022-02-15-D-794-kalydeco.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5567/2022-08-04_AM-RL-XII_Ivacaftor_D-794_BAnz.pdf#page=3) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-8722/2022-08-04_AM-RL-XII_Ivacaftor_D-794_TrG.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-8722/2022-08-04_AM-RL-XII_Ivacaftor_D-794_TrG.pdf#page=9)

### Lorviqua · Adults with advanced ALK-positive non-small cell lung cancer without prior ALK inhibitor treatment · L1 · audit · Study spelling

**Check the study identifier in the cited passages**

ALTA-1L | ALTLA- 1L

Keep the study label used in the assessment and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2022-03-01-D-792-lorviqua.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5607/2022-09-01_AM-RL-XII_Lorlatinib_D-792_BAnz.pdf#page=3) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-8786/2022-09-01_AM-RL-XII_Lorlatinib_D-792_TrG.pdf#page=7) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-8786/2022-09-01_AM-RL-XII_Lorlatinib_D-792_TrG.pdf#page=6)

### Verzenios · Adults with hormone receptor-positive, HER2-negative, node-positive early breast cancer at high risk of recurrence · L1 · audit · Study spelling

**Check the study identifier in the cited passages**

MONARCH-E | MORNACH-E

Keep the study label used in the assessment and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2022-05-01-D-811-verzenios.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-5662/2022-10-20_AM-RL-XII_Abemaciclib_D-811_BAnz.pdf#page=4) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-8899/2022-10-20_AM-RL-XII_Abemaciclib_D-811_TrG.pdf#page=7) · [Reasons p. 19](https://www.g-ba.de/downloads/40-268-8899/2022-10-20_AM-RL-XII_Abemaciclib_D-811_TrG.pdf#page=19)

### Delstrigo · Treatment-experienced adolescents aged 12 to under 18 years weighing at least 35 kg with HIV-1, no current or past evidence of resistance to NNRTIs, lamivudine or tenofovir and prior toxicity precluding regimens without tenofovir disoproxil · L1 · audit · Study spelling

**Check the study identifier in the cited passages**

IMPACT 2014 | IMPAACT 2014

Keep the study label used in the assessment and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2022-05-01-D-818-delstrigo.json) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-8904/2022-10-20_AM-RL-XII_Doravirin-Lamivudin-Tenofovirdisoproxil_D-818_TrG.pdf#page=6) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-8904/2022-10-20_AM-RL-XII_Doravirin-Lamivudin-Tenofovirdisoproxil_D-818_TrG.pdf#page=6)

### Pifeltro · Adolescents aged 12 to under 18 years weighing at least 35 kg with hiv-1 and no current or previous evidence of NNRTI resistance · L1 · audit · Study spelling

**Check the study identifier in the cited passages**

IMPACT 2014 | IMPAACT 2014

Keep the study label used in the assessment and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2022-05-01-D-819-pifeltro.json) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-8902/2022-10-20_AM-RL-XII_Doravirin_D-819_TrG.pdf#page=7) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-8902/2022-10-20_AM-RL-XII_Doravirin_D-819_TrG.pdf#page=7)

### Tecentriq · Adults with completely resected non-small-cell lung cancer at high risk of recurrence after platinum-based chemotherapy, PD-L1 expression on ≥50% of tumour cells, no EGFR mutation and no ALK-positive disease · L3 · warning · Study identification or design

**Check the study identifier in the cited passages**

IMpower010 | IMpower10

Retain the study description and the cited variants. Do not join studies on an inconsistent identifier alone.

[JSON](../data/DE/assessments/DE-GBA-2022-07-15-D-828-tecentriq.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5808/2023-01-05_AM-RL-XII_Atezolizumab_D-828_BAnz.pdf#page=3) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-9153/2023-01-05_AM-RL-XII_Atezolizumab_D-828_TrG.pdf#page=5) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-9153/2023-01-05_AM-RL-XII_Atezolizumab_D-828_TrG.pdf#page=7)

### Keytruda · Adults at increased risk of renal cell carcinoma recurrence after nephrectomy alone or nephrectomy and resection of metastases · L1 · audit · Study name spelling

**Check the study identifier in the cited passages**

KEYNOTE 564 | KEXNOTE 564

Use the corroborated study label and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2022-08-01-D-833-keytruda.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-5820/2023-01-19_AM-RL-XII_Pembrolizumab-Niere_D-833_BAnz.pdf#page=3) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-9196/2023-01-19_AM-RL-XII_Pembrolizumab-Niere_D-833_TrG.pdf#page=5) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-9196/2023-01-19_AM-RL-XII_Pembrolizumab-Niere_D-833_TrG.pdf#page=11)

### Zokinvy · People aged ≥12 months with genetically confirmed Hutchinson-Gilford progeria syndrome or processing-deficient progeroid laminopathy associated with a heterozygous LMNA mutation with progerin-like protein accumulation or homozygous or compound heterozygous ZMPSTE24 mutations · L3 · warning · Study identification or design

**Check the study identifier in the cited passages**

09-06-0298 | 09-06-0198

Retain the study description and the cited variants. Do not join studies on an inconsistent identifier alone.

[JSON](../data/DE/assessments/DE-GBA-2022-10-15-D-870-zokinvy.json) · [Reasons p. 4](https://www.g-ba.de/downloads/40-268-9409/2023-04-06_AM-RL-XII_Lonafarnib_D-870_TrG.pdf#page=4) · [Reasons p. 5](https://www.g-ba.de/downloads/40-268-9409/2023-04-06_AM-RL-XII_Lonafarnib_D-870_TrG.pdf#page=5)

### Kerendia · Adults with stage 3 or 4 chronic kidney disease with albuminuria associated with type 2 diabetes · L1 · audit · Study name spelling

**Check the study identifier in the cited passages**

FIDELIO-DKD | FIDEO-DKD

Use the corroborated study label and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2023-03-01-D-908-kerendia.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6129/2023-08-17_AM-RL-XII_Finerenon_D-908_BAnz.pdf#page=3) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-9750/2023-08-17_AM-RL-XII_Finerenon_D-908_TrG.pdf#page=7) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-9750/2023-08-17_AM-RL-XII_Finerenon_D-908_TrG.pdf#page=11)

### Kerendia · Adults with stage 1 or 2 chronic kidney disease with albuminuria associated with type 2 diabetes · L1 · audit · Study name spelling

**Check the study identifier in the cited passages**

FIDELIO-DKD | FIDEO-DKD

Use the corroborated study label and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2023-03-01-D-909-kerendia.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-6130/2023-08-17_AM-RL-XII_Finerenon_D-909_BAnz.pdf#page=3) · [Reasons p. 6](https://www.g-ba.de/downloads/40-268-9720/2023-08-17_AM-RL-XII_Finerenon_D-909_TrG.pdf#page=6) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-9720/2023-08-17_AM-RL-XII_Finerenon_D-909_TrG.pdf#page=11)

### Trulicity · Children and adolescents aged 10–17 with type 2 diabetes inadequately controlled despite diet, exercise and at least one glucose-lowering medicine · L1 · audit · Study name spelling

**Check the study identifier in the cited passages**

AWARD- PEDS | AWAED-PEDS

Use the corroborated study label and retain the spelling variants for lookup.

[JSON](../data/DE/assessments/DE-GBA-2023-04-01-D-918-trulicity.json) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-9781/2023-09-21_AM-RL-XII_Dulaglutid_D-918_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-9781/2023-09-21_AM-RL-XII_Dulaglutid_D-918_TrG.pdf#page=9)
