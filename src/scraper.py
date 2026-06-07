"""
Playwright-based scraper for JobStreet Malaysia (my.jobstreet.com).
URL format: https://my.jobstreet.com/{slug}-jobs?page=N
Fetches full job descriptions from individual listing pages.
"""

import asyncio
import logging
import os
import random
from datetime import UTC, datetime

from playwright.async_api import BrowserContext, async_playwright

logger = logging.getLogger(__name__)

BASE_URL = "https://my.jobstreet.com"


async def scrape_listings(role: str, max_pages: int = 5) -> list[dict]:
    headless = os.getenv("PLAYWRIGHT_HEADLESS", "true").lower() != "false"
    delay_ms = int(os.getenv("SCRAPE_DELAY_MS", "1500"))
    slug = _slug(role)
    listings: list[dict] = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=headless)
        context = await browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            ),
            locale="en-MY",
        )

        for page_num in range(1, max_pages + 1):
            url = f"{BASE_URL}/{slug}-jobs" + (f"?page={page_num}" if page_num > 1 else "")
            logger.info("Scraping listing page %d/%d: %s", page_num, max_pages, url)

            page = await context.new_page()
            try:
                await page.goto(url, wait_until="networkidle", timeout=45_000)
                await _human_scroll(page, delay_ms)

                articles = await page.query_selector_all("article")
                if not articles:
                    logger.warning("No articles on page %d — stopping", page_num)
                    await page.close()
                    break

                # extract card metadata
                cards = []
                for article in articles:
                    card = await _extract_article(article, role)
                    if card:
                        cards.append(card)

                logger.info("Page %d: %d cards found", page_num, len(cards))
                await page.close()

                # fetch descriptions
                for i, card in enumerate(cards):
                    if not card["url"]:
                        continue
                    desc = await _fetch_description(context, card["url"], delay_ms)
                    card["raw_description"] = desc
                    logger.info(
                        "  [%d/%d] %s — desc %d chars",
                        i + 1, len(cards), card["title"][:40], len(desc),
                    )
                    await asyncio.sleep(delay_ms / 1000 + random.uniform(0.2, 0.6))

                listings.extend(cards)
                logger.info("Page %d done. Running total: %d", page_num, len(listings))
                await asyncio.sleep(delay_ms / 1000)

            except Exception:
                logger.exception("Failed on page %d", page_num)
                try:
                    await page.close()
                except Exception:
                    pass
                break

        await browser.close()

    logger.info("Scrape complete. Total: %d listings", len(listings))
    return listings


async def _fetch_description(context: BrowserContext, url: str, delay_ms: int) -> str:
    page = await context.new_page()
    try:
        await page.goto(url, wait_until="networkidle", timeout=25_000)
        await asyncio.sleep(delay_ms / 1000 * 0.3)
        el = await page.query_selector("[data-automation='jobAdDetails']")
        return (await el.inner_text()).strip() if el else ""
    except Exception:
        logger.warning("Failed to fetch description from %s", url)
        return ""
    finally:
        await page.close()


async def _extract_article(article, role: str) -> dict | None:
    try:
        title_el = await article.query_selector("[data-automation='jobTitle']")
        title = (await title_el.inner_text()).strip() if title_el else ""
        job_url = await title_el.get_attribute("href") if title_el else ""

        company_links = await article.query_selector_all("a[href$='-jobs']")
        company = ""
        for cl in company_links:
            txt = (await cl.inner_text()).strip()
            if txt:
                company = txt
                break

        location_links = await article.query_selector_all("a[href*='/in-']")
        locations = []
        for ll in location_links:
            txt = (await ll.inner_text()).strip()
            if txt:
                locations.append(txt)

        if not title:
            return None

        return {
            "role_type": role.lower().strip(),
            "title": title,
            "company": company,
            "location": ", ".join(locations),
            "url": f"{BASE_URL}{job_url}" if job_url and job_url.startswith("/") else job_url or "",
            "raw_description": "",
            "scraped_at": datetime.now(UTC).isoformat(),
        }
    except Exception:
        logger.exception("Failed to extract article")
        return None


async def _human_scroll(page, delay_ms: int) -> None:
    for _ in range(4):
        await page.evaluate("window.scrollBy(0, window.innerHeight * 0.7)")
        await asyncio.sleep(delay_ms / 1000 * 0.4)


def _slug(role: str) -> str:
    return role.lower().strip().replace(" ", "-")
