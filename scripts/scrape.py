"""
scrape.py — Run the JobStreet scraper and save raw listings.

Usage:
    python scripts/scrape.py --role "ai engineer" --pages 5
    python scripts/scrape.py --role "data analyst" --pages 5
"""

import asyncio
import json
import logging
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

import click
from dotenv import load_dotenv

load_dotenv()
sys.path.insert(0, str(Path(__file__).parent.parent))

from datetime import UTC

from src.scraper import scrape_listings

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

RAW_DIR = Path(__file__).parent.parent / "data" / "raw"


async def _write_turso(role: str, listings: list[dict]) -> None:
    """Record a scrape run and insert listings into Turso."""
    from datetime import datetime

    from src import db, models

    await db.init_schema()
    now = datetime.now(UTC).isoformat()
    run_id = await models.create_scrape_run(role_type=role, started_at=now)
    try:
        for ent in listings:
            ent.setdefault("role_type", role)
            ent.setdefault("scraped_at", now)
        await models.insert_listings(listings, scrape_run_id=run_id)
        await models.update_scrape_run(
            run_id, "done", len(listings), datetime.now(UTC).isoformat()
        )
        print(f"Wrote {len(listings)} listings to Turso (run #{run_id}).")
    except Exception:
        await models.update_scrape_run(
            run_id, "failed", None, datetime.now(UTC).isoformat()
        )
        raise
    finally:
        await db.close()


@click.command()
@click.option("--role", required=True, help='Role to search, e.g. "ai engineer"')
@click.option("--pages", default=5, show_default=True, help="Number of result pages to scrape")
@click.option("--turso", is_flag=True, help="Also write listings to Turso.")
def main(role: str, pages: int, turso: bool) -> None:
    """Scrape JobStreet MY for a given role and save raw JSON (and optionally Turso)."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    slug = role.lower().strip().replace(" ", "-")
    out_path = RAW_DIR / f"{slug}.json"

    print(f"Scraping '{role}' — up to {pages} pages → {out_path}")
    listings = asyncio.run(scrape_listings(role=role, max_pages=pages))

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(listings, f, ensure_ascii=False, indent=2)

    print(f"Done. {len(listings)} listings saved to {out_path}")

    if turso:
        asyncio.run(_write_turso(role, listings))


if __name__ == "__main__":
    main()
