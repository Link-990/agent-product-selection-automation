import csv
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
RAW_PATH = DATA_DIR / "candidates_raw.json"

FILTER_FIELDS = [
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


def is_match(item: dict[str, Any]) -> bool:
    return (
        item["growth_rate"] >= 35
        and item["search_heat"] >= 12000
        and item["online_products"] <= 8000
        and item["supply_demand_ratio"] >= 1.2
    )


def filter_candidates(candidates: list[dict[str, Any]]) -> list[dict[str, Any]]:
    matched = [item for item in candidates if is_match(item)]
    return sorted(matched, key=lambda item: (-item["growth_rate"], -item["search_heat"]))


def load_candidates(path: Path = RAW_PATH) -> list[dict[str, Any]]:
    return json.loads(path.read_text(encoding="utf-8"))


def save_filtered_candidates(
    candidates: list[dict[str, Any]],
    data_dir: Path = DATA_DIR,
) -> tuple[Path, Path]:
    data_dir.mkdir(exist_ok=True)
    json_path = data_dir / "candidates_filtered.json"
    csv_path = data_dir / "candidates_filtered.csv"

    json_path.write_text(json.dumps(candidates, ensure_ascii=False, indent=2), encoding="utf-8")
    write_csv(candidates, csv_path)
    return json_path, csv_path


def write_csv(rows: list[dict[str, Any]], path: Path) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FILTER_FIELDS)
        writer.writeheader()
        for row in rows:
            csv_row = row.copy()
            csv_row["keywords"] = "|".join(row.get("keywords", []))
            writer.writerow(csv_row)


def main() -> None:
    candidates = load_candidates()
    filtered = filter_candidates(candidates)
    json_path, csv_path = save_filtered_candidates(filtered)

    print(f"Original count: {len(candidates)}")
    print(f"Filtered count: {len(filtered)}")
    print("Matched candidates:")
    for item in filtered:
        print(f"- {item['id']} | {item['product_name']}")
    print(f"JSON: {json_path}")
    print(f"CSV: {csv_path}")


if __name__ == "__main__":
    main()

