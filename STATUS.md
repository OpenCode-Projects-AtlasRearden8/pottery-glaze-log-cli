# STATUS

## What was built

A local-first Python CLI for ceramic artists to log glaze tests, firing cycles, and tile results, plus batch adjustments, defect flagging, CSV/Markdown export, and optional local-LLM troubleshooting.

Package layout:

- `pottery_glaze_log/__init__.py` — package marker, version 0.1.0
- `pottery_glaze_log/models.py` — Recipe, FiringCycle, TileResult dataclasses
- `pottery_glaze_log/storage.py` — JSONL-backed append/load storage with corrupt-line tolerance
- `pottery_glaze_log/calculations.py` — recipe batch scaling, batch percentages, adjustment diffs
- `pottery_glaze_log/defects.py` — defect keyword detection and plain-English troubleshooting guidance
- `pottery_glaze_log/export.py` — CSV and Markdown export
- `pottery_glaze_log/cli.py` — argparse CLI with subcommands
- `pottery_glaze_log/ollama.py` — configurable OpenAI-compatible/Ollama endpoint troubleshooting
- `pyproject.toml` — pip packaging with `pottery-glaze-log` console script entry point

## CLI commands

```
pottery-glaze-log add-recipe --name NAME --recipe INGREDIENTS [--cone N] [--atmosphere A] [--application A] [--batch-g N]
pottery-glaze-log add-firing --recipe-id ID --kiln K [--cone N] [--atmosphere A] [--batch-g N] [--date D]
pottery-glaze-log add-tile --tile-id ID --recipe-id ID --firing-id ID [--defect D] [--notes T]
pottery-glaze-log list
pottery-glaze-log batch --recipe-name NAME --from N --to N
pottery-glaze-log defects --tile-id ID
pottery-glaze-log export --format csv|markdown --output PATH
pottery-glaze-log troubleshoot --tile-id ID --cone N [--defect D] [--endpoint URL]
```

Data is stored in `./data/glaze_log.jsonl` by default; `--data-dir` overrides it.

## How to run

```bash
# Install
pip install -e .

# Or run directly
python3 -m pottery_glaze_log.cli --data-dir my_data add-recipe --name "Celadon" \
  --recipe "feldspar=40,silica=30" --cone 6 --batch-g 100

python3 -m pottery_glaze_log.cli --data-dir my_data list

# Scale a recipe
python3 -m pottery_glaze_log.cli --data-dir my_data batch --recipe-name "Celadon" --from 100 --to 5000
```

The optional troubleshooting endpoint defaults to Ollama (`http://localhost:11434`). Override with `--endpoint` or set `OLLAMA_URL`. If unreachable, built-in local guidance is used.

## Verification results

- `python3 -m pytest` — 38 tests pass (storage, calculations, defects, export, CLI integration, ollama configuration)
- CLI end-to-end commands verified: add-recipe, add-firing, add-tile, list, batch, defects, export (csv + markdown), troubleshoot
- `python3 --version` — Python 3.13.5
- `pytest --version` — pytest 9.1.1
- No dependencies beyond Python standard library
- No API keys, secrets, or personal data in any file
- No .github/workflows files present
- `pyproject.toml` validates as valid TOML

## Known gaps

- Console-script entry point (`pottery-glaze-log`) requires `pip install -e .`; otherwise invoke via `python3 -m pottery_glaze_log.cli`
- `troubleshoot` falls back to local printed guidance when the LLM endpoint is unreachable
- Records are stored in JSONL; no SQLite or structured query support beyond filtering in Python
