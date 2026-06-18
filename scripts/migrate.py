"""
migrate.py — One-time seed of Turso from existing processed parquet files.

Reads data/processed/listings.parquet and skill_mentions.parquet and inserts
them into Turso. Listing ids from the parquet are remapped to the new
auto-increment ids so skill_mentions stay correctly linked.

Usage:
    python scripts/migrate.py            # seed (fails if listings already present)
    python scripts/migrate.py --reset    # wipe tables first, then seed
"""

import asyncio
import sys
from pathlib import Path

import click
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent.parent))

from src import db, models  # noqa: E402

PROCESSED_DIR = Path(__file__).parent.parent / "data" / "processed"


async def _run(reset: bool) -> None:
    await db.init_schema()

    if reset:
        await db.execute("DELETE FROM skill_mentions")
        await db.execute("DELETE FROM listings")
        await db.execute("DELETE FROM scrape_runs")
        print("Tables cleared.")

    existing = await db.execute("SELECT COUNT(*) FROM listings")
    if existing.rows[0][0] and not reset:
        print("Listings already present. Use --reset to wipe and re-seed.")
        await db.close()
        sys.exit(1)

    listings_df = pd.read_parquet(PROCESSED_DIR / "listings.parquet")
    mentions_df = pd.read_parquet(PROCESSED_DIR / "skill_mentions.parquet")

    # insert listings, build old_id -> new_id map
    id_map: dict[int, int] = {}
    for _, row in listings_df.iterrows():
        new_ids = await models.insert_listings([{
            "role_type": row.get("role_type"),
            "title": row.get("title"),
            "company": row.get("company"),
            "location": row.get("location"),
            "url": row.get("url"),
            "raw_description": row.get("raw_description"),
            "scraped_at": row.get("scraped_at"),
        }])
        id_map[int(row["id"])] = new_ids[0]
    print(f"Inserted {len(id_map)} listings.")

    mentions = [
        {
            "listing_id": id_map[int(m["listing_id"])],
            "role_type": m["role_type"],
            "skill": m["skill"],
            "category": m["category"],
        }
        for _, m in mentions_df.iterrows()
        if int(m["listing_id"]) in id_map
    ]
    await models.insert_skill_mentions(mentions)
    print(f"Inserted {len(mentions)} skill mentions.")

    stats = await models.get_stats()
    print(f"\nDone. Turso now has {stats['total_listings']} listings, "
          f"{stats['unique_skills']} unique skills.")
    await db.close()


@click.command()
@click.option("--reset", is_flag=True, help="Wipe tables before seeding.")
def main(reset: bool) -> None:
    """Seed Turso from processed parquet files."""
    asyncio.run(_run(reset))


if __name__ == "__main__":
    main()
