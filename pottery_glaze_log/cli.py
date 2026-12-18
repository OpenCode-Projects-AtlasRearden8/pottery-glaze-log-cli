"""CLI entry point for the pottery glaze log."""

import argparse
import json
import sys
import uuid
from datetime import date

from pottery_glaze_log.storage import data_dir_option, load_records, append_record
from pottery_glaze_log.calculations import scale_recipe, adjustment_diff
from pottery_glaze_log.defects import detect_keywords, flag_defects
from pottery_glaze_log.ollama import troubleshoot as ollama_troubleshoot
from pottery_glaze_log.export import export_csv, export_markdown


def _new_id(prefix):
    return f"{prefix}{uuid.uuid4().hex[:6]}"


def cmd_add_recipe(args):
    ingredients = {}
    if args.recipe is not None:
        for pair in args.recipe.split(","):
            pair = pair.strip()
            if not pair:
                continue
            if "=" in pair:
                k, v = pair.split("=", 1)
                ingredients[k.strip()] = float(v.strip())
            elif ":" in pair:
                k, v = pair.split(":", 1)
                ingredients[k.strip()] = float(v.strip())
            else:
                print(f"Warning: could not parse recipe pair '{pair}'")
    record = {
        "type": "recipe",
        "id": _new_id("R"),
        "name": args.name,
        "ingredients": ingredients,
        "default_batch_g": args.batch_g,
        "cone": args.cone,
        "atmosphere": args.atmosphere,
        "application": args.application,
    }
    append_record(args.data_dir, record)
    print(f"Recipe '{args.name}' added as {record['id']}.")


def cmd_add_firing(args):
    fd = date.fromisoformat(args.date) if args.date else date.today()
    record = {
        "type": "firing",
        "id": _new_id("F"),
        "recipe_id": args.recipe_id,
        "kiln": args.kiln,
        "date": fd.isoformat(),
        "cone": args.cone,
        "atmosphere": args.atmosphere,
        "batch_g": args.batch_g,
    }
    append_record(args.data_dir, record)
    print(f"Firing {record['id']} added for recipe '{args.recipe_id}'.")


def cmd_add_tile(args):
    record = {
        "type": "tile",
        "id": args.tile_id,
        "recipe_id": args.recipe_id,
        "firing_id": args.firing_id,
        "defect": args.defect if args.defect else None,
        "notes": args.notes if args.notes else "",
    }
    append_record(args.data_dir, record)
    print(f"Tile {record['id']} added.")


def cmd_list(args):
    records = load_records(args.data_dir)
    if not records:
        print("No records found.")
        return
    for rec in records:
        kind = rec.get("type")
        if kind == "recipe":
            print(f"recipe {rec['id']} name={rec['name']}")
        elif kind == "firing":
            print(f"firing {rec['id']} recipe={rec.get('recipe_id')} kiln={rec.get('kiln')} cone={rec.get('cone')} atmos={rec.get('atmosphere')} batch={rec.get('batch_g')}")
        elif kind == "tile":
            print(f"tile {rec['id']} recipe={rec.get('recipe_id')} firing={rec.get('firing_id')} defect={rec.get('defect')}")


def cmd_batch(args):
    records = load_records(args.data_dir)
    recipes = [r for r in records if r.get("type") == "recipe"]
    target = [r for r in recipes if r.get("name") == args.recipe_name]
    if not target:
        print(f"Recipe '{args.recipe_name}' not found. Available: {[r['name'] for r in recipes]}")
        return
    r = target[0]
    scaled = scale_recipe(r["ingredients"], r["default_batch_g"], args.to_g)
    diff = adjustment_diff(r["ingredients"], scaled)
    print(f"Scaling '{r['name']}' from {r['default_batch_g']}g to {args.to_g}g")
    print(f"Scale factor: {args.to_g / r['default_batch_g']:.3f}")
    print("Scaled ingredients:")
    for k in r["ingredients"]:
        print(f"  {k}: {scaled.get(k, 0)}g")
    if diff:
        print("Adjustments needed:")
        for k, v in diff.items():
            print(f"  {k}: {v:+}g")


def cmd_defects(args):
    records = load_records(args.data_dir)
    tiles = [r for r in records if r.get("type") == "tile"]
    tile = [t for t in tiles if t.get("id") == args.tile_id]
    if not tile:
        print(f"Tile ID '{args.tile_id}' not found.")
        return
    t = tile[0]
    if t.get("defect"):
        guidance = flag_defects([t["defect"]])
        print(f"Tile '{t['id']}' has defect(s):")
        for d, advice in guidance.items():
            print(f"  [{d}] {advice}")
    else:
        print(f"Tile '{t['id']}' has no known defect flagged.")
    notes = t.get("notes", "") or ""
    found = detect_keywords(notes)
    if found:
        print(f"  Notes also mention defect keyword(s): {', '.join(found)}")


