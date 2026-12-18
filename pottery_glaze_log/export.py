"""Export glaze log records to CSV or Markdown."""

import csv
import json
from typing import List, Dict, Any


def export_csv(records: List[Dict[str, Any]], output_path: str) -> None:
    """Write records as CSV. Each record becomes one row; dict fields are flattened."""
    if not records:
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write("")  # empty file
        return
    all_keys: List[str] = []
    seen = set()
    for rec in records:
        for k in rec:
            if k not in seen:
                seen.add(k)
                all_keys.append(k)
    with open(output_path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=all_keys, extrasaction="ignore")
        writer.writeheader()
        for rec in records:
            writer.writerow(rec)


def export_markdown(records: List[Dict[str, Any]], output_path: str) -> None:
    """Write records as a Markdown table."""
    if not records:
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write("# Glaze Log Export (no records)\n")
        return
    all_keys: List[str] = []
    seen = set()
    for rec in records:
        for k in rec:
            if k not in seen:
                seen.add(k)
                all_keys.append(k)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write("# Glaze Log Export\n\n")
        handle.write("| " + " | ".join(all_keys) + " |\n")
        handle.write("| " + " | ".join(["---"] * len(all_keys)) + " |\n")
        for rec in records:
            row = [str(rec.get(k, "")).replace("|", "\\|") for k in all_keys]
            handle.write("| " + " | ".join(row) + " |\n")