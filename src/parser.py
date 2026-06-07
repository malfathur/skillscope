"""
Fetches individual job description pages and extracts raw text.
Separate from scraper.py to keep list-scraping and detail-fetching independent.
"""

import logging

from playwright.async_api import Page

logger = logging.getLogger(__name__)


async def fetch_description(page: Page, url: str) -> str:
    """Navigate to a job listing URL and return the description text."""
    if not url:
        return ""
    try:
        await page.goto(url, wait_until="networkidle", timeout=30_000)
        desc_el = await page.query_selector("[data-automation='jobDescription']")
        if not desc_el:
            return ""
        return (await desc_el.inner_text()).strip()
    except Exception:
        logger.exception("Failed to fetch description from %s", url)
        return ""
