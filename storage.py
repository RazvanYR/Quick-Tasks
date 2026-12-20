"""JSON storage helpers for QuickTasks."""

import json
import os
from pathlib import Path
from typing import Any


def default_data_path() -> Path:
    """Return the user's default QuickTasks data file path."""
    override = os.environ.get("QUICKTASKS_DATA")
    if override:
        return Path(override).expanduser()
    return Path.home() / ".quicktasks" / "tasks.json"


def load_tasks(path: Path) -> list[dict[str, Any]]:
    """Load tasks, returning an empty list when the file does not exist."""
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise ValueError(f"Cannot read task data in {path}: invalid JSON.") from exc
    if not isinstance(data, list):
        raise ValueError(f"Cannot read task data in {path}: expected a JSON list.")
    for item in data:
        if (
            not isinstance(item, dict)
            or not isinstance(item.get("id"), int)
            or not isinstance(item.get("title"), str)
            or not isinstance(item.get("done"), bool)
        ):
            raise ValueError(f"Cannot read task data in {path}: invalid task entry.")
    return data


def save_tasks(path: Path, tasks: list[dict[str, Any]]) -> None:
    """Write tasks atomically to avoid leaving a partially written file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    try:
        temporary.write_text(
            json.dumps(tasks, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        temporary.replace(path)
    finally:
        if temporary.exists():
            temporary.unlink()
