"""Unit tests for the pure gap analysis logic."""

from src.gap_engine import analyze_gap, analyze_role

DEMAND = {
    "ai engineer": [
        {"skill": "Python", "category": "Programming", "count": 120, "pct": 80.0},
        {"skill": "LLM", "category": "GenAI", "count": 90, "pct": 60.0},
        {"skill": "Docker", "category": "MLOps", "count": 60, "pct": 40.0},
        {"skill": "PyTorch", "category": "ML Framework", "count": 45, "pct": 30.0},
        {"skill": "Kubernetes", "category": "MLOps", "count": 30, "pct": 20.0},
    ],
    "data analyst": [
        {"skill": "SQL", "category": "Programming", "count": 130, "pct": 85.0},
        {"skill": "Python", "category": "Programming", "count": 100, "pct": 65.0},
        {"skill": "Tableau", "category": "Visualization", "count": 70, "pct": 45.0},
    ],
}


def test_empty_demand_returns_zero():
    gap = analyze_role(["Python"], [])
    assert gap.match_pct == 0.0
    assert gap.strengths == []


def test_no_user_skills_zero_match():
    result = analyze_gap([], DEMAND)
    assert result["ai engineer"].match_pct == 0.0
    assert len(result["ai engineer"].critical_gaps) == 5


def test_strengths_and_match():
    result = analyze_gap(["Python", "Docker"], DEMAND)
    ai = result["ai engineer"]
    have_skills = {s["skill"] for s in ai.strengths}
    assert have_skills == {"Python", "Docker"}
    # demand-weighted: (80 + 40) / (80+60+40+30+20) = 120/230 ≈ 52.2
    assert ai.match_pct == 52.2


def test_critical_gaps_are_top_missing():
    result = analyze_gap(["Python"], DEMAND)
    ai = result["ai engineer"]
    gap_skills = [g["skill"] for g in ai.critical_gaps]
    # highest-demand missing skill should be first
    assert gap_skills[0] == "LLM"
    assert "Python" not in gap_skills


def test_quick_wins_in_known_categories():
    # user knows Docker (MLOps) → Kubernetes (MLOps) should be a quick win
    result = analyze_gap(["Docker"], DEMAND)
    ai = result["ai engineer"]
    qw_skills = {q["skill"] for q in ai.quick_wins}
    assert "Kubernetes" in qw_skills


def test_case_insensitive_matching():
    result = analyze_gap(["python", "DOCKER"], DEMAND)
    assert result["ai engineer"].match_pct == 52.2


def test_all_roles_present():
    result = analyze_gap(["Python"], DEMAND)
    assert set(result.keys()) == {"ai engineer", "data analyst"}
