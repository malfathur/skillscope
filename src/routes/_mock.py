"""
Bundled demo data — the fallback that makes SkillScope runnable from a clean
clone with no database.

`src/routes/_data.py` queries Turso first and falls back to these helpers when
the DB is unavailable or empty. The dict shapes match `src/models.py` exactly
(e.g. get_top_skills → {"skill", "category", "count", "pct"}), so the app behaves
identically whether served from Turso or from here.
"""

from __future__ import annotations

# Demand per role, pre-sorted by pct desc. role keys match models.py role_type values.
MOCK_SKILLS: dict[str, list[dict]] = {
    "ai engineer": [
        {"skill": "Python", "category": "Programming", "count": 142, "pct": 91.0},
        {"skill": "LLM", "category": "GenAI", "count": 118, "pct": 75.6},
        {"skill": "PyTorch", "category": "ML Framework", "count": 97, "pct": 62.2},
        {"skill": "RAG", "category": "GenAI", "count": 88, "pct": 56.4},
        {"skill": "AWS", "category": "Cloud", "count": 84, "pct": 53.8},
        {"skill": "Docker", "category": "MLOps", "count": 80, "pct": 51.3},
        {"skill": "TensorFlow", "category": "ML Framework", "count": 73, "pct": 46.8},
        {"skill": "LangChain", "category": "ML Framework", "count": 69, "pct": 44.2},
        {"skill": "SQL", "category": "Programming", "count": 66, "pct": 42.3},
        {"skill": "Hugging Face", "category": "ML Framework", "count": 61, "pct": 39.1},
        {"skill": "Kubernetes", "category": "MLOps", "count": 57, "pct": 36.5},
        {"skill": "Vector Database", "category": "GenAI", "count": 54, "pct": 34.6},
        {"skill": "FastAPI", "category": "Web Framework", "count": 49, "pct": 31.4},
        {"skill": "Prompt Engineering", "category": "GenAI", "count": 46, "pct": 29.5},
        {"skill": "NLP", "category": "Analytics", "count": 43, "pct": 27.6},
        {"skill": "Git", "category": "MLOps", "count": 41, "pct": 26.3},
        {"skill": "Fine-tuning", "category": "GenAI", "count": 38, "pct": 24.4},
        {"skill": "GCP", "category": "Cloud", "count": 35, "pct": 22.4},
        {"skill": "Embeddings", "category": "GenAI", "count": 33, "pct": 21.2},
        {"skill": "scikit-learn", "category": "ML Framework", "count": 31, "pct": 19.9},
        {"skill": "MLflow", "category": "MLOps", "count": 28, "pct": 17.9},
        {"skill": "Computer Vision", "category": "Analytics", "count": 26, "pct": 16.7},
        {"skill": "AI Agent", "category": "GenAI", "count": 24, "pct": 15.4},
        {"skill": "Azure", "category": "Cloud", "count": 22, "pct": 14.1},
        {"skill": "Apache Spark", "category": "Data Engineering", "count": 19, "pct": 12.2},
        {"skill": "OpenAI API", "category": "ML Framework", "count": 17, "pct": 10.9},
        {"skill": "Terraform", "category": "MLOps", "count": 14, "pct": 9.0},
        {"skill": "CI/CD", "category": "MLOps", "count": 12, "pct": 7.7},
        {"skill": "Redis", "category": "Infrastructure", "count": 9, "pct": 5.8},
        {"skill": "Airflow", "category": "Data Engineering", "count": 7, "pct": 4.5},
    ],
    "data analyst": [
        {"skill": "SQL", "category": "Programming", "count": 151, "pct": 92.6},
        {"skill": "Excel", "category": "Productivity", "count": 138, "pct": 84.7},
        {"skill": "Python", "category": "Programming", "count": 109, "pct": 66.9},
        {"skill": "Power BI", "category": "Visualization", "count": 102, "pct": 62.6},
        {"skill": "Tableau", "category": "Visualization", "count": 91, "pct": 55.8},
        {"skill": "Statistics", "category": "Analytics", "count": 78, "pct": 47.9},
        {"skill": "pandas", "category": "Data Engineering", "count": 64, "pct": 39.3},
        {"skill": "A/B Testing", "category": "Analytics", "count": 57, "pct": 35.0},
        {"skill": "ETL", "category": "Data Engineering", "count": 52, "pct": 31.9},
        {"skill": "Google Sheets", "category": "Productivity", "count": 49, "pct": 30.1},
        {"skill": "BigQuery", "category": "Database", "count": 44, "pct": 27.0},
        {"skill": "PostgreSQL", "category": "Database", "count": 41, "pct": 25.2},
        {"skill": "Regression", "category": "Analytics", "count": 38, "pct": 23.3},
        {"skill": "Looker", "category": "Visualization", "count": 34, "pct": 20.9},
        {"skill": "NumPy", "category": "Data Engineering", "count": 31, "pct": 19.0},
        {"skill": "Snowflake", "category": "Database", "count": 28, "pct": 17.2},
        {"skill": "dbt", "category": "Data Engineering", "count": 25, "pct": 15.3},
        {"skill": "Time Series", "category": "Analytics", "count": 23, "pct": 14.1},
        {"skill": "Git", "category": "MLOps", "count": 20, "pct": 12.3},
        {"skill": "Matplotlib", "category": "Visualization", "count": 18, "pct": 11.0},
        {"skill": "Clustering", "category": "Analytics", "count": 16, "pct": 9.8},
        {"skill": "Airflow", "category": "Data Engineering", "count": 13, "pct": 8.0},
        {"skill": "Classification", "category": "Analytics", "count": 11, "pct": 6.7},
        {"skill": "AWS", "category": "Cloud", "count": 9, "pct": 5.5},
        {"skill": "Qlik", "category": "Visualization", "count": 7, "pct": 4.3},
    ],
}

