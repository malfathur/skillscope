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

from src.scraper import scrape_listings

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

RAW_DIR = Path(__file__).parent.parent / "data" / "raw"


@click.command()
@click.option("--role", required=True, help='Role to search, e.g. "ai engineer"')
@click.option("--pages", default=5, show_default=True, help="Number of result pages to scrape")
def main(role: str, pages: int) -> None:
    """Scrape JobStreet MY for a given role and save raw JSON."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    slug = role.lower().strip().replace(" ", "-")
    out_path = RAW_DIR / f"{slug}.json"

    print(f"Scraping '{role}' — up to {pages} pages → {out_path}")
    listings = asyncio.run(scrape_listings(role=role, max_pages=pages))

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(listings, f, ensure_ascii=False, indent=2)

    print(f"Done. {len(listings)} listings saved to {out_path}")


if __name__ == "__main__":
    main()
