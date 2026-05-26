# Skill: Filter Candidates

## Purpose

Filter candidate product data by the preset ecommerce selection strategy.

## Input

Candidate records from `data/candidates_raw.json`, or an in-memory list produced by the Get Candidates skill.

## Filter Rules

```text
growth_rate >= 35
search_heat >= 12000
online_products <= 8000
supply_demand_ratio >= 1.2
```

## Output

- `data/candidates_filtered.json`
- `data/candidates_filtered.csv`

The filtered records are sorted by:

1. `growth_rate` descending
2. `search_heat` descending

## Run

```bash
python -m skills.filter_candidates.filter_candidates
```

