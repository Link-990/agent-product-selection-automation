from pathlib import Path

from skills.filter_candidates.filter_candidates import filter_candidates, save_filtered_candidates
from skills.get_candidates.get_candidates import fetch_candidates, save_candidates


ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
TARGET_URL = "https://mock-agent-data.pages.dev"


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)

    candidates = fetch_candidates(TARGET_URL)
    raw_json, raw_csv = save_candidates(candidates, DATA_DIR)

    filtered = filter_candidates(candidates)
    filtered_json, filtered_csv = save_filtered_candidates(filtered, DATA_DIR)

    print("Pipeline finished")
    print(f"Original count: {len(candidates)}")
    print(f"Filtered count: {len(filtered)}")
    print("Matched candidates:")
    for item in filtered:
        print(
            f"- {item['id']} | {item['category']} | {item['product_name']} | "
            f"growth={item['growth_rate']}% | ratio={item['supply_demand_ratio']}"
        )
    print("Output files:")
    print(f"- {raw_json}")
    print(f"- {raw_csv}")
    print(f"- {filtered_json}")
    print(f"- {filtered_csv}")


if __name__ == "__main__":
    main()

