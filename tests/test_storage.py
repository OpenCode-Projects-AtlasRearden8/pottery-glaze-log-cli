"""Tests for storage module."""

import json
import os
import tempfile

from pottery_glaze_log.storage import (
    records_path,
    load_records,
    append_record,
    ensure_data_dir,
    data_dir_option,
)


def test_data_dir_option():
    assert data_dir_option(None) == "data"
    assert data_dir_option("") == "data"
    assert data_dir_option("/custom") == "/custom"


def test_records_path():
    assert records_path("mydir") == os.path.join("mydir", "glaze_log.jsonl")


def test_ensure_data_dir(tmp_path):
    d = tmp_path / "store"
    ensure_data_dir(str(d))
    assert d.exists()
    assert d.is_dir()


def test_load_records_empty(tmp_path):
    d = tmp_path / "data"
    ensure_data_dir(str(d))
    assert load_records(str(d)) == []


def test_append_and_load(tmp_path):
    d = tmp_path / "data"
    ensure_data_dir(str(d))
    rec1 = {"type": "recipe", "id": "R1", "name": "Celadon"}
    rec2 = {"type": "firing", "id": "F1", "recipe_id": "R1"}
    append_record(str(d), rec1)
    append_record(str(d), rec2)
    loaded = load_records(str(d))
    assert len(loaded) == 2
    assert loaded[0] == rec1
    assert loaded[1] == rec2


def test_load_records_skips_bad_lines(tmp_path):
    d = tmp_path / "data"
    ensure_data_dir(str(d))
    p = records_path(str(d))
    with open(p, "w") as f:
        f.write('{"a": 1}\n')
        f.write("not json\n")
        f.write('{"b": 2}\n')
    loaded = load_records(str(d))
    assert len(loaded) == 2
    assert loaded[0] == {"a": 1}
    assert loaded[1] == {"b": 2}