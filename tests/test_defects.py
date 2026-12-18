"""Tests for defects module."""

from pottery_glaze_log.defects import (
    known_defects,
    detect_keywords,
    flag_defects,
    summarize_defects,
)


def test_known_defects():
    defects = known_defects()
    assert sorted(defects) == [
        "blistering",
        "crawling",
        "crazing",
        "dunting",
        "pinholing",
        "shivering",
    ]


def test_detect_keywords_basic():
    found = detect_keywords("This test had crawling and also pinholing")
    assert set(found) == {"crawling", "pinholing"}


def test_detect_keywords_none():
    assert detect_keywords("everything looked great") == []


def test_detect_keywords_case_insensitive():
    found = detect_keywords("CRAZING observed")
    assert found == ["crazing"]


def test_flag_defects_known():
    guidance = flag_defects(["crawling", "pinholing"])
    assert "crawling" in guidance
    assert "pinholing" in guidance
    assert "crazing" not in guidance


def test_flag_defects_unknown_ignored():
    assert flag_defects(["not-a-defect"]) == {}


def test_flag_defects_empty():
    assert flag_defects([]) == {}


def test_summarize_defects():
    assert "No defects" in summarize_defects([])
    s = summarize_defects(["crawling"])
    assert "crawling" in s