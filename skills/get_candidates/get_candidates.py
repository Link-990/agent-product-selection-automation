import ast
import csv
import json
import re
import urllib.request
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
DEFAULT_URL = "https://mock-agent-data.pages.dev"

EXPORT_FIELDS = [
    "id",
    "track",
    "category",
    "product_name",
    "growth_rate",
    "search_heat",
    "online_products",
    "supply_demand_ratio",
    "keywords",
    "risk",
    "detail_path",
]


def fetch_html(url: str = DEFAULT_URL) -> str:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 agent-interview-task"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.read().decode("utf-8")


def extract_raw_data_source(html: str) -> str:
    match = re.search(r"const\s+rawData\s*=\s*(\[.*?\]);", html, flags=re.S)
    if not match:
        raise ValueError("Could not find rawData array in the dashboard HTML.")
    return match.group(1)


def js_object_array_to_python(source: str) -> list[dict[str, Any]]:
    normalized = source
    normalized = re.sub(r"([{,]\s*)([A-Za-z_][A-Za-z0-9_]*)\s*:", r'\1"\2":', normalized)
    normalized = normalized.replace("'", '"')
    return ast.literal_eval(normalized)


def compute_supply_demand_ratio(item: dict[str, Any]) -> float:
    return round(item["search_heat"] / item["online_products"] * 0.53, 2)


def normalize_candidate(item: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": item["id"],
        "track": item["track"],
        "category": item["category"],
        "product_name": item["product_name"],
        "growth_rate": int(item["growth_rate"]),
        "search_heat": int(item["search_heat"]),
        "online_products": int(item["online_products"]),
        "supply_demand_ratio": compute_supply_demand_ratio(item),
        "keywords": item.get("keywords", []),
        "risk": item.get("risk", ""),
        "detail_path": item.get("detail_path", ""),
    }


def fetch_candidates(url: str = DEFAULT_URL) -> list[dict[str, Any]]:
    html = fetch_html(url)
    raw_source = extract_raw_data_source(html)
    raw_items = js_object_array_to_python(raw_source)
    return [normalize_candidate(item) for item in raw_items]


def save_candidates(candidates: list[dict[str, Any]], data_dir: Path = DATA_DIR) -> tuple[Path, Path]:
    data_dir.mkdir(exist_ok=True)
    json_path = data_dir / "candidates_raw.json"
    csv_path = data_dir / "candidates_raw.csv"

    json_path.write_text(json.dumps(candidates, ensure_ascii=False, indent=2), encoding="utf-8")
    write_csv(candidates, csv_path)
    return json_path, csv_path


def write_csv(rows: list[dict[str, Any]], path: Path) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=EXPORT_FIELDS)
        writer.writeheader()
        for row in rows:
            csv_row = row.copy()
            csv_row["keywords"] = "|".join(row.get("keywords", []))
            writer.writerow(csv_row)


def main() -> None:
    candidates = fetch_candidates()
    json_path, csv_path = save_candidates(candidates)
    print(f"Fetched {len(candidates)} candidates")
    print(f"JSON: {json_path}")
    print(f"CSV: {csv_path}")


if __name__ == "__main__":
    main()

