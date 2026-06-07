# SkillScope

Scrapes JobStreet Malaysia for AI Engineer and Data Analyst job listings, extracts in-demand skills via keyword matching, and presents a live Streamlit dashboard for gap analysis.

## Stack

| Layer | Tool |
|---|---|
| Scraper | Playwright (Python) |
| Processing | pandas, pyarrow |
| Dashboard | Streamlit + Plotly |
| Hosting | Streamlit Cloud |
| Lint | ruff |

## Local Setup

```bash
# 1. Install dependencies
pip install -e ".[dev]"
python -m playwright install chromium

# 2. Copy env vars
cp .env.example .env

# 3. Scrape listings
python scripts/scrape.py --role "ai engineer" --pages 5
python scripts/scrape.py --role "data analyst" --pages 5

# 4. Extract skills
python scripts/extract_skills.py

# 5. Run dashboard
streamlit run src/app.py
```

## Project Structure

```
data/
  raw/          # immutable scraped HTML/JSON
  interim/      # intermediate parsed listings
  processed/    # final parquet files read by the dashboard
src/
  scraper.py        # Playwright scraping logic
  parser.py         # HTML → structured listing
  extractor.py      # skill keyword matching
  skills_taxonomy.py  # curated skills list
  app.py            # Streamlit dashboard
scripts/
  scrape.py         # CLI: run scraper
  extract_skills.py # CLI: run extraction pipeline
outputs/
  figures/      # saved chart exports
  tables/       # saved CSV summaries
tests/
reports/        # final deliverables
```

## Environment Variables

See `.env.example` — no secrets required for v1 (public scrape).

## Development Process

Built with AI assistance (Claude Code). Architecture, scope decisions, and code review by Akmal Fathur.
