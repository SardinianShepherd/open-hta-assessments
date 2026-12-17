# Open HTA Assessments

A free, open-source repository of health technology assessments (HTA) for medicines in Europe. Explore **775 German assessments** from 2020 to 2026, with English summaries and links to official decisions.

**[Browse assessments](docs/assessments.md)** · [Read an example](docs/zynyz-example.md) · [Download the dataset](https://github.com/SardinianShepherd/open-hta-assessments/archive/refs/heads/main.zip) · [JSON index](https://raw.githubusercontent.com/SardinianShepherd/open-hta-assessments/main/data/index.json)

## About

Our goal is to build an open-source alternative to tools such as IQVIA HTA Accelerator, covering HTA and reimbursement decisions in all 27 EU countries and the UK. The JSON files are designed for quick searches and comparisons, whether you use a script or a large language model (LLM). Page references let you check the findings against the original documents.

- **Audience** — HTA professionals, researchers and students. This project does not offer treatment advice to patients.
- **Sources** — Official agency decisions, written reasons and amendments determine the findings. Links to clinical trial papers and registries let readers check the underlying studies.

## Coverage and roadmap

The German pilot covers benefit assessments by the Federal Joint Committee (G-BA). It includes originator biologics and excludes generics and biosimilars. The published data do not yet include separate reimbursement decisions.

| Country | Phase | Status | Published assessments |
| --- | --- | --- | ---: |
| Germany | Pilot | Published | [775](docs/assessments.md) |
| France | I | HAS pilot in progress | 0 |
| United Kingdom | I | Planned | 0 |
| Spain | II | Planned | 0 |
| Italy | II | Planned | 0 |
| Remaining 23 EU countries | III | Planned | 0 |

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

Each JSON file covers one indication in one assessment procedure. A medicine can have several records. Use `record_id` to distinguish them.

| Section | What you can check |
| --- | --- |
| Medicine and indication | Active substance, authorised use, treatment setting and population assessed |
| Assessment | Agency, decision date, comparator, rating and strength of evidence |
| Clinical evidence | Trials, control arms, endpoints, results, safety and patient-reported outcomes |
| Decision rationale | Which findings influenced the committee, which evidence it excluded and why |
| Economics | Treatment costs, currency, price date, time period and assumptions |
| Sources and review | Official documents, PDF pages, amendments and discrepancies |

**Example · Zynyz (retifanlimab)** — Why did the G-BA rate the added benefit in advanced anal cancer as minor despite a 10.6-month difference in median overall survival? [Read the assessment as a table](docs/zynyz-example.md), [inspect the JSON](data/DE/assessments/DE-GBA-2026-04-01-D-1287-zynyz.json) or [check the G-BA’s reasoning on page 7](https://www.g-ba.de/downloads/40-268-12999/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_TrG.pdf#page=7).

## How to use it

- **Look up a medicine.** Search the [assessment directory](docs/assessments.md) by name or indication. Select the medicine for its JSON file or the date for the official decision.
- **Compare assessments.** Download the ZIP and open the [index](data/index.json). Each `path` points to a full record. Check the [data dictionary](docs/data-dictionary.md) before comparing ratings or costs. Exclude `historical_only` records when studying current decisions.
- **Use an LLM.** Attach the relevant JSON files and try this prompt. Check the answer against the cited pages.

> Which clinical outcomes drove each decision? Give the comparator, result in each arm, main uncertainty and source page. Flag missing data and keep the agency’s original rating.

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
