# Open HTA Assessments

A free, open-source repository for health technology assessments (HTA) and reimbursement decisions across Europe. Medicines from all therapeutic areas are in scope, including originator biologics. We exclude generics and biosimilars.

**[Browse assessments](docs/assessments.md)** · [Read an example](docs/zynyz-example.md) · [Download the dataset](https://github.com/SardinianShepherd/open-hta-assessments/archive/refs/heads/main.zip) · [JSON index](https://raw.githubusercontent.com/SardinianShepherd/open-hta-assessments/main/data/index.json)

## About

- **Goal** — Build an open-source alternative to tools such as IQVIA HTA Accelerator for all 27 EU countries and the UK. We structure the data so teams can use large language models (LLMs) to quickly find and compare previous HTA decisions.
- **Audience** — HTA professionals, researchers and students. The repository is intended for research and education and does not provide treatment guidance for patients.
- **Sources** — We use official agency decisions, written reasons and amendments. Where available, we link to the published results of the clinical trials.

## Coverage and roadmap

We aim to collect decisions from 2020 onwards in every EU country and the UK. We’re expanding in phases as we refine how our AI agents collect, extract and review the evidence.

The German pilot includes benefit assessments by the Federal Joint Committee (G-BA). We plan to add reimbursement decisions separately.

| Country | Phase | Status | Published assessments | Years covered |
| --- | --- | --- | ---: | --- |
| Germany | Pilot | Published | [775](docs/assessments.md) | 2020–2026 |
| France | I | Planned | 0 | — |
| UK, Spain, Italy | II | Planned | 0 | — |
| Remaining 23 EU countries | III | Planned | 0 | — |

<details>
<summary>German assessments by decision year</summary>

| Year | Published | Awaiting review |
| --- | ---: | ---: |
| [2026](docs/assessments.md#year-2026) | 102 | 18 |
| [2025](docs/assessments.md#year-2025) | 126 | 6 |
| [2024](docs/assessments.md#year-2024) | 97 | 18 |
| [2023](docs/assessments.md#year-2023) | 109 | 10 |
| [2022](docs/assessments.md#year-2022) | 120 | 6 |
| [2021](docs/assessments.md#year-2021) | 137 | 5 |
| [2020](docs/assessments.md#year-2020) | 84 | 4 |
| **Total** | **775** | **67** |

Counts reflect the project inventory on 15 December 2026. Reassessments count as separate procedures.

</details>

## Format

Each JSON file summarises one HTA for one indication. The [data dictionary](docs/data-dictionary.md) explains the individual fields.

| Section | What you can check |
| --- | --- |
| Medicine and indication | Active substance, authorised use, treatment setting and population assessed |
| Assessment | Agency, decision date, comparator, rating and strength of evidence |
| Clinical evidence | Trials, control arms, endpoints, results, safety and patient-reported outcomes |
| Decision rationale | Which findings influenced the committee, which evidence it excluded and why |
| Economics | Treatment costs, currency, price date, time period and assumptions |
| Sources and review | Official documents, PDF pages, amendments and discrepancies |

### Example · Zynyz (retifanlimab) in advanced anal cancer

Explore the G-BA assessment to see how the trial results, committee rationale and final rating appear in the same record.

[Read the assessment as a table](docs/zynyz-example.md), [inspect the JSON](data/DE/assessments/DE-GBA-2026-04-01-D-1287-zynyz.json) or [check the G-BA’s reasoning on page 7](https://www.g-ba.de/downloads/40-268-12999/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_TrG.pdf#page=7).

## How to use it

Open HTA Assessments is designed primarily for use with an LLM. We recommend a desktop app that can read local files or connect to GitHub.

1. **Get the data.** [Download the ZIP](https://github.com/SardinianShepherd/open-hta-assessments/archive/refs/heads/main.zip), extract it and give your app access to the folder. If your app supports GitHub, you can connect it directly to [this repository](https://github.com/SardinianShepherd/open-hta-assessments).
2. **Find the relevant assessments.** Ask the model to search [`data/index.json`](data/index.json) by medicine or indication, sort by `decision_date` and open the full records listed under `path`.
3. **Ask your question.** Request the assessment ID, decision date and source page for each finding. Check the cited pages before using the results.

### Questions to try

| Topic | Prompt |
| --- | --- |
| Comparators | In the three most recent assessments for [indication], which treatments did the G-BA consider appropriate comparators? How did they compare with the trial controls? |
| Patient-relevant endpoints | In the five most recent assessments for [indication], did the G-BA consider [endpoint] relevant to patients? Explain its reasoning in each case and flag any assessment where it gave no view. |
| Indirect treatment comparisons (ITCs) | In which assessments did the G-BA accept an indirect treatment comparison? For which outcomes, and why? |
| Medicine history | Find all assessments of [medicine]. List each indication, decision date, benefit rating and level of certainty. Flag any decisions that have since been superseded. |

<details>
<summary>Python example · Find all assessments of a medicine</summary>

Run this from the extracted repository folder with Python 3.

```python
import json
from pathlib import Path

index = json.loads(Path("data/index.json").read_text(encoding="utf-8"))
for entry in index:
    if entry["product"].casefold() == "zynyz":
        record = json.loads(Path(entry["path"]).read_text(encoding="utf-8"))
        print(entry["record_id"], entry["indication"])
        for group in record["patient_groups"]:
            print(group["hta_conclusion"]["rating_de"])
        print(entry["decision_url"])
```

</details>

## How it was built

The German pilot started with the G-BA’s published decisions and written reasons. AI agents extracted clinical evidence and costs, checked study references and drafted English summaries. A separate review compared findings with the original documents. Automated checks covered source files, page references, ratings and treatment costs.

The maintainer approved the published summaries. Independent human verification of each claim is pending. See the [agent workflow](docs/workflow.md) and [source notes](docs/source-inconsistencies.md).

## Contributing

Corrections and new medicines are welcome. [Open an issue](https://github.com/SardinianShepherd/open-hta-assessments/issues/new) or submit a pull request. Include an official source link for every fact and the relevant page for each PDF. See the [contribution guide](CONTRIBUTING.md).

When citing a record, include its `record_id`, the version you used and the original agency decision. The [MIT licence](LICENSE) covers this repository. Linked documents and articles retain their own terms.
