# Operations Documentation

Audience: whoever runs, refreshes data for, or deploys SkillScope.

## Local run (demo data, zero setup)
```bash
pip install -e ".[dev]"
python -m playwright install chromium
uvicorn src.main:app --reload     # http://127.0.0.1:8000
```
Boots on bundled demo data with no database.

## Switch to live data (Turso)
```bash
cp .env.example .env              # set TURSO_URL, TURSO_AUTH_TOKEN, ADMIN_SECRET
python scripts/migrate.py         # seed Turso from committed parquet snapshot
```
Once `TURSO_URL` is set, every page reads from Turso automatically.

## Refresh the dataset (scrape)
```bash
python scripts/scrape.py --role "ai engineer" --pages 5 --turso
python scripts/scrape.py --role "data analyst" --pages 5 --turso
python scripts/extract_skills.py --turso
```
Or trigger a scrape from the browser via `/admin` (HTTP Basic Auth, `ADMIN_SECRET`).

## Credentials
| Var | Purpose |
|---|---|
| `TURSO_URL` | libSQL database URL |
| `TURSO_AUTH_TOKEN` | Turso auth token |
| `ADMIN_SECRET` | password for `/admin` (user defaults to `admin`) |

Store real values in a secrets manager / the Render dashboard — never commit `.env`.

## Deployment (Render)
`render.yaml` defines a free-tier web service: installs Chromium at build, runs `uvicorn`.
Set `TURSO_URL`, `TURSO_AUTH_TOKEN`, `ADMIN_SECRET` in the Render dashboard.

## Troubleshooting
| Symptom | Cause | Fix |
|---|---|---|
| Pages show demo data unexpectedly | `TURSO_URL` unset or unreachable | Check env vars; app falls back to demo by design |
| Scrape returns nothing | JobStreet markup changed / blocked | Update selectors in `src/scraper.py`; lower `--pages` |
| `/admin` rejects login | wrong `ADMIN_SECRET` | Reset the env var |
| Chromium missing | Playwright browser not installed | `python -m playwright install chromium` |

## Maintenance cadence
- Re-scrape periodically (monthly) to keep demand current.
- Review the taxonomy as new tools emerge.
- Watch for JobStreet markup changes that break the scraper.
