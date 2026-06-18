# Technical Documentation

Audience: engineers maintaining or extending SkillScope.

## Architecture

```
JobStreet MY ──scraper.py──> listings ──extractor.py──> skill_mentions
                              (Turso / parquet)         (keyword match vs taxonomy)
                                       │
          FastAPI (models.py queries) ─┤
                                       ├─ /skills  demand dashboard (Chart.js)
                                       ├─ /gap     gap analyzer (gap_engine.py)
                                       └─ /admin   scrape control (HTMX polling)
```

Key design seams:
- `src/extractor.py` and `src/gap_engine.py` are **pure** (no I/O) and unit-tested.
- `src/skills_taxonomy.py` — single source of truth (157 skills); add one line to track a skill everywhere.
- `src/routes/_data.py` — the data seam: **Turso first, bundled demo data as fallback**, so the
  app always renders.

## Stack
FastAPI · Jinja2 + HTMX (no SPA build) · Chart.js · Turso (libSQL) · Playwright (async scraper)
· pandas/pyarrow · Render hosting · ruff + pytest.

## Module map
| File | Responsibility |
|---|---|
| `src/main.py` | FastAPI app factory |
| `src/db.py` | Turso/libSQL connection + schema |
| `src/models.py` | all SQL queries |
| `src/gap_engine.py` | pure skill-gap scoring logic |
| `src/extractor.py` | pure keyword extraction vs taxonomy |
| `src/skills_taxonomy.py` | the 157-skill taxonomy |
| `src/scraper.py` | Playwright scraper |
| `src/routes/pages.py`, `api.py` | page + API routes |
| `src/routes/_data.py`, `_mock.py` | DB access with demo fallback |

## Data flow
1. `scrape.py` pulls listings → stored in Turso (or parquet snapshot).
2. `extract_skills.py` runs the extractor → `skill_mentions` keyed to taxonomy skills.
3. `models.py` aggregates demand; `gap_engine.py` scores a user's skill set.
4. FastAPI renders Jinja/HTMX pages; Chart.js draws the charts.

## Data model
- `listings` — scraped job posts (role, text, scraped_at).
- `skill_mentions` — one row per (listing, skill) match.
- Demand = share of listings mentioning a skill, per role.

## Testing
```bash
python -m pytest        # extractor + gap engine (pure functions)
python -m ruff check .
```
Pure-function design makes the core logic fully unit-testable without a DB or network.

## Extending
- New skill → add a line in `skills_taxonomy.py`.
- New role → parametrise the scraper + add to demand queries.
- New data source → implement behind the `_data.py` seam so the fallback still holds.
