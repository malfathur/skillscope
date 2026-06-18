"""
Database query functions. All SQL lives here.

Functions return plain Python dicts/lists so they are easy to feed into Jinja2
templates and to serialize. No SQL outside this module.
"""

from src import db


def _rows_to_dicts(rs) -> list[dict]:
    cols = rs.columns
    return [dict(zip(cols, row)) for row in rs.rows]


async def get_stats() -> dict:
    """Top-level counts for the landing page / stats strip."""
    listings = await db.execute("SELECT COUNT(*) FROM listings")
    skills = await db.execute("SELECT COUNT(DISTINCT skill) FROM skill_mentions")
    last = await db.execute("SELECT MAX(scraped_at) FROM listings")
    return {
        "total_listings": listings.rows[0][0] or 0,
        "unique_skills": skills.rows[0][0] or 0,
        "last_scraped": last.rows[0][0],
    }


async def get_top_skills(
    role: str | None = None,
    categories: list[str] | None = None,
    limit: int = 20,
) -> list[dict]:
    """
    Return [{skill, category, count, pct}] ordered by demand.
    `count` = number of listings mentioning the skill.
    `pct`   = % of listings (within the role filter) mentioning it.
    """
    where = []
    args: list = []
    if role:
        where.append("role_type = ?")
        args.append(role)
    if categories:
        placeholders = ",".join("?" for _ in categories)
        where.append(f"category IN ({placeholders})")
        args.extend(categories)
    where_sql = f"WHERE {' AND '.join(where)}" if where else ""

    # denominator: distinct listings within the role filter
    denom_where = "WHERE role_type = ?" if role else ""
    denom_args = [role] if role else []
    denom_rs = await db.execute(
        f"SELECT COUNT(DISTINCT id) FROM listings {denom_where}", denom_args
    )
    total = denom_rs.rows[0][0] or 0

    rs = await db.execute(
        f"""
        SELECT skill, category, COUNT(DISTINCT listing_id) AS count
        FROM skill_mentions
        {where_sql}
        GROUP BY skill, category
        ORDER BY count DESC
        LIMIT ?
        """,
        [*args, limit],
    )
    out = _rows_to_dicts(rs)
    for d in out:
        d["pct"] = round(d["count"] / total * 100, 1) if total else 0.0
    return out


async def get_all_skill_data() -> dict[str, list[dict]]:
    """
    Full demand data per role, used by the gap analyzer.
    Returns {role_type: [{skill, category, count, pct}, ...]}.
    """
    roles_rs = await db.execute("SELECT DISTINCT role_type FROM listings")
    roles = [r[0] for r in roles_rs.rows]
    return {role: await get_top_skills(role=role, limit=1000) for role in roles}


async def get_overlap() -> dict:
    """Shared vs role-specific skills between the two roles."""
    rs = await db.execute(
        "SELECT DISTINCT role_type, skill FROM skill_mentions"
    )
    by_role: dict[str, set] = {}
    for role_type, skill in rs.rows:
        by_role.setdefault(role_type, set()).add(skill)

    roles = list(by_role.keys())
    if len(roles) < 2:
        return {"shared": [], "by_role": {r: sorted(s) for r, s in by_role.items()}}

    a, b = roles[0], roles[1]
    shared = sorted(by_role[a] & by_role[b])
    return {
        "shared": shared,
        a: sorted(by_role[a] - by_role[b]),
        b: sorted(by_role[b] - by_role[a]),
    }


async def get_companies(role: str | None = None, limit: int = 10) -> list[dict]:
    """Top hiring companies by listing count."""
    where = "WHERE role_type = ?" if role else ""
    args = [role] if role else []
    rs = await db.execute(
        f"""
        SELECT company, COUNT(*) AS count
        FROM listings
        {where}
        GROUP BY company
        ORDER BY count DESC
        LIMIT ?
        """,
        [*args, limit],
    )
    return _rows_to_dicts(rs)


# --- scrape run tracking ---

async def create_scrape_run(role_type: str, started_at: str) -> int:
    rs = await db.execute(
        "INSERT INTO scrape_runs (role_type, status, started_at) VALUES (?, 'running', ?)",
        [role_type, started_at],
    )
    return rs.last_insert_rowid


async def update_scrape_run(
    run_id: int, status: str, listing_count: int | None, completed_at: str | None
) -> None:
    await db.execute(
        """
        UPDATE scrape_runs
        SET status = ?, listing_count = ?, completed_at = ?
        WHERE id = ?
        """,
        [status, listing_count, completed_at, run_id],
    )


async def get_scrape_runs(limit: int = 10) -> list[dict]:
    rs = await db.execute(
        """
        SELECT id, role_type, listing_count, status, started_at, completed_at
        FROM scrape_runs
        ORDER BY id DESC
        LIMIT ?
        """,
        [limit],
    )
    return _rows_to_dicts(rs)


async def get_scrape_run(run_id: int) -> dict | None:
    rs = await db.execute(
        """
        SELECT id, role_type, listing_count, status, started_at, completed_at
        FROM scrape_runs WHERE id = ?
        """,
        [run_id],
    )
    rows = _rows_to_dicts(rs)
    return rows[0] if rows else None


# --- write paths (used by scrape / extract pipelines) ---

async def insert_listings(listings: list[dict], scrape_run_id: int | None = None) -> list[int]:
    """Insert listing rows, return their new ids in order."""
    ids = []
    for ent in listings:
        rs = await db.execute(
            """
            INSERT INTO listings
                (scrape_run_id, role_type, title, company, location, url,
                 raw_description, scraped_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                scrape_run_id,
                ent.get("role_type"),
                ent.get("title"),
                ent.get("company"),
                ent.get("location"),
                ent.get("url"),
                ent.get("raw_description"),
                ent.get("scraped_at"),
            ],
        )
        ids.append(rs.last_insert_rowid)
    return ids


async def insert_skill_mentions(mentions: list[dict]) -> None:
    for m in mentions:
        await db.execute(
            """
            INSERT INTO skill_mentions (listing_id, role_type, skill, category)
            VALUES (?, ?, ?, ?)
            """,
            [m["listing_id"], m["role_type"], m["skill"], m["category"]],
        )


async def clear_skill_mentions() -> None:
    await db.execute("DELETE FROM skill_mentions")


async def delete_role_data(role_type: str) -> None:
    """Remove a role's listings and skill mentions (used before a fresh scrape)."""
    await db.execute("DELETE FROM skill_mentions WHERE role_type = ?", [role_type])
    await db.execute("DELETE FROM listings WHERE role_type = ?", [role_type])


async def get_listings_for_extraction() -> list[dict]:
    """Return [{id, role_type, raw_description}] for the extractor."""
    rs = await db.execute("SELECT id, role_type, raw_description FROM listings")
    return _rows_to_dicts(rs)
