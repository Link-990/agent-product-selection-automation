# Skill: Get Candidates

## Purpose

Fetch product candidate data from the mock ecommerce dashboard and normalize it into JSON/CSV records.

## Input

- Dashboard URL, default: `https://mock-agent-data.pages.dev`

## Output Fields

- `id`
- `track`
- `category`
- `product_name`
- `growth_rate`
- `search_heat`
- `online_products`
- `supply_demand_ratio`
- `keywords`
- `risk`
- `detail_path`

## Method

1. Request the dashboard HTML.
2. Locate the JavaScript `rawData` array.
3. Parse the object array into Python dictionaries.
4. Compute `supply_demand_ratio` with the same formula used by the page:

```text
search_heat / online_products * 0.53
```

5. Save normalized output as JSON and CSV.

## Run

```bash
python -m skills.get_candidates.get_candidates
```

