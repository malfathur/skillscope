from src.extractor import extract_skills_from_text


def test_extracts_python():
    result = extract_skills_from_text("Must know Python and SQL for this role.")
    skills = [r["skill"] for r in result]
    assert "Python" in skills
    assert "SQL" in skills


def test_extracts_llm_alias():
    result = extract_skills_from_text("Experience with large language models required.")
    skills = [r["skill"] for r in result]
    assert "LLM" in skills


def test_no_false_positives():
    result = extract_skills_from_text("We offer a competitive salary and benefits.")
    assert result == []


def test_deduplicates_skill():
    text = "Python python PYTHON is needed."
    result = extract_skills_from_text(text)
    python_hits = [r for r in result if r["skill"] == "Python"]
    assert len(python_hits) == 1
