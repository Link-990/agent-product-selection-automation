# Agent Interview Automation Task

This project is a minimal runnable solution for the mock Agent automation task:

1. Skill 1 fetches candidate product data from the target dashboard.
2. Skill 2 filters the collected data using the selection strategy.

Target task page:

https://mock-agent-data.pages.dev/task

Target data page:

https://mock-agent-data.pages.dev

## Project Structure

```text
.
+-- README.md
+-- run_pipeline.py
+-- data/
+-- skills/
    +-- get_candidates/
    |   +-- SKILL.md
    |   +-- get_candidates.py
    +-- filter_candidates/
        +-- SKILL.md
        +-- filter_candidates.py
```

## Requirements

Python 3.9+ is enough. No third-party dependency is required.

## Run

```bash
python run_pipeline.py
```

The pipeline writes:

- `data/candidates_raw.json`
- `data/candidates_raw.csv`
- `data/candidates_filtered.json`
- `data/candidates_filtered.csv`

## What The Skills Do

### Skill 1: Get Candidates

`skills/get_candidates/get_candidates.py` downloads the dashboard HTML, extracts the JavaScript `rawData` array, and converts it into normalized records.

The page does not store `supply_demand_ratio` directly. The dashboard computes it with:

```text
search_heat / online_products * 0.53
```

The skill uses the same formula and rounds to 2 decimals, matching the page behavior.

### Skill 2: Filter Candidates

`skills/filter_candidates/filter_candidates.py` applies the strategy:

```text
growth_rate >= 35
search_heat >= 12000
online_products <= 8000
supply_demand_ratio >= 1.2
```

The result is sorted by `growth_rate` descending, with `search_heat` as a secondary sort key.

## Verification

The successful run prints:

- original candidate count
- filtered candidate count
- all matched IDs and product names
- output file paths