# Top hiring companies per role.
MOCK_COMPANIES: dict[str, list[dict]] = {
    "ai engineer": [
        {"company": "Grab", "count": 14},
        {"company": "Shopee", "count": 11},
        {"company": "AirAsia (MOVE)", "count": 9},
        {"company": "Maybank", "count": 8},
        {"company": "Accenture", "count": 7},
        {"company": "Petronas Digital", "count": 6},
        {"company": "Setel", "count": 5},
    ],
    "data analyst": [
        {"company": "Shopee", "count": 17},
        {"company": "Maybank", "count": 13},
        {"company": "CIMB", "count": 12},
        {"company": "Grab", "count": 10},
        {"company": "Lazada", "count": 9},
        {"company": "Petronas", "count": 7},
        {"company": "Nestlé", "count": 6},
    ],
}

ROLES = ["ai engineer", "data analyst"]

# Landing-page stats and admin run history, used as fallback when Turso is empty.
MOCK_STATS = {"listings": 300, "skills_tracked": 157, "last_scraped": "2026-06-07"}

MOCK_RUNS = [
    {
        "id": 2, "role_type": "data analyst", "listing_count": 150,
        "status": "done", "started_at": "2026-06-07 14:02", "completed_at": "2026-06-07 14:19",
    },
    {
        "id": 1, "role_type": "ai engineer", "listing_count": 150,
        "status": "done", "started_at": "2026-06-07 13:30", "completed_at": "2026-06-07 13:48",
    },
]


def get_stats() -> dict:
    return dict(MOCK_STATS)


def get_scrape_runs(limit: int = 10) -> list[dict]:
    return [dict(r) for r in MOCK_RUNS[:limit]]


def get_top_skills_preview(n: int = 5) -> dict[str, list[dict]]:
    """Top-N per role keyed for the landing page (ai_engineer / data_analyst)."""
    return {
        "ai_engineer": MOCK_SKILLS["ai engineer"][:n],
        "data_analyst": MOCK_SKILLS["data analyst"][:n],
    }


def all_categories() -> list[str]:
    """Sorted unique category list across both roles (mirrors models.py behaviour)."""
    cats = {d["category"] for role in MOCK_SKILLS.values() for d in role}
    return sorted(cats)


def get_top_skills(role: str, category: list[str] | None, limit: int) -> list[dict]:
    """Mock of models.get_top_skills(). role='both' merges by max pct across roles."""
    if role == "both":
        merged: dict[str, dict] = {}
        for r in ROLES:
            for d in MOCK_SKILLS[r]:
                cur = merged.get(d["skill"])
                if cur is None or d["pct"] > cur["pct"]:
                    merged[d["skill"]] = dict(d)
        rows = sorted(merged.values(), key=lambda x: x["pct"], reverse=True)
    else:
        rows = list(MOCK_SKILLS.get(role, []))

    if category:
        cats = set(category)
        rows = [d for d in rows if d["category"] in cats]
    return rows[:limit]


def get_companies(role: str, limit: int = 7) -> list[dict]:
    """Mock of models.get_companies()."""
    if role == "both":
        merged: dict[str, int] = {}
        for r in ROLES:
            for c in MOCK_COMPANIES[r]:
                merged[c["company"]] = merged.get(c["company"], 0) + c["count"]
        rows = [{"company": k, "count": v} for k, v in merged.items()]
        rows.sort(key=lambda x: x["count"], reverse=True)
        return rows[:limit]
    return MOCK_COMPANIES.get(role, [])[:limit]


def get_overlap() -> dict:
    """Mock of models.get_overlap(): shared vs role-specific skills."""
    a = {d["skill"] for d in MOCK_SKILLS["ai engineer"]}
    b = {d["skill"] for d in MOCK_SKILLS["data analyst"]}
    return {
        "shared": sorted(a & b),
        "only_ai": sorted(a - b),
        "only_da": sorted(b - a),
    }
