"""
Turso / libSQL connection layer.

A single lazily-created async client is shared across the app. All SQL lives in
models.py — this module only manages the connection and schema.

Env vars (loaded from .env):
    TURSO_URL         e.g. libsql://skillscope-you.turso.io
    TURSO_AUTH_TOKEN  Turso auth token
"""

import os

import libsql_client
from dotenv import load_dotenv

load_dotenv()

_client: libsql_client.Client | None = None


def _config() -> tuple[str, str | None]:
    url = os.environ.get("TURSO_URL")
    token = os.environ.get("TURSO_AUTH_TOKEN")
    if not url:
        raise RuntimeError("TURSO_URL not set — add it to .env")
    return url, token


def get_client() -> libsql_client.Client:
    """Return the shared async libSQL client, creating it on first use."""
    global _client
    if _client is None:
        url, token = _config()
        _client = libsql_client.create_client(url=url, auth_token=token)
    return _client


async def execute(stmt: str, args: list | None = None) -> libsql_client.ResultSet:
    return await get_client().execute(stmt, args or [])


async def batch(statements: list) -> list[libsql_client.ResultSet]:
    return await get_client().batch(statements)


async def close() -> None:
    global _client
    if _client is not None:
        await _client.close()
        _client = None


SCHEMA = [
    """
    CREATE TABLE IF NOT EXISTS scrape_runs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        role_type TEXT NOT NULL,
        listing_count INTEGER,
        status TEXT DEFAULT 'running',
        started_at TEXT NOT NULL,
        completed_at TEXT
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS listings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        scrape_run_id INTEGER REFERENCES scrape_runs(id),
        role_type TEXT NOT NULL,
        title TEXT,
        company TEXT,
        location TEXT,
        url TEXT,
        raw_description TEXT,
        scraped_at TEXT NOT NULL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS skill_mentions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        listing_id INTEGER REFERENCES listings(id),
        role_type TEXT NOT NULL,
        skill TEXT NOT NULL,
        category TEXT NOT NULL
    )
    """,
    "CREATE INDEX IF NOT EXISTS idx_listings_role ON listings(role_type)",
    "CREATE INDEX IF NOT EXISTS idx_mentions_role ON skill_mentions(role_type)",
    "CREATE INDEX IF NOT EXISTS idx_mentions_listing ON skill_mentions(listing_id)",
]


async def init_schema() -> None:
    """Create tables and indexes if they don't exist."""
    for stmt in SCHEMA:
        await execute(stmt)
