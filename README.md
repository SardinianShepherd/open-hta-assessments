# Open HTA Assessments

A free, independent dataset of health technology assessments (HTA) for medicines. It covers **683 assessments** by Germany’s Federal Joint Committee (G-BA), with findings for **1,033 patient groups**.

**[Browse assessments](docs/assessments.md)** · [Download ZIP](https://github.com/SardinianShepherd/open-hta-assessments/archive/refs/heads/main.zip) · [JSON index](https://raw.githubusercontent.com/SardinianShepherd/open-hta-assessments/main/data/index.json) · [Data dictionary](docs/data-dictionary.md)

## What you can do

Each JSON file covers one indication in one G-BA procedure. The findings for each patient group include the original German rating and an English explanation of the decision.

- Check whether the trial control matched the G-BA’s chosen comparator.
- See which clinical endpoints, safety findings and patient-reported outcomes influenced the decision and why the committee excluded some results.
- Analyse the extent of added benefit and the strength of the evidence separately.
- Check the treatment costs for each option, the price date and the period covered.
- Follow page references back to the decision, written reasons and amendments.

## Browse by decision year

Select a year, then a medicine to open its JSON file or a date to read the official G-BA decision.

| Decision year | Assessments | Patient groups |
| --- | ---: | ---: |
| [2026 pilot](docs/assessments.md#year-2026) | 10 | 10 |
| [2025](docs/assessments.md#year-2025) | 126 | 198 |
| [2024](docs/assessments.md#year-2024) | 97 | 135 |
| [2023](docs/assessments.md#year-2023) | 109 | 157 |
| [2022](docs/assessments.md#year-2022) | 120 | 196 |
| [2021](docs/assessments.md#year-2021) | 137 | 214 |
| [2020](docs/assessments.md#year-2020) | 84 | 123 |

As of 15 December 2026, the dataset includes 673 of 722 procedures identified for 2020–2025. The other 49 await review. The index flags 58 of the published decisions as `historical_only`. For 2026, only the ten pilot assessments are available.

## Use the data

The [index](data/index.json) lists each assessment and its file path under [`data/DE/assessments/`](data/DE/assessments/). Use `record_id` to identify a procedure and `group_id` to match a patient group to its costs.

To find the groups for which the G-BA reported **major added benefit** in 2025, download the ZIP, extract it and run this Python example from the repository root.

```python
import json
from pathlib import Path

index = json.loads(Path("data/index.json").read_text(encoding="utf-8"))
for entry in index:
    if not entry["decision_date"].startswith("2025"):
        continue
    record = json.loads(Path(entry["path"]).read_text(encoding="utf-8"))
    for group in record["patient_groups"]:
        if group["hta_conclusion"]["extent"] == "major":
            print(entry["product"], group["population"])
```

This returns two patient groups, one from the [Kaftrio assessment for cystic fibrosis](data/DE/assessments/DE-GBA-2025-05-01-D-1194-kaftrio.json) and one from the [Retsevmo assessment for medullary thyroid cancer](data/DE/assessments/DE-GBA-2025-06-01-D-1204-retsevmo.json).

## Sources and review

Ratings come from the G-BA’s final decisions and amendments. The English summaries draw on the committee’s written reasons. The dataset excludes reimbursement decisions.

The maintainer approved the AI-assisted summaries for publication. Independent human verification of each claim against the original documents is pending. See the [review workflow](docs/workflow.md) and [source notes](docs/source-inconsistencies.md).

## Contributing and reuse

[Suggest a correction or a new assessment](CONTRIBUTING.md) with a link to the official document and the relevant page.

When citing a record, include its `record_id`, a link to the version you used and the original G-BA decision. The repository uses the [MIT licence](LICENSE). Linked documents and journal articles remain subject to their publishers’ terms.
