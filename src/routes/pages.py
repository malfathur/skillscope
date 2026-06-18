"""
Full-page Jinja2 routes: `/` (landing), `/skills` (demand dashboard),
`/gap` (gap analyzer), and `/admin` (Basic-Auth scrape control).

All data is read through `src/routes/_data.py`, which queries Turso and falls
back to bundled demo data when no database is configured.
"""

import os
import secrets
from collections import OrderedDict

from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.responses import HTMLResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials

from src.routes import _data  # Session 3: skills dashboard data (models + mock fallback)
from src.skills_taxonomy import SKILLS

router = APIRouter()

# Skills dashboard defaults.
SKILLS_DEFAULT_ROLE = "ai engineer"
SKILLS_DEFAULT_LIMIT = 20
SKILLS_ROLES = [
    {"key": "ai engineer", "label": "AI Engineer"},
    {"key": "data analyst", "label": "Data Analyst"},
    {"key": "both", "label": "Both"},
]

# Admin credentials. ADMIN_SECRET is the password; username defaults to "admin".
ADMIN_USER = os.environ.get("ADMIN_USER", "admin")
ADMIN_PASSWORD = os.environ.get("ADMIN_SECRET", "changeme")


def _templates(request: Request):
    """Pull the shared Jinja2Templates from the app module (avoids circular import)."""
    from src.main import templates

    return templates


# --- Admin auth -------------------------------------------------------------

_basic = HTTPBasic()


def require_admin(credentials: HTTPBasicCredentials = Depends(_basic)) -> str:
    """HTTP Basic Auth gate for the admin panel, keyed on ADMIN_SECRET."""
    user_ok = secrets.compare_digest(credentials.username, ADMIN_USER)
    pass_ok = secrets.compare_digest(credentials.password, ADMIN_PASSWORD)
    if not (user_ok and pass_ok):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid admin credentials",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username


# --- Routes -----------------------------------------------------------------


@router.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return _templates(request).TemplateResponse(
        request,
        "index.html",
        {
            "stats": await _data.stats(),
            "top_skills": await _data.top_skills_preview(5),
        },
    )


@router.get("/admin", response_class=HTMLResponse)
async def admin(request: Request, _: str = Depends(require_admin)):
    # Lazy import avoids the api<->pages circular import at module load.
    from src.routes.api import _scrape_state

    return _templates(request).TemplateResponse(
        request,
        "admin.html",
        {"runs": await _data.scrape_runs(), "scrape": _scrape_state},
    )


# --- Skills demand dashboard (Session 3) ------------------------------------


@router.get("/skills", response_class=HTMLResponse)
async def skills_page(request: Request):
    """Full skills dashboard. Renders the default chart inline; the role tabs,
    category filters, and top-N slider refetch the chart via GET /api/skills."""
    role = SKILLS_DEFAULT_ROLE
    limit = SKILLS_DEFAULT_LIMIT
    cats = _data.categories()

    return _templates(request).TemplateResponse(
        request,
        "skills.html",
        {
            "roles": SKILLS_ROLES,
            "active_role": role,
            "active_limit": limit,
            "categories": cats,
            "selected_cats": cats,
            "chart_data": await _data.top_skills(role, None, limit),
            "companies": await _data.companies(role),
            "overlap": await _data.overlap(),
        },
    )


# --- Gap analyzer (Session 4) -----------------------------------------------


def group_skills_by_category() -> "OrderedDict[str, list[str]]":
    """Group the taxonomy into {category: [skill, ...]}, preserving taxonomy order.

    Drives the gap analyzer's skill picker. Reads only from skills_taxonomy.py,
    so it never hardcodes skill names (CLAUDE.md §5/§6)."""
    grouped: OrderedDict[str, list[str]] = OrderedDict()
    for entry in SKILLS:
        grouped.setdefault(entry["category"], []).append(entry["skill"])
    return grouped


@router.get("/gap", response_class=HTMLResponse)
async def gap_page(request: Request):
    grouped = group_skills_by_category()
    return _templates(request).TemplateResponse(
        request,
        "gap.html",
        {
            "grouped_skills": grouped,
            "skill_count": sum(len(v) for v in grouped.values()),
        },
    )
