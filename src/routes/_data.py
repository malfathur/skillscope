"""
Data access for the skills dashboard.

Tries the real DB (src.models); falls back to the Session 3 mock when the DB is
unavailable or empty — mirroring the app's "boot without a database" stance
(see src/main.py lifespan). Return shapes already match src.models, so once
Turso is seeded this layer keeps working unchanged; the fallback simply stops
being hit.
"""

from __future__ import annotations

from src import models

from . import _mock


async def top_skills(role: str, categories: list[str] | None, limit: int) -> list[dict]:
    db_role = None if role == "both" else role
    try:
        data = await models.get_top_skills(role=db_role, categories=categories, limit=limit)
        if data:
            return data
    except Exception:
        pass
    return _mock.get_top_skills(role, categories, limit)


async def companies(role: str, limit: int = 7) -> list[dict]:
    db_role = None if role == "both" else role
    try:
        data = await models.get_companies(role=db_role, limit=limit)
        if data:
            return data
    except Exception:
        pass
    return _mock.get_companies(role, limit)


async def overlap() -> dict:
    """Normalize models.get_overlap() (dynamic role keys) to {shared, only_ai, only_da}."""
    try:
        raw = await models.get_overlap()
        if raw.get("shared") or any(k != "shared" and raw.get(k) for k in raw):
            return {
                "shared": raw.get("shared", []),
                "only_ai": raw.get("ai engineer", []),
                "only_da": raw.get("data analyst", []),
            }
    except Exception:
        pass
    return _mock.get_overlap()


def categories() -> list[str]:
    # Categories are a stable taxonomy property; the mock list mirrors the DB.
    return _mock.all_categories()


async def stats() -> dict:
    """Landing-page stats, normalized to {listings, skills_tracked, last_scraped}."""
    try:
        s = await models.get_stats()
        if s.get("total_listings"):
            return {
                "listings": s["total_listings"],
                "skills_tracked": s["unique_skills"],
                "last_scraped": (s["last_scraped"] or "")[:10] or "—",
            }
    except Exception:
        pass
    return _mock.get_stats()


async def top_skills_preview(n: int = 5) -> dict[str, list[dict]]:
    """Top-N skills per role for the landing page (keys: ai_engineer, data_analyst)."""
    try:
        ai = await models.get_top_skills(role="ai engineer", limit=n)
        da = await models.get_top_skills(role="data analyst", limit=n)
        if ai and da:
            return {"ai_engineer": ai, "data_analyst": da}
    except Exception:
        pass
    return _mock.get_top_skills_preview(n)


async def scrape_runs(limit: int = 10) -> list[dict]:
    try:
        runs = await models.get_scrape_runs(limit=limit)
        if runs:
            return runs
    except Exception:
        pass
    return _mock.get_scrape_runs(limit)


async def all_skill_data() -> dict[str, list[dict]]:
    """Per-role demand for the gap analyzer: {role: [{skill, category, count, pct}]}."""
    try:
        data = await models.get_all_skill_data()
        if data and all(data.get(r) for r in _mock.ROLES):
            return data
    except Exception:
        pass
    return {role: _mock.MOCK_SKILLS[role] for role in _mock.ROLES}
