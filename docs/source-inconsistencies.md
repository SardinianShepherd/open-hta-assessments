# Source inconsistencies

152 documented choices · 11 notes verified against primary documents · 0 open questions

The entries below come from the indication files. A documented choice records how the project handled a difference. Only the agency can confirm the cause or issue a correction. Economic quantities are costing assumptions.

[Handling policy](inconsistency-handling.md) · [All assessments](assessments.md)

Policy 1.0 covers 27 audit notes, 4 official amendments and 119 warnings in the public data. The 13 pilot notes predate these levels. Procedures held for manual review are excluded.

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

### Blincyto · Newly diagnosed adult ALL

**Relapse definition**

The decision says >5% otherwise unexplained marrow blasts. The reasons say 5% without an inequality.

Use >5% for the marrow component of relapse. The other relapse criteria remain unchanged.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1328-blincyto.json) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=7) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=11)

### Blincyto · Newly diagnosed adult ALL

**Severe adverse event definition**

The table heading says CTCAE grade 3 or 4. The written reasons use grade ≥3. The decision footnote specifies grade ≥3 for neurological toxicity.

Use CTCAE grade ≥3. For blood and lymphatic system disorders and for metabolism and nutrition disorders the trial captured only grades 4 and 5. Keep the published counts.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1328-blincyto.json) · [Decision p. 6](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=6) · [Decision p. 7](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=7) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=12)

### Agamree · Duchenne muscular dystrophy · ages 2 to under 4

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

### Hympavzi · Haemophilia B with inhibitors

**Haemophilia B severity**

The written reasons refer to severe haemophilia B. The final decision has no separate severity threshold.

Keep both descriptions. The formal population remains the basis for analysis. The word “severe” stays in the explanatory note.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1334-hympavzi.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-8114/2026-11-19_AM-RL-XII_Marstacimab_D-1334.pdf#page=2) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-8114/2026-11-19_AM-RL-XII_Marstacimab_D-1334.pdf#page=3) · [Reasons p. 7](https://www.g-ba.de/downloads/40-268-13112/2026-11-19_AM-RL-XII_Marstacimab_D-1334_TrG.pdf#page=7) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-13112/2026-11-19_AM-RL-XII_Marstacimab_D-1334_TrG.pdf#page=8)

### Rhapsido · Chronic spontaneous urticaria

**Urticaria severity**

The reasons describe moderate to severe disease in the costing discussion. The decision’s indication and cost table cover adults who responded inadequately to H1 antihistamines.

Apply the published standard annual costs to the full assessed population. Keep the narrower wording as context.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1336-rhapsido.json) · [Decision p. 2](https://www.g-ba.de/downloads/39-261-8117/2026-11-19_AM-RL-XII_Remibrutinib_D-1336.pdf#page=2) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8117/2026-11-19_AM-RL-XII_Remibrutinib_D-1336.pdf#page=4) · [Reasons p. 3](https://www.g-ba.de/downloads/40-268-13115/2026-11-19_AM-RL-XII_Remibrutinib_D-1336_TrG.pdf#page=3) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-13115/2026-11-19_AM-RL-XII_Remibrutinib_D-1336_TrG.pdf#page=8)

## Published costs

### Blincyto · Newly diagnosed adult ALL

**Intensive GMALL chemotherapy**

The seven stage totals exceed each annual bound by €393.78. The etoposide line shows €787.56 while the reasons list two 500 mg vials at €196.89 each.

Retain the published annual comparator total of €20,670.81–€33,000.81. Keep the stated consumption separately.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1328-blincyto.json) · [Decision p. 9](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=9) · [Decision p. 10](https://www.g-ba.de/downloads/39-261-8120/2026-11-19_AM-RL-XII_Blinatumomab_D-1328.pdf#page=10) · [Reasons p. 17](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=17) · [Reasons p. 21](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=21) · [Reasons p. 26](https://www.g-ba.de/downloads/40-268-13118/2026-11-19_AM-RL-XII_Blinatumomab_D-1328_TrG.pdf#page=26)

### Winlevi · Facial acne in adolescents and acne in adults

**Annual cream cost**

The lower annual price corresponds to 12 packs of 60 g. The consumption table gives 365 × 2 g at the lower bound.

Retain €1,069.68 annually for adolescents and €1,069.68–€2,711.34 for adults. Each topical comparator remains patient-specific.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1335-winlevi.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8113/2026-11-19_AM-RL-XII_Clascoteron_D-1335.pdf#page=4) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-13111/2026-11-19_AM-RL-XII_Clascoteron_D-1335_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-13111/2026-11-19_AM-RL-XII_Clascoteron_D-1335_TrG.pdf#page=10)

### Rhapsido · Chronic spontaneous urticaria

**Remibrutinib annual consumption**

The duration table lists 365 days. The consumption row lists 35 days, one 25 mg tablet per day, 50 mg daily and 730 tablets per year.

Retain €21,130.05 per year and the separate consumption and duration entries as printed.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1336-rhapsido.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8117/2026-11-19_AM-RL-XII_Remibrutinib_D-1336.pdf#page=4) · [Reasons p. 8](https://www.g-ba.de/downloads/40-268-13115/2026-11-19_AM-RL-XII_Remibrutinib_D-1336_TrG.pdf#page=8) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-13115/2026-11-19_AM-RL-XII_Remibrutinib_D-1336_TrG.pdf#page=9)

### Rhapsido · Chronic spontaneous urticaria

**Levocetirizine pack price**

The printed net pack price of €16.32 does not reconcile with €21.98 less the displayed rebates of €1.10 and €3.89.

Use the published annual antihistamine range of €62.01–€690.73. The add-on is optional with remibrutinib and required with omalizumab.

[JSON](../data/DE/assessments/DE-GBA-2026-06-01-D-1336-rhapsido.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8117/2026-11-19_AM-RL-XII_Remibrutinib_D-1336.pdf#page=4) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-13115/2026-11-19_AM-RL-XII_Remibrutinib_D-1336_TrG.pdf#page=10) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-13115/2026-11-19_AM-RL-XII_Remibrutinib_D-1336_TrG.pdf#page=11)

### Retsevmo · Advanced RET-mutant medullary thyroid cancer · ages 2 to under 12

**Cabozantinib cost inputs for ages 2 to under 5**

The stated body surface area at age four of 1.08 m² and the cost model assumption of 40 mg/m² do not reproduce the listed 30 mg upper bound.

Retain the G-BA annual cost of €56,600.43 and published consumption for this comparator only at ages 2 to under 5.

[JSON](../data/DE/assessments/DE-GBA-2026-06-15-D-1330-retsevmo.json) · [Decision p. 4](https://www.g-ba.de/downloads/39-261-8155/2026-12-03_AM-RL-XII_Selpercatinib_D-1330.pdf#page=4) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-13173/2026-12-03_AM-RL-XII_Selpercatinib_D-1330_TrG.pdf#page=11) · [Reasons p. 12](https://www.g-ba.de/downloads/40-268-13173/2026-12-03_AM-RL-XII_Selpercatinib_D-1330_TrG.pdf#page=12) · [Reasons p. 16](https://www.g-ba.de/downloads/40-268-13173/2026-12-03_AM-RL-XII_Selpercatinib_D-1330_TrG.pdf#page=16)

### Agamree · Duchenne muscular dystrophy · ages 2 to under 4

**Weight assumptions in annual costs**

The stated average weights of 15.3 and 17.6 kg at 6 mg/kg do not reproduce the 84–108 mg range in the consumption table.

Retain €27,023.34–€34,744.30 annually and the original age-specific consumption figures.

[JSON](../data/DE/assessments/DE-GBA-2026-06-15-D-1345-agamree.json) · [Decision p. 5](https://www.g-ba.de/downloads/39-261-8157/2026-12-03_AM-RL-XII_Vamorolon_D-1345.pdf#page=5) · [Reasons p. 9](https://www.g-ba.de/downloads/40-268-13174/2026-12-03_AM-RL-XII_Vamorolon_D-1345_TrG.pdf#page=9) · [Reasons p. 10](https://www.g-ba.de/downloads/40-268-13174/2026-12-03_AM-RL-XII_Vamorolon_D-1345_TrG.pdf#page=10)

## Dates

### Namuscla · Non-dystrophic myotonia · ages 6–17

**Assessment publication date**

The decision footnote gives 2 November 2026. The written reasons and public procedure page give 15 September 2026. The final decision date is 3 December 2026 in both sources.

Original G-BA assessment, publication date on the cover. Confirmed date 2026-09-15.

[JSON](../data/DE/assessments/DE-GBA-2026-06-15-D-1322-namuscla.json) · [Decision p. 3](https://www.g-ba.de/downloads/39-261-8156/2026-12-03_AM-RL-XII_Mexiletin_D-1322.pdf#page=3) · [Reasons p. 3](https://www.g-ba.de/downloads/40-268-13175/2026-12-03_AM-RL-XII_Mexiletin_D-1322_TrG.pdf#page=3) · [Reasons p. 11](https://www.g-ba.de/downloads/40-268-13175/2026-12-03_AM-RL-XII_Mexiletin_D-1322_TrG.pdf#page=11) · [Confirmation](https://www.g-ba.de/downloads/92-975-9977/2026-09-15_Nutzenbewertung-GBA_Mexiletin_D-1322.pdf#page=1)

### Agamree · Duchenne muscular dystrophy · ages 2 to under 4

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
