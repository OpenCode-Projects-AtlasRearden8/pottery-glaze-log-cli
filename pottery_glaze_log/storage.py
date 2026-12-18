"""JSONL-backed storage for glaze tests, firings, and tile results."""

import json
import os
from typing import Any, Dict, List, Optional

DEFAULT_DATA_DIR = "data"


def data_dir_option(data_dir: Optional[str]) -> str:
    if data_dir is not None and data_dir != "":
        return data_dir
    return DEFAULT_DATA_DIR


def records_path(data_dir: str) -> str:
    return os.path.join(data_dir, "glaze_log.jsonl")


def ensure_data_dir(data_dir: str) -> None:
    os.makedirs(data_dir, exist_ok=True)


def load_records(data_dir: str) -> List[Dict[str, Any]]:
    path = records_path(data_dir)
    if not os.path.exists(path):
        return []
    records: List[Dict[str, Any]] = []
    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return records


def append_record(data_dir: str, record: Dict[str, Any]) -> None:
    ensure_data_dir(data_dir)
    path = records_path(data_dir)
    with open(path, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(record) + "\n")
