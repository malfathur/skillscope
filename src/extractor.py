"""
Skill extraction via keyword matching against skills_taxonomy.
Pure functions — no I/O.
"""

import re

import pandas as pd

from src.skills_taxonomy import SKILLS


def extract_skills_from_text(text: str) -> list[dict]:
    """Return list of matched skills from a job description string."""
    text_lower = text.lower()
    matches = []
    for entry in SKILLS:
        for alias in entry["aliases"]:
            if re.search(alias, text_lower, re.IGNORECASE):
                matches.append({"skill": entry["skill"], "category": entry["category"]})
                break  # one match per skill entry is enough
    return matches


def build_skill_mentions(listings_df: pd.DataFrame) -> pd.DataFrame:
    """
    Given a DataFrame with columns [id, role_type, raw_description],
    return a long-form DataFrame of (id, role_type, skill, category).
    """
    rows = []
    for _, row in listings_df.iterrows():
        skills = extract_skills_from_text(row["raw_description"])
        for s in skills:
            rows.append({
                "listing_id": row["id"],
                "role_type": row["role_type"],
                "skill": s["skill"],
                "category": s["category"],
            })
    return pd.DataFrame(rows, columns=["listing_id", "role_type", "skill", "category"])


def compute_frequency(skill_mentions: pd.DataFrame, role: str | None = None) -> pd.DataFrame:
    """
    Return skill frequency as a DataFrame with columns [skill, category, count, pct].
    Optionally filter by role_type.
    """
    df = skill_mentions if role is None else skill_mentions[skill_mentions["role_type"] == role]
    total_listings = df["listing_id"].nunique()
    if total_listings == 0:
        return pd.DataFrame(columns=["skill", "category", "count", "pct"])

    freq = (
        df.groupby(["skill", "category"])["listing_id"]
        .nunique()
        .reset_index(name="count")
        .sort_values("count", ascending=False)
    )
    freq["pct"] = (freq["count"] / total_listings * 100).round(1)
    return freq
