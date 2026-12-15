# Open HTA Assessments

A free, independent collection of health technology assessments (HTA) for medicines. It includes **683 assessments** by Germany’s Federal Joint Committee (G-BA). Each JSON file pairs the original German findings with an English summary for one indication.

**[Browse assessments](docs/assessments.md)** · [Download ZIP](https://github.com/SardinianShepherd/open-hta-assessments/archive/refs/heads/main.zip) · [JSON index](https://raw.githubusercontent.com/SardinianShepherd/open-hta-assessments/main/data/index.json) · [Data dictionary](docs/data-dictionary.md)

## What you can do

- Check whether the trial control matched the G-BA’s chosen comparator.
- See which clinical endpoints, safety findings and patient-reported outcomes influenced the decision and why the committee excluded some results.
- Analyse the extent of added benefit and the strength of the evidence separately.
- Check the treatment costs for each option, the price date and the period covered.
- Follow page references back to the decision, written reasons and amendments.

## Browse by decision year

Select a year to browse the assessments. Each medicine links to its JSON file and each date to the official G-BA decision.

| Decision year | Published assessments | Total in project inventory |
| --- | ---: | ---: |
| [2026](docs/assessments.md#year-2026) | 10 | 120 |
| [2025](docs/assessments.md#year-2025) | 126 | 132 |
| [2024](docs/assessments.md#year-2024) | 97 | 115 |
| [2023](docs/assessments.md#year-2023) | 109 | 119 |
| [2022](docs/assessments.md#year-2022) | 120 | 126 |
| [2021](docs/assessments.md#year-2021) | 137 | 142 |
| [2020](docs/assessments.md#year-2020) | 84 | 88 |

As of 15 December 2026, the project has published the ten pilot assessments for 2026. The other 110 are in preparation. For 2020–2025, 49 assessments await review.

## Use the data

The [index](data/index.json) lists each published assessment by medicine, indication and decision date. Use `record_id` to distinguish procedures for the same medicine. The `path` field points to the full JSON file. The index flags historical decisions with `historical_only`.

To list the 2026 assessments and their official decisions, download the ZIP, extract it and run this Python example from the repository root.

```python
import json
from pathlib import Path

index = json.loads(Path("data/index.json").read_text(encoding="utf-8"))
for entry in index:
    if entry["decision_date"].startswith("2026"):
        print(entry["product"], entry["indication"], entry["decision_url"])
```

## Sources and review

Ratings come from the G-BA’s final decisions and amendments. The English summaries draw on the committee’s written reasons. The dataset excludes reimbursement decisions.

The maintainer approved the AI-assisted summaries for publication. Independent human verification of each claim against the original documents is pending. See the [review workflow](docs/workflow.md) and [source notes](docs/source-inconsistencies.md).

## Contributing and reuse

[Suggest a correction or a new assessment](CONTRIBUTING.md) with a link to the official document and the relevant page.

When citing a record, include its `record_id`, a link to the version you used and the original G-BA decision. The repository uses the [MIT licence](LICENSE). Linked documents and journal articles remain subject to their publishers’ terms.
