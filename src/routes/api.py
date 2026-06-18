"""
HTMX partial endpoints.

    GET  /api/skills        — demand chart + company breakdown for role/filters
    POST /api/gap           — skill-gap analysis results
    POST /api/scrape        — kick off a background scrape, return a status badge
    GET  /api/scrape/status — poll current scrape state (badge self-polls every 3s)

Scrapes run the real Playwright → Turso pipeline when a database is configured,
and fall back to a short simulation otherwise so the admin UI stays demoable.
"""

import asyncio
from datetime import datetime

from fastapi import APIRouter, Depends, Form, Query, Request
from fastapi.responses import HTMLResponse

from src import gap_engine
from src.routes import _data, _mock
from src.routes.pages import require_admin

router = APIRouter(prefix="/api")

# Role display metadata for the gap results. Keys match _mock / models role names.
# Full Tailwind class strings (not interpolated) so the CDN build picks them up.
GAP_ROLE_META = {
    "ai engineer": {
        "label": "AI Engineer",
        "card": "border-blue-200 bg-blue-50",
        "text": "text-blue-700",
        "bar": "bg-blue-600",
    },
    "data analyst": {
        "label": "Data Analyst",
        "card": "border-emerald-200 bg-emerald-50",
        "text": "text-emerald-700",
        "bar": "bg-emerald-600",
    },
}


def _templates(request: Request):
    from src.main import templates

    return templates


# In-memory scrape state. Single-worker assumption (free tier); fine for v2.
_scrape_state: dict = {"status": "idle", "role": None, "count": 0, "started_at": None}


async def _simulate_scrape() -> None:
    """Stand-in used when Turso isn't configured, so the admin UI is demoable."""
    await asyncio.sleep(6)
    _scrape_state.update(status="done", count=150)


async def _run_scrape(role: str) -> None:
    """Real pipeline: scrape JobStreet → Turso listings → extract skill_mentions.

    Replaces that role's existing rows so repeated scrapes don't double-count.
    Falls back to a simulation when Turso isn't configured (local/demo use)."""
    import os

    if not os.environ.get("TURSO_URL"):
        await _simulate_scrape()
        return

    from datetime import UTC, datetime

    from src import db, models
    from src.extractor import extract_skills_from_text
    from src.scraper import scrape_listings

    try:
        await db.init_schema()
        now = datetime.now(UTC).isoformat()
        run_id = await models.create_scrape_run(role, now)

        listings = await scrape_listings(role=role, max_pages=5)
        for ent in listings:
            ent.setdefault("role_type", role)
            ent.setdefault("scraped_at", now)

        await models.delete_role_data(role)
        ids = await models.insert_listings(listings, scrape_run_id=run_id)

        mentions = []
        for lid, ent in zip(ids, listings):
            for s in extract_skills_from_text(ent.get("raw_description") or ""):
                mentions.append({
                    "listing_id": lid, "role_type": role,
                    "skill": s["skill"], "category": s["category"],
                })
        await models.insert_skill_mentions(mentions)
        await models.update_scrape_run(
            run_id, "done", len(listings), datetime.now(UTC).isoformat()
        )
        _scrape_state.update(status="done", count=len(listings))
    except Exception:
        _scrape_state.update(status="failed", count=0)


@router.post("/scrape", response_class=HTMLResponse)
async def start_scrape(
    request: Request,
    role: str = Form(...),
    _: str = Depends(require_admin),
):
    if _scrape_state["status"] != "running":
        # Set running state up front so the returned badge reflects it immediately,
        # before the background task gets a chance to run.
        _scrape_state.update(status="running", role=role, count=0, started_at=datetime.now())
        asyncio.create_task(_run_scrape(role))
    return _status_partial(request)


@router.get("/scrape/status", response_class=HTMLResponse)
async def scrape_status(request: Request, _: str = Depends(require_admin)):
    return _status_partial(request)


def _status_partial(request: Request) -> HTMLResponse:
    return _templates(request).TemplateResponse(
        request, "partials/scrape_status.html", {"scrape": _scrape_state}
    )


# --- Skills demand dashboard (Session 3) ------------------------------------


@router.get("/skills", response_class=HTMLResponse)
async def skills_partial(
    request: Request,
    role: str = "ai engineer",
    category: list[str] | None = Query(default=None),
    limit: int = 20,
):
    """Return the chart + company partial for the current role/category/limit.

    Driven by the role tabs, category checkboxes, and top-N slider on /skills."""
    return _templates(request).TemplateResponse(
        request,
        "partials/skills_chart.html",
        {
            "chart_data": await _data.top_skills(role, category, limit),
            "companies": await _data.companies(role),
            "role": role,
        },
    )


# --- Gap analyzer (Session 4) -----------------------------------------------


@router.post("/gap", response_class=HTMLResponse)
async def analyze_gap(request: Request, skills: list[str] = Form(default=[])):
    """Compute the user's skill gap and return the results partial.

    Uses the pure gap_engine against per-role demand data from _data (real Turso
    when seeded, mock otherwise)."""
    selected = [s for s in skills if s.strip()]

    skill_data = await _data.all_skill_data()
    results = gap_engine.analyze_gap(selected, skill_data)

    cards = [
        {"gap": results[role], **GAP_ROLE_META[role]}
        for role in _mock.ROLES
        if role in results
    ]
    return _templates(request).TemplateResponse(
        request,
        "partials/gap_results.html",
        {"cards": cards, "selected_count": len(selected)},
    )
