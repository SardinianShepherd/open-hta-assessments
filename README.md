# Open HTA Assessments

A free, open-source repository of health technology assessments (HTAs) and reimbursement decisions across Europe for every Tx area and country. Biosimilars and generics are not included.

[**Browse assessments**](https://github.com/SardinianShepherd/open-hta-assessments/blob/main/docs/assessments.md) · [Read an example](https://github.com/SardinianShepherd/open-hta-assessments/blob/main/docs/zynyz-example.md) · [Download the dataset](https://github.com/SardinianShepherd/open-hta-assessments/archive/refs/heads/main.zip) · [JSON index](https://raw.githubusercontent.com/SardinianShepherd/open-hta-assessments/main/data/index.json)

## About

- **Goal** — Build an open-source alternative to tools such as IQVIA HTA Accelerator, covering HTA and reimbursement decisions in all 27 EU countries and the UK. Optimize it for LLMs to allow teams to quickly gather information from previous HTA decisions.
- **Audience** — HTA professionals, researchers and students. Not built for patients.
- **Sources** — Official agency decisions and trial result publications.

## Coverage and roadmap

The repository’s aim is to cover all 27 EU countries and the UK from 2020 onwards. Data collection will proceed in the following phases as we continue to improve our agentic workflow.

| Country | Phase | Status | Published assessments | Years covered |
| --- | --- | --- | ---: | --- |
| Germany | Pilot | Published | [775](https://github.com/SardinianShepherd/open-hta-assessments/blob/main/docs/assessments.md) | 2020–2026 |
| France | I | Planned | 0 | |
| UK, Spain, Italy | II | Planned | 0 | |
| Remaining 23 EU countries | III | Planned | 0 | |

## Format

Each HTA is summarized in a JSON file with the sections below.

| Section | What you can check |
| --- | --- |
| Medicine and indication | Active substance, authorised use, treatment setting and population assessed |
| Assessment | Agency, decision date, comparator, rating and strength of evidence |
| Clinical evidence | Trials, control arms, endpoints, results, safety and patient-reported outcomes |
| Decision rationale | Which findings influenced the committee, which evidence it excluded and why |
| Economics | Treatment costs, currency, price date, time period and assumptions |
| Sources and review | Official documents, PDF pages, amendments and discrepancies |

You can review an example of a G-BA assessment below to have a better idea of the fields and data included.

**Zynyz (retifanlimab)** in advanced anal cancer

[Read the assessment as a table](https://github.com/SardinianShepherd/open-hta-assessments/blob/main/docs/zynyz-example.md), [inspect the JSON](https://github.com/SardinianShepherd/open-hta-assessments/blob/main/data/DE/assessments/DE-GBA-2026-04-01-D-1287-zynyz.json) or [check the G-BA’s reasoning on page 7](https://www.g-ba.de/downloads/40-268-12999/2026-10-01_AM-RL-XII_Retifanlimab_D-1287_TrG.pdf#page=7).

## How to use it

**Open HTA Assessments** is thought to be used primarily through LLMs and should work best with a desktop app.

### Get the data

Download the ZIP file or ask your LLM to connect to the GitHub repository.

### Start a query

Open HTA Assessments should be usable from the moment you obtain the data. It is designed for flexibility, so you can ask any question.

## What you can do

> “Which product was considered the relevant comparator in the last 3 assessments for [indication]?”

> “In the last 5 assessments for [indication], was endpoint [X] considered patient-relevant?”

> “In which assessment did the G-BA accept an ITC, and why was it accepted?”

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

The maintainer approved the published summaries. Independent human verification of each claim is pending. See the [agent workflow](https://github.com/SardinianShepherd/open-hta-assessments/blob/main/docs/workflow.md) and [source notes](https://github.com/SardinianShepherd/open-hta-assessments/blob/main/docs/source-inconsistencies.md).