def cmd_export(args):
    records = load_records(args.data_dir)
    if not records:
        print("No records to export.")
        return
    fmt = args.format.lower()
    if fmt == "csv":
        export_csv(records, args.output)
        print(f"Exported {len(records)} records to CSV: {args.output}")
    elif fmt == "markdown":
        export_markdown(records, args.output)
        print(f"Exported {len(records)} records to Markdown: {args.output}")
    else:
        print(f"Unsupported format '{fmt}'. Use csv or markdown.")


def cmd_troubleshoot(args):
    records = load_records(args.data_dir)
    tiles = [r for r in records if r.get("type") == "tile"]
    tile = [t for t in tiles if t.get("id") == args.tile_id]
    if not tile:
        print(f"Tile ID '{args.tile_id}' not found.")
        return
    t = tile[0]
    defect = t.get("defect")
    if not defect:
        notes = t.get("notes", "") or ""
        found = detect_keywords(notes)
        if not found:
            print(f"Tile '{t['id']}' has no defect to troubleshoot.")
            return
        defect = found[0]
    if args.defect:
        defect = args.defect
    ollama_troubleshoot(defect, args.cone, args.endpoint)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="pottery-glaze-log",
        description="CLI for ceramic artists logging glaze tests, firing cycles, and tile results.",
    )
    parser.add_argument("--data-dir", default=None,
                        help="Directory for persistent data (default: ./data)")
    sub = parser.add_subparsers(dest="command")

    p_recipe = sub.add_parser("add-recipe", help="Add a new glaze recipe")
    p_recipe.add_argument("--name", required=True, help="Recipe name")
    p_recipe.add_argument("--recipe", default=None,
                          help="Ingredients as name=value,name=value or name:value,name:value")
    p_recipe.add_argument("--cone", type=int, default=6, help="Cone number (default: 6)")
    p_recipe.add_argument("--atmosphere", default="none", help="Atmosphere (default: none)")
    p_recipe.add_argument("--application", default="", help="Application method (dipping, pouring, brushing)")
    p_recipe.add_argument("--batch-g", type=int, default=100, help="Default batch size in grams (default: 100)")

    p_firing = sub.add_parser("add-firing", help="Add a firing cycle")
    p_firing.add_argument("--recipe-id", required=True, help="Recipe ID to associate")
    p_firing.add_argument("--kiln", required=True, help="Kiln name/ID")
    p_firing.add_argument("--cone", type=int, default=6, help="Cone number")
    p_firing.add_argument("--atmosphere", default="none", help="Atmosphere")
    p_firing.add_argument("--batch-g", type=int, default=1000, help="Batch size in grams")
    p_firing.add_argument("--date", default=None, help="Firing date (YYYY-MM-DD)")

    p_tile = sub.add_parser("add-tile", help="Add a tile result")
    p_tile.add_argument("--tile-id", required=True, help="Tile ID")
    p_tile.add_argument("--recipe-id", required=True, help="Recipe ID")
    p_tile.add_argument("--firing-id", required=True, help="Firing cycle ID")
    p_tile.add_argument("--defect", default=None,
                        help="Known defect: crawling|pinholing|crazing|shivering|blistering|dunting")
    p_tile.add_argument("--notes", default="", help="Free-text notes")

    sub.add_parser("list", help="List all records")

    p_batch = sub.add_parser("batch", help="Scale a recipe from one batch size to another")
    p_batch.add_argument("--recipe-name", required=True, help="Recipe name")
    p_batch.add_argument("--from", dest="from_g", type=int, default=100, help="Base batch size in grams")
    p_batch.add_argument("--to", dest="to_g", required=True, type=int, help="Target batch size in grams")

    p_defects = sub.add_parser("defects", help="Flag defects on a tile")
    p_defects.add_argument("--tile-id", required=True, help="Tile ID")

    p_export = sub.add_parser("export", help="Export records as CSV or Markdown")
    p_export.add_argument("--format", required=True, choices=["csv", "markdown"], help="Export format")
    p_export.add_argument("--output", required=True, help="Output file path")

    p_troubleshoot = sub.add_parser("troubleshoot", help="Get troubleshooting suggestions via local LLM")
    p_troubleshoot.add_argument("--tile-id", required=True, help="Tile ID")
    p_troubleshoot.add_argument("--cone", type=int, default=6, help="Firing cone")
    p_troubleshoot.add_argument("--defect", default=None, help="Known defect name (auto-detect if omitted)")
    p_troubleshoot.add_argument("--endpoint", default=None,
                                help="OpenAI-compatible endpoint base URL (default: OLLAMA_URL or http://localhost:11434)")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.data_dir = data_dir_option(args.data_dir)

    if not args.command:
        parser.print_help()
        sys.exit(1)

    cmd_map = {
        "add-recipe": cmd_add_recipe,
        "add-firing": cmd_add_firing,
        "add-tile": cmd_add_tile,
        "list": cmd_list,
        "batch": cmd_batch,
        "defects": cmd_defects,
        "export": cmd_export,
        "troubleshoot": cmd_troubleshoot,
    }
    cmd_map[args.command](args)


if __name__ == "__main__":
    main()