# Changelog

All notable changes to this project will be documented in this file.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)

## [Unreleased]

### Added
- **v2 dynamic app** — rebuilt from static Streamlit to FastAPI + Jinja2 + HTMX + Chart.js.
- Skills Demand Dashboard with role tabs, category filters, top-N slider, and role overlap view.
- Skill Gap Analyzer — demand-weighted match score, strengths, critical gaps, and quick wins.
- Turso (libSQL) database layer (`db.py`, `models.py`) with graceful fallback to bundled demo data.
- Admin panel (`/admin`) with HTTP Basic Auth and live scrape control via HTMX polling.
- `--turso` flag on `scrape.py` and `extract_skills.py`; `migrate.py` to seed Turso from parquet.
- Render deployment config (`render.yaml`).
- Unit tests for the pure gap engine.

### Changed
- Scraping pipeline can now write directly to Turso, not just parquet.

### Removed
- Streamlit and Plotly dependencies (replaced by FastAPI stack).

## [0.1.0]

### Added
- Initial project scaffold — Playwright scraper, keyword extractor, Streamlit dashboard, 300 listings.
