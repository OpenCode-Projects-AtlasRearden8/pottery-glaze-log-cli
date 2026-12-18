"""Tests for export module."""

import csv
import os
import tempfile

from pottery_glaze_log.export import export_csv, export_markdown


def test_export_csv(tmp_path):
    records = [
        {"type": "recipe", "id": "R1", "name": "Celadon", "cone": 6},
        {"type": "firing", "id": "F1", "recipe_id": "R1", "kiln": "Skutt", "cone": 6},
    ]
    out = tmp_path / "out.csv"
    export_csv(records, str(out))
    assert out.exists()
    with open(out, newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    assert len(rows) == 2
    assert rows[0]["type"] == "recipe"
    assert rows[1]["type"] == "firing"


def test_export_csv_empty(tmp_path):
    out = tmp_path / "empty.csv"
    export_csv([], str(out))
    with open(out) as f:
        assert f.read() == ""


def test_export_markdown(tmp_path):
    records = [
        {"type": "recipe", "id": "R1", "name": "Celadon", "cone": 6},
        {"type": "firing", "id": "F1", "recipe_id": "R1", "kiln": "Skutt", "cone": 6},
    ]
    out = tmp_path / "out.md"
    export_markdown(records, str(out))
    assert out.exists()
    text = out.read_text()
    assert "# Glaze Log Export" in text
    assert "R1" in text
    assert "Celadon" in text


def test_export_markdown_empty(tmp_path):
    out = tmp_path / "empty.md"
    export_markdown([], str(out))
    text = out.read_text()
    assert "# Glaze Log Export (no records)" in text