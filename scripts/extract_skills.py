"""
extract_skills.py — Extract skills from listings into skill_mentions.

Two modes:
    python scripts/extract_skills.py            # parquet pipeline (raw JSON → parquet)
    python scripts/extract_skills.py --turso    # read Turso listings → write Turso mentions
"""

import asyncio
import json
import logging
import sys
from pathlib import Path

import click
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.extractor import build_skill_mentions, extract_skills_from_text

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

RAW_DIR = Path(__file__).parent.parent / "data" / "raw"
PROCESSED_DIR = Path(__file__).parent.parent / "data" / "processed"


async def _run_turso() -> None:
    from src import db, models

    await db.init_schema()
    listings = await models.get_listings_for_extraction()
    if not listings:
        print("No listings in Turso. Run scrape.py --turso first.")
        await db.close()
        sys.exit(1)

    await models.clear_skill_mentions()
    mentions = []
    for listing in listings:
        for s in extract_skills_from_text(listing["raw_description"] or ""):
            mentions.append({
                "listing_id": listing["id"],
                "role_type": listing["role_type"],
                "skill": s["skill"],
                "category": s["category"],
            })
    await models.insert_skill_mentions(mentions)
    stats = await models.get_stats()
    print(f"\nDone (Turso). {len(mentions)} mentions, "
          f"{stats['unique_skills']} unique skills across {stats['total_listings']} listings.")
    await db.close()


def _run_parquet() -> None:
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


@click.command()
@click.option("--turso", is_flag=True, help="Read/write Turso instead of parquet files.")
def main(turso: bool) -> None:
    """Extract skills from listings into skill_mentions."""
    if turso:
        asyncio.run(_run_turso())
    else:
        _run_parquet()


if __name__ == "__main__":
    main()
