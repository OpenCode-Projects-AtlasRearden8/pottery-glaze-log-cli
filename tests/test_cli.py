"""End-to-end CLI tests using temporary data directories."""

import json
import os
import tempfile

import pytest

from pottery_glaze_log.cli import main


def _run(args):
    """Run the CLI main function with given args, capturing stdout."""
    import io
    from contextlib import redirect_stdout

    out = io.StringIO()
    old_argv = __import__("sys").argv
    try:
        __import__("sys").argv = ["pottery-glaze-log"] + args
        with redirect_stdout(out):
            main()
    finally:
        __import__("sys").argv = old_argv
    return out.getvalue()


def test_cli_add_recipe(tmp_path):
    data_dir = tmp_path / "data"
    out = _run(["--data-dir", str(data_dir), "add-recipe", "--name", "Celadon",
                "--recipe", "feldspar=40,silica=30,kaolin=20",
                "--cone", "6", "--atmosphere", "reduction",
                "--application", "dipping", "--batch-g", "100"])
    assert "Recipe 'Celadon' added" in out
    # verify record persisted
    records = []
    with open(os.path.join(data_dir, "glaze_log.jsonl")) as f:
        for line in f:
            records.append(json.loads(line.strip()))
    assert len(records) == 1
    assert records[0]["name"] == "Celadon"
    assert records[0]["type"] == "recipe"
    assert records[0]["ingredients"]["feldspar"] == 40.0


def test_cli_add_firing_and_tile(tmp_path):
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    _run(["--data-dir", str(data_dir), "add-recipe", "--name", "Celadon", "--batch-g", "100"])
    _run(["--data-dir", str(data_dir), "add-firing", "--recipe-id", "R",
          "--kiln", "Skutt", "--cone", "6", "--batch-g", "1000"])
    _run(["--data-dir", str(data_dir), "add-tile", "--tile-id", "T1",
          "--recipe-id", "R", "--firing-id", "F",
          "--defect", "crawling", "--notes", "glaze too thick"])
    out = _run(["--data-dir", str(data_dir), "defects", "--tile-id", "T1"])
    assert "crawling" in out
    assert "bisque too dusty/oily" in out


def test_cli_batch(tmp_path):
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    _run(["--data-dir", str(data_dir), "add-recipe", "--name", "Celadon",
          "--recipe", "feldspar=40,silica=30", "--batch-g", "100"])
    out = _run(["--data-dir", str(data_dir), "batch", "--recipe-name", "Celadon",
                "--from", "100", "--to", "5000"])
    assert "Scaling 'Celadon'" in out
    assert "feldspar: 2000.0g" in out
    assert "silica: 1500.0g" in out


def test_cli_export(tmp_path):
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    _run(["--data-dir", str(data_dir), "add-recipe", "--name", "Celadon"])
    out_dir = tmp_path / "out"
    out_dir.mkdir()
    out = _run(["--data-dir", str(data_dir), "export", "--format", "csv",
                "--output", str(out_dir / "log.csv")])
    assert "Exported" in out
    assert "CSV" in out
    assert (out_dir / "log.csv").exists()

    out2 = _run(["--data-dir", str(data_dir), "export", "--format", "markdown",
                "--output", str(out_dir / "log.md")])
    assert "Markdown" in out2
    md = (out_dir / "log.md").read_text()
    assert "# Glaze Log Export" in md


def test_cli_list_empty(tmp_path):
    out = _run(["--data-dir", str(tmp_path / "nonexistent"), "list"])
    assert "No records found" in out