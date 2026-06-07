"""
extract_skills.py — Parse raw scraped JSON, extract skills, save parquet.

Usage:
    python scripts/extract_skills.py
"""

import json
import logging
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.extractor import build_skill_mentions

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

RAW_DIR = Path(__file__).parent.parent / "data" / "raw"
PROCESSED_DIR = Path(__file__).parent.parent / "data" / "processed"


def main() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    # only load role scrape files — exclude debug files
    ROLE_FILES = ["ai-engineer.json", "data-analyst.json"]
    raw_files = [RAW_DIR / f for f in ROLE_FILES if (RAW_DIR / f).exists()]
    if not raw_files:
        print(f"No raw JSON files found in {RAW_DIR}. Run scrape.py first.")
        sys.exit(1)

    all_listings: list[dict] = []
    for path in raw_files:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        all_listings.extend(data)
        logging.info("Loaded %d listings from %s", len(data), path.name)

    listings_df = pd.DataFrame(all_listings)
    listings_df.insert(0, "id", range(len(listings_df)))

    listings_path = PROCESSED_DIR / "listings.parquet"
    listings_df.to_parquet(listings_path, index=False)
    logging.info("Saved %d listings → %s", len(listings_df), listings_path)

    mentions_df = build_skill_mentions(listings_df)
    mentions_path = PROCESSED_DIR / "skill_mentions.parquet"
    mentions_df.to_parquet(mentions_path, index=False)
    logging.info("Saved %d skill mentions → %s", len(mentions_df), mentions_path)

    print("\nDone.")
    print(f"  Listings:      {len(listings_df)}")
    print(f"  Skill mentions: {len(mentions_df)}")
    print(f"  Unique skills:  {mentions_df['skill'].nunique()}")


if __name__ == "__main__":
    main()
