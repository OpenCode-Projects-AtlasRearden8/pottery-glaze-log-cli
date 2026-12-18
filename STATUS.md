# STATUS

## What was built

A local-first Python CLI for ceramic artists to log glaze tests, firing cycles, and tile results.

Package layout:

- `pottery_glaze_log/__init__.py` — package marker, version 0.1.0
- `pottery_glaze_log/models.py` — Recipe, FiringCycle, TileResult dataclasses
- `pottery_glaze_log/storage.py` — JSONL-backed append/load storage
- `pottery_glaze_log/calculations.py` — recipe batch scaling, percentages, diffs
- `pottery_glaze_log/defects.py` — defect keyword detection and troubleshooting guidance
- `pottery_glaze_log/export.py` — CSV and Markdown export
- `pottery_glaze_log/cli.py` — argparse CLI with subcommands
- `pottery_glaze_log/ollama.py` — optional OpenAI-compatible/Ollama troubleshooting

## CLI commands

```
pottery-glaze-log add-recipe --name NAME --recipe INGREDIENTS --cone N --atmosphere A --application A --batch-g N
pottery-glaze-log add-firing --recipe-id ID --kiln K --cone N --atmosphere A --batch-g N --date D
pottery-glaze-log add-tile --tile-id ID --recipe-id ID --firing-id ID --defect D --notes T
pottery-glaze-log list
pottery-glaze-log batch --recipe-name NAME --from N --to N
pottery-glaze-log defects --tile-id ID
pottery-glaze-log export --format csv|markdown --output PATH
pottery-glaze-log troubleshoot --tile-id ID --cone N [--defect D]
```

Data is stored in `./data/glaze_log.jsonl` by default; `--data-dir` overrides it.

## How to run

```bash
# From the project folder
pip install -e .

# Or run directly
python3 -m pottery_glaze_log.cli --data-dir my_data add-recipe --name "Celadon" \
  --recipe "feldspar=40,silica=30" --cone 6 --batch-g 100

python3 -m pottery_glaze_log.cli --data-dir my_data list
```

## Verification results

- `python3 -m pytest` — 33 tests pass (storage, calculations, defects, export, CLI integration)
- CLI end-to-end commands verified: add-recipe, add-firing, add-tile, list, batch, defects, export (csv + markdown), troubleshoot
- `python3 --version` — Python 3.13.5
- `pytest --version` — pytest 9.1.1
- No dependencies beyond Python standard library
- No API keys, secrets, or personal data in any file
- No .github/workflows files present

## Known gaps

- No installed console-script entry point (run via `python3 -m pottery_glaze_log.cli` or `pip install -e .` and use `pottery-glaze-log` once installed)
- Optional Ollama troubleshooting makes a POST to `https://o.lms.ai`; if unreachable it falls back to local printed guidance
- No `pyproject.toml` / `setup.py` for pip metadata beyond minimal importability
