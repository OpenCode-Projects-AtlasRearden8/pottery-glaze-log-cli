# Pottery Glaze Log CLI

A local-first command-line tool for ceramic artists to log glaze tests, firing cycles, and tile results.

## Installation

```bash
pip install -e .
```

## Usage

```bash
# Add a new glaze recipe
pottery-glaze-log add-recipe --name "Celadon" \
  --recipe "feldspar=40,silica=30,kaolin=20,whiting=10" \
  --cone 6 --atmosphere reduction --application dipping --batch-g 100

# Add a firing cycle
pottery-glaze-log add-firing --recipe-id R1 \
  --kiln "Skutt KM-14X" --cone 6 --atmosphere reduction --batch-g 1000 \
  --date 2026-12-17

# Add a tile result
pottery-glaze-log add-tile --tile-id T1 \
  --recipe-id R1 --firing-id F1 \
  --defect crawling --notes "glaze too thick"

# List all records
pottery-glaze-log list

# Scale a recipe from one batch size to another
pottery-glaze-log batch --recipe-name "Celadon" --from 100 --to 5000

# Flag defects on a tile
pottery-glaze-log defects --tile-id T1

# Export records as CSV
pottery-glaze-log export --format csv --output /tmp/glaze.csv

# Export records as Markdown
pottery-glaze-log export --format markdown --output /tmp/glaze.md

# Get troubleshooting suggestions via local Ollama endpoint
pottery-glaze-log troubleshoot --tile-id T1 --cone 6
```

## Data Storage

Data is stored locally in a JSONL file. By default in `./data/glaze_log.jsonl`. Use `--data-dir` to set a custom directory.

## Features

- **Log recipes**: Store ingredient amounts, cone, atmosphere, application method
- **Log firing cycles**: Track kiln, date, cone, batch size
- **Log tile results**: Record defects (crawling, pinholing, crazing, shivering, blistering, dunting) and notes
- **Batch scaling**: Scale recipes from test batch to production scale with adjustment diffs
- **Defect detection**: Auto-flag common glaze defects and get troubleshooting guidance
- **Export**: Export all records as CSV or Markdown tables
- **Optional LLM troubleshooting**: Connect to a local OpenAI-compatible endpoint (default Ollama) for defect-specific suggestions — no API key required
- **Offline-first**: No accounts, no cloud, no secrets required

## For

Dylan Asdale is a registered nurse turned AI author and founder of ASDALE DYNAMICS, LLC (Indiana, formed Oct 2026). His book *The Massive AI Manual* and hub site dylanasdale.github.io explain AI "like a friend would": plain English, step by step, never condescending. LLC focus: beginner-friendly AI education, books and guides, and practical tools that the LLC can publish or sell.

## Copyright

Copyright (c) 2026 Asdale Dynamics, LLC