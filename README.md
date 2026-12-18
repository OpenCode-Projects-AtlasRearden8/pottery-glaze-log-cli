# Pottery Glaze Log CLI

A local-first, offline command-line tool for ceramic artists who keep their glaze tests, firing cycles, and tile results in scattered notebooks, phone photos, and memory. It records everything in one place, computes batch adjustments, flags common glaze defects, and exports CSV/Markdown.

**Education only.** This tool is for learning and practice. It is not medical advice and it is not professional kiln consultancy. Always verify kiln parameters with your kiln manufacturer's guidance before running production firings.

## Who it's for

Studio potters, ceramic artists, and hobbyists who run glaze tests and firing cycles regularly and want a simple, private way to keep a complete record without cloud accounts or API keys.

## Features

- **Recipes**: record glaze ingredients, cone number, atmosphere, and application method.
- **Firing cycles**: record kiln, date, cone, atmosphere, and batch size.
- **Tile results**: record per-tile defects (crawling, pinholing, crazing, shivering, blistering, dunting) and notes.
- **Batch adjustments**: scale a recipe from a test batch (e.g., 100 g) to a production batch (e.g., 5000 g) with automatic ingredient scaling and the exact adjustments needed.
- **Defect flagging**: keyword detection in notes plus explicit defect flags, with plain-English troubleshooting guidance for each known defect.
- **Exports**: CSV and Markdown output for importing into spreadsheets or docs.
- **Optional LLM troubleshooting**: connects to a local OpenAI-compatible endpoint (default Ollama) for defect-specific suggestions. No API key is required. If the endpoint is unreachable, the tool falls back to built-in local guidance.
- **Local-first, no secrets**: data is stored in a JSONL file on your machine.

## Installation

From the project folder:

```bash
pip install -e .
```

Or run directly from the source tree without installing:

```bash
python3 -m pottery_glaze_log.cli ...
```

## Usage

All commands below use a data directory. By default data is stored in `./data/`. Pass `--data-dir` before the subcommand to change it.

### 1. Add a glaze recipe

```bash
python3 -m pottery_glaze_log.cli add-recipe \
  --name "Celadon" \
  --recipe "feldspar=40,silica=30,kaolin=20,whiting=10" \
  --cone 6 \
  --atmosphere reduction \
  --application dipping \
  --batch-g 100
```

- `--name`: recipe name (required)
- `--recipe`: ingredient amounts as `name=value,name=value,...` (or `name:value,...`)
- `--cone`: cone number (default 6)
- `--atmosphere`: reduction, oxidation, none (default none)
- `--application`: dipping, pouring, brushing (default empty)
- `--batch-g`: default batch size in grams (default 100)

### 2. Add a firing cycle

```bash
python3 -m pottery_glaze_log.cli add-firing \
  --recipe-id R1 \
  --kiln "Skutt KM-14X" \
  --cone 6 \
  --atmosphere reduction \
  --batch-g 1000 \
  --date 2026-12-17
```

- `--recipe-id`: ID of the recipe the firing belongs to (see `list`)
- `--kiln`: kiln name or ID (required)
- `--cone`, `--atmosphere`, `--batch-g`, `--date` optional; date defaults to today

### 3. Add a tile result

```bash
python3 -m pottery_glaze_log.cli add-tile \
  --tile-id T1 \
  --recipe-id R1 \
  --firing-id F1 \
  --defect crawling \
  --notes "glaze applied too thick, bisque dusty"
```

- `--defect`: one of `crawling`, `pinholing`, `crazing`, `shivering`, `blistering`, `dunting`
- `--notes`: free text (defect keywords in notes are also detected)

### 4. List all records

```bash
python3 -m pottery_glaze_log.cli list
```

### 5. Scale a recipe to a production batch

```bash
python3 -m pottery_glaze_log.cli batch \
  --recipe-name "Celadon" \
  --from 100 \
  --to 5000
```

This prints the scale factor and the scaled ingredient amounts, plus the per-ingredient adjustments needed to move from the recorded base batch to the target.

### 6. Flag defects on a tile

```bash
python3 -m pottery_glaze_log.cli defects --tile-id T1
```

If the tile has a known defect, it prints troubleshooting guidance. Notes containing defect keywords are also reported.

### 7. Export records

```bash
python3 -m pottery_glaze_log.cli export --format csv --output glaze_log.csv
python3 -m pottery_glaze_log.cli export --format markdown --output glaze_log.md
```

### 8. Get troubleshooting suggestions via a local LLM

```bash
python3 -m pottery_glaze_log.cli troubleshoot --tile-id T1 --cone 6
```

The endpoint defaults to Ollama (`http://localhost:11434`). Override with `--endpoint <base-url>` or set the `OLLAMA_URL` environment variable.

Example with explicit endpoint:

```bash
python3 -m pottery_glaze_log.cli troubleshoot --tile-id T1 --cone 6 --endpoint http://localhost:11434
```

If no endpoint is reachable, local guidance is printed.

## Data format

Data is stored as JSONL in `data/glaze_log.jsonl` (or `<data-dir>/glaze_log.jsonl`). Records are of three types:

- `recipe`: name, ingredients (map), cone, atmosphere, application, default batch size
- `firing`: recipe id, kiln, date, cone, atmosphere, batch size
- `tile`: recipe id, firing id, defect (or null), notes

## For Dylan Asdale

Dylan Asdale is a registered nurse turned AI author and founder of ASDALE DYNAMICS, LLC (Indiana, formed Oct 2026). His book *The Massive AI Manual* and hub site dylanasdale.github.io explain AI "like a friend would": plain English, step by step, never condescending. LLC focus: beginner-friendly AI education, books and guides, and practical tools that the LLC can publish or sell.

## License

Copyright (c) 2026 Asdale Dynamics, LLC
