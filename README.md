# Open HTA Assessments

Independent, source-linked summaries of European health technology assessments (HTA), organised by medicine **and indication**. The project gives researchers, patients and analysts a way to explore the evidence behind a decision using plain JSON and the original public documents.

**German pilot · 10 indications · 8 medicines · 1 agency**
The German Federal Joint Committee (G-BA) made these decisions on 19 November and 3 December 2026. This pilot covers a selected sample.

**Approved for publication on 15 December 2026.** The project maintainer reviewed all ten AI-assisted summaries and approved them for publication. Independent verification of each claim against the original documents remains pending.

[JSON index](data/index.json) · [All ten records](data/DE/assessments) · [Workflow and agent roles](docs/workflow.md) · [Data dictionary](docs/data-dictionary.md) · [Source inconsistencies](docs/source-inconsistencies.md)

## Why the indication matters

For Blincyto, the G-BA found an **indication of major added benefit** in children with a high-risk first relapse and a **hint of considerable added benefit** in newly diagnosed adults. The populations, comparators and levels of confidence differ. Each assessment gets a separate file. Patient groups within one assessment keep their own comparators, evidence and conclusions.

[Follow the adult survival result from the JSON to the G-BA tables](docs/workflow.md#worked-example)

## Explore the pilot

Each medicine links to its JSON. The last column opens the official decision page. The table abbreviates eligibility criteria. Use the full population in each record for analysis.

| Medicine | Assessed indication | G-BA added benefit | Official decision |
|---|---|---|---|
| [Blincyto](data/DE/assessments/DE-GBA-2026-06-01-D-1327-blincyto.json) | Children from 1 month of age with high-risk first relapse of ALL, consolidation | Major · indication | [19 Nov 2026](https://www.g-ba.de/beschluesse/8125/) |
| [Blincyto](data/DE/assessments/DE-GBA-2026-06-01-D-1328-blincyto.json) | Adults with newly diagnosed ALL, consolidation | Considerable · hint | [19 Nov 2026](https://www.g-ba.de/beschluesse/8120/) |
| [Hympavzi](data/DE/assessments/DE-GBA-2026-06-01-D-1333-hympavzi.json) | Haemophilia A with factor VIII inhibitors, prophylaxis from age 12 and 35 kg | Unproven | [19 Nov 2026](https://www.g-ba.de/beschluesse/8112/) |
| [Hympavzi](data/DE/assessments/DE-GBA-2026-06-01-D-1334-hympavzi.json) | Haemophilia B with factor IX inhibitors, prophylaxis from age 12 and 35 kg | Unproven | [19 Nov 2026](https://www.g-ba.de/beschluesse/8114/) |
| [Myqorzo](data/DE/assessments/DE-GBA-2026-06-01-D-1321-myqorzo.json) | Adults with symptomatic obstructive hypertrophic cardiomyopathy, NYHA II–III | Unproven | [19 Nov 2026](https://www.g-ba.de/beschluesse/8111/) |
| [Rhapsido](data/DE/assessments/DE-GBA-2026-06-01-D-1336-rhapsido.json) | Adults with chronic spontaneous urticaria after inadequate response to H1 antihistamines | Unproven | [19 Nov 2026](https://www.g-ba.de/beschluesse/8117/) |
| [Winlevi](data/DE/assessments/DE-GBA-2026-06-01-D-1335-winlevi.json) | Facial acne in adolescents aged 12–17 and acne in adults | Unproven | [19 Nov 2026](https://www.g-ba.de/beschluesse/8113/) |
| [Agamree](data/DE/assessments/DE-GBA-2026-06-15-D-1345-agamree.json) | Duchenne muscular dystrophy, ages 2 to under 4 | Non-quantifiable · hint | [3 Dec 2026](https://www.g-ba.de/beschluesse/8157/) |
| [Namuscla](data/DE/assessments/DE-GBA-2026-06-15-D-1322-namuscla.json) | Non-dystrophic myotonia, ages 6–11 at ≥20 kg or ages 12–17 | Non-quantifiable · hint | [3 Dec 2026](https://www.g-ba.de/beschluesse/8156/) |
| [Retsevmo](data/DE/assessments/DE-GBA-2026-06-15-D-1330-retsevmo.json) | Advanced RET-mutant medullary thyroid cancer, ages 2 to under 12 | Unproven | [3 Dec 2026](https://www.g-ba.de/beschluesse/8155/) |

ALL means acute lymphoblastic leukaemia. The two ALL assessments concern Philadelphia chromosome-negative, CD19-positive B-cell precursor disease.

**How to read the findings**

- **Unproven** means the evidence did not establish added benefit for the comparison. It does not establish equivalence.
- **Non-quantifiable** in these two orphan-drug procedures means authorisation established benefit under German law, but the G-BA could not determine its magnitude.
- **Major** and **considerable** describe magnitude. **Indication** and **hint** describe the strength of the evidence. The original German wording is in each file.

An added-benefit decision alone does not establish reimbursement, cost effectiveness or a treatment recommendation. Check the official documents before relying on an interpretation. This independent project has no affiliation with the G-BA.

## Use the data

Select **Code → Download ZIP** on GitHub and extract the archive. From its root, run this example with Python 3.10 or later. It groups findings by patient group and retains each indication separately.

```python
from collections import Counter
import json
from pathlib import Path

index = json.loads(Path("data/index.json").read_text(encoding="utf-8"))
counts = Counter()
for entry in index:
    record = json.loads(Path(entry["path"]).read_text(encoding="utf-8"))
    for group in record["patient_groups"]:
        result = group["hta_conclusion"]
        counts[result["extent"]] += 1
        print(entry["product"], group["population"], result["rating_de"])
print(counts)
```

The pilot contains six unproven findings, two non-quantifiable findings, one major finding and one considerable finding. Each currently has one assessed group. These proportions describe only this sample.

For direct access, open the [index](data/index.json) and select **Raw**. Each `path` is relative to the repository root. To cite a reproducible snapshot, use the commit-specific link for the file, its `record_id` and the G-BA decision date.

## How a record is made

[Method 2026.2 and agent workflow](docs/workflow.md) · [Agent instructions](.agents/skills/hta-source-review/SKILL.md) · [Source review checks](scripts/source_review.cjs)

1. Collect the final G-BA decision, written reasons and relevant amendments for one indication. Record the document versions.
2. Extract results for each patient group. An independent reviewer reads the same originals before seeing the draft. Separate reviewers check cost assumptions and study publications.
3. Reconcile the findings, write an endpoint-specific rationale and check the finished text against the original pages. Review each calculation period and price component.
4. Validate the review files, return unsupported claims for correction and hold unresolved cases. The revised process calls for human source verification followed by separate publication approval.

The ten public records predate this revision. The [field guide](docs/data-dictionary.md#missing-values-and-costs) explains the adult Blincyto cost period and other pilot caveats. The [source register](docs/source-inconsistencies.md) records differences within official materials.

## Coverage and contributions

Germany is the first jurisdiction. The next step is to expand German coverage, then work through France, Italy, England and Spain one country at a time. National rating systems will retain their original terminology. No decisions from those four additional jurisdictions are included yet.

[Suggest a correction or a new indication](CONTRIBUTING.md) with a link to the relevant official document and page.

## Licence and citation

The project uses the [MIT licence](LICENSE). When using these summaries in an analysis, please cite the record and the original agency decision. Linked G-BA documents and journal articles remain subject to their publishers’ terms.
