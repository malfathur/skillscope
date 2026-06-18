"""
SkillScope v2 — FastAPI application factory.

Serves the landing page, skills demand dashboard, gap analyzer, and admin panel.
Pages are rendered with Jinja2; interactive bits are HTMX partials. Charts are
Chart.js (client-side). The DB layer (src/db.py) is Turso/libSQL.

Run locally:
    uvicorn src.main:app --reload
"""

import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

log = logging.getLogger("skillscope")

BASE_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"

# Shared Jinja2 environment, imported by route modules.
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialise the DB schema on startup; close the client on shutdown.

    The app shell must boot even without a configured database (e.g. local UI
    work before Turso is wired up), so connection failures are logged, not fatal.
    """
    try:
        from src import db

        await db.init_schema()
        log.info("Turso schema ready")
    except Exception as exc:  # noqa: BLE001 — startup must not hard-fail on DB
        log.warning("DB unavailable at startup (%s) — running with mock data", exc)

    yield

    try:
        from src import db

        await db.close()
    except Exception:  # noqa: BLE001
        pass


def create_app() -> FastAPI:
    app = FastAPI(title="SkillScope", lifespan=lifespan)

    STATIC_DIR.mkdir(exist_ok=True)
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

    # Imported here (not at module top) so route modules can pull `templates`
    # from this module without a circular import.
    from src.routes import api, pages

    app.include_router(pages.router)
    app.include_router(api.router)

    return app


app = create_app()
