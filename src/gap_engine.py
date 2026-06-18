"""
Skill gap analysis — pure functions, no I/O.

Given a user's selected skills and the market demand data (skill frequencies
per role), compute how well the user matches each role and what they should
learn next.

`skill_data` shape (one entry per skill per role):
    {
        "ai engineer": [
            {"skill": "Python", "category": "Programming", "count": 120, "pct": 80.0},
            ...
        ],
        "data analyst": [...],
    }
"""

from dataclasses import dataclass, field


@dataclass
class RoleGap:
    role: str
    match_pct: float                      # demand-weighted coverage, 0-100
    strengths: list[dict] = field(default_factory=list)      # skills user has, in demand
    critical_gaps: list[dict] = field(default_factory=list)  # top missing by demand
    quick_wins: list[dict] = field(default_factory=list)     # missing, but in a category user knows


def _normalize(skills: list[str]) -> set[str]:
    return {s.strip().lower() for s in skills if s and s.strip()}


def analyze_role(
    user_skills: list[str],
    demand: list[dict],
    top_n: int = 5,
) -> RoleGap:
    """Analyze gap for a single role given its demand list."""
    have = _normalize(user_skills)
    role_name = ""  # filled by caller via analyze_gap

    if not demand:
        return RoleGap(role=role_name, match_pct=0.0)

    total_demand = sum(d["pct"] for d in demand)
    have_demand = sum(d["pct"] for d in demand if d["skill"].lower() in have)
    match_pct = round(have_demand / total_demand * 100, 1) if total_demand else 0.0

    strengths = [
        d for d in sorted(demand, key=lambda x: x["pct"], reverse=True)
        if d["skill"].lower() in have
    ]

    missing = [
        d for d in sorted(demand, key=lambda x: x["pct"], reverse=True)
        if d["skill"].lower() not in have
    ]
    critical_gaps = missing[:top_n]

    # quick wins: missing skills in categories the user already has a foothold in
    user_categories = {d["category"] for d in demand if d["skill"].lower() in have}
    quick_wins = [d for d in missing if d["category"] in user_categories][:top_n]

    return RoleGap(
        role=role_name,
        match_pct=match_pct,
        strengths=strengths,
        critical_gaps=critical_gaps,
        quick_wins=quick_wins,
    )


def analyze_gap(
    user_skills: list[str],
    skill_data: dict[str, list[dict]],
    top_n: int = 5,
) -> dict[str, RoleGap]:
    """
    Analyze the user's skill gap across all roles in skill_data.
    Returns {role_name: RoleGap}.
    """
    results: dict[str, RoleGap] = {}
    for role, demand in skill_data.items():
        gap = analyze_role(user_skills, demand, top_n=top_n)
        gap.role = role
        results[role] = gap
    return results
