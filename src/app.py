"""
Streamlit dashboard — JobStreet Skills Intelligence.
Reads from data/processed/. Run with: streamlit run src/app.py
"""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA_DIR = Path(__file__).parent.parent / "data" / "processed"
LISTINGS_PATH = DATA_DIR / "listings.parquet"
MENTIONS_PATH = DATA_DIR / "skill_mentions.parquet"

st.set_page_config(page_title="JobStreet Skills Intelligence", layout="wide")
st.title("JobStreet MY — Skills Intelligence")
st.caption("Malaysia job market snapshot · AI Engineer vs Data Analyst")


@st.cache_data
def load_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    listings = pd.read_parquet(LISTINGS_PATH)
    mentions = pd.read_parquet(MENTIONS_PATH)
    return listings, mentions


if not LISTINGS_PATH.exists():
    st.error("No data found. Run `python scripts/scrape.py` then `python scripts/extract_skills.py` first.")  # noqa: E501
    st.stop()

listings, mentions = load_data()

# --- Sidebar filters ---
st.sidebar.header("Filters")
roles = sorted(mentions["role_type"].unique())
selected_roles = st.sidebar.multiselect("Role", roles, default=roles)
categories = sorted(mentions["category"].unique())
selected_cats = st.sidebar.multiselect("Skill category", categories, default=categories)
top_n = st.sidebar.slider("Top N skills", 10, 40, 20)

filtered = mentions[
    mentions["role_type"].isin(selected_roles) & mentions["category"].isin(selected_cats)
]

# --- Summary metrics ---
col1, col2, col3 = st.columns(3)
col1.metric("Total listings", len(listings[listings["role_type"].isin(selected_roles)]))
col2.metric("Unique skills found", filtered["skill"].nunique())
col3.metric("Roles shown", len(selected_roles))

st.divider()

# --- Top skills per role ---
st.subheader("Top Skills by Role")

for role in selected_roles:
    role_df = filtered[filtered["role_type"] == role]
    total = listings[listings["role_type"] == role].shape[0]
    if total == 0:
        continue

    freq = (
        role_df.groupby(["skill", "category"])["listing_id"]
        .nunique()
        .reset_index(name="count")
        .sort_values("count", ascending=False)
        .head(top_n)
    )
    freq["pct"] = (freq["count"] / total * 100).round(1)

    fig = px.bar(
        freq,
        x="pct",
        y="skill",
        color="category",
        orientation="h",
        labels={"pct": "% of listings", "skill": ""},
        title=f"{role.title()} — Top {top_n} skills ({total} listings)",
        height=max(400, top_n * 22),
    )
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig, width="stretch")

st.divider()

# --- Overlap analysis ---
if len(selected_roles) == 2:
    st.subheader("Skill Overlap")
    role_a, role_b = selected_roles[0], selected_roles[1]

    skills_a = set(filtered[filtered["role_type"] == role_a]["skill"])
    skills_b = set(filtered[filtered["role_type"] == role_b]["skill"])
    shared = skills_a & skills_b
    only_a = skills_a - skills_b
    only_b = skills_b - skills_a

    c1, c2, c3 = st.columns(3)
    c1.metric(f"Only in {role_a.title()}", len(only_a))
    c2.metric("Shared", len(shared))
    c3.metric(f"Only in {role_b.title()}", len(only_b))

    with st.expander("Shared skills"):
        st.write(sorted(shared))

st.divider()

# --- Raw data ---
with st.expander("Raw listings"):
    st.dataframe(
        listings[listings["role_type"].isin(selected_roles)][
            ["role_type", "title", "company", "location", "scraped_at"]
        ],
        width="stretch",
    )
