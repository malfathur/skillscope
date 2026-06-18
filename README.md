# SkillScope

**What skills do AI Engineer and Data Analyst roles in Malaysia actually require?**

SkillScope scrapes live JobStreet Malaysia listings, extracts in-demand skills against a curated 157-skill taxonomy, and serves two things:

- **Skills Demand Dashboard** — skills ranked by share of listings, per role, with category filters and an AI-Engineer-vs-Data-Analyst overlap view.
- **Skill Gap Analyzer** — tick the skills you have and get a demand-weighted match score per role, plus your strengths, highest-impact gaps, and quick wins.

> Runs from a clean clone with **zero setup** — bundled demo data backs every page until you wire up a live database.

## Stack

| Layer | Tool |
|---|---|
| Web framework | FastAPI |
| Templating / interactivity | Jinja2 + HTMX (no SPA build step) |
| Charts | Chart.js |
| Database | Turso (libSQL) |
| Scraper | Playwright (async) |
| Processing | pandas, pyarrow |
| Hosting | Render |
| Lint / test | ruff · pytest |

## Quickstart

```bash
# 1. Install (project + dev tools)
pip install -e ".[dev]"
python -m playwright install chromium

# 2. Run — works immediately on bundled demo data
uvicorn src.main:app --reload
# open http://127.0.0.1:8000
```

That's it for a local demo. The app boots without a database and serves realistic
sample data; the steps below switch it to live data.

## Using live data (Turso)

```bash
# 1. Configure credentials
cp .env.example .env          # fill in TURSO_URL, TURSO_AUTH_TOKEN, ADMIN_SECRET

# 2. Seed Turso from the committed parquet snapshot
python scripts/migrate.py

# 3. (Optional) refresh from a live scrape
python scripts/scrape.py --role "ai engineer" --pages 5 --turso
python scripts/scrape.py --role "data analyst" --pages 5 --turso
python scripts/extract_skills.py --turso
```

Once `TURSO_URL` is set, every page reads from Turso automatically. The admin
panel (`/admin`, HTTP Basic Auth via `ADMIN_SECRET`) can trigger a scrape from
the browser.

## How it works

```
JobStreet MY ──scraper.py──> listings ──extractor.py──> skill_mentions
                              (Turso / parquet)         (keyword match vs taxonomy)
                                       │
          FastAPI (models.py queries) ─┤
                                       ├─ /skills  demand dashboard  (Chart.js)
                                       ├─ /gap     gap analyzer       (gap_engine.py)
                                       └─ /admin   scrape control     (HTMX polling)
```

- `src/extractor.py` and `src/gap_engine.py` are **pure** (no I/O) and unit-tested.
- `src/skills_taxonomy.py` is the single source of truth for skills — add one line to track a new skill everywhere.
- `src/routes/_data.py` is the seam: Turso first, bundled demo data as fallback.

## Project structure

```
src/
  main.py             FastAPI app factory
  db.py               Turso/libSQL connection + schema
  models.py           all SQL queries
  gap_engine.py       pure skill-gap logic
  extractor.py        pure keyword extraction
  skills_taxonomy.py  157-skill taxonomy (edit here)
  scraper.py          Playwright scraper
  routes/             pages.py, api.py, _data.py (DB+fallback), _mock.py (demo data)
  templates/          Jinja2 + HTMX
  static/app.js       Chart.js helpers
scripts/
  scrape.py           CLI scraper (--turso)
  extract_skills.py   raw → skill_mentions (--turso)
  migrate.py          seed Turso from parquet
data/processed/       committed parquet snapshot
tests/                unit tests for pure functions
```

## Testing

```bash
python -m pytest        # unit tests (extractor + gap engine)
python -m ruff check .  # lint
```

## Deployment (Render)

`render.yaml` defines a free-tier web service: it installs Chromium during build
and runs `uvicorn`. Set `TURSO_URL`, `TURSO_AUTH_TOKEN`, and `ADMIN_SECRET` in the
Render dashboard.

## Development process

Built with AI assistance (Claude Code). Architecture, scope decisions, and code
review by Akmal Fathur.

## License

MIT — see [LICENSE](LICENSE).
