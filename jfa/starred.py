#!/usr/bin/env python3
# coding=utf-8

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Optional


def get_data_file() -> Path:
    """Get the path to the starred issues data file."""
    data_dir = Path(os.environ.get("alfred_workflow_data", "."))
    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir / "starred_issues.json"


def load_starred() -> dict:
    """Load starred issues from disk."""
    file = get_data_file()
    if not file.exists():
        return {"version": 1, "starred": {}}
    try:
        with open(file) as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        # If file is corrupted, start fresh
        return {"version": 1, "starred": {}}


def save_starred(data: dict) -> None:
    """Save starred issues to disk."""
    with open(get_data_file(), "w") as f:
        json.dump(data, f, indent=2)


def is_starred(issue_key: str) -> bool:
    """Check if an issue is starred."""
    data = load_starred()
    return issue_key in data["starred"]


def toggle_star(issue_key: str) -> bool:
    """
    Toggle the starred status of an issue.
    Returns True if now starred, False if unstarred.
    """
    data = load_starred()
    if issue_key in data["starred"]:
        del data["starred"][issue_key]
        starred = False
    else:
        data["starred"][issue_key] = {"starred_at": datetime.now().isoformat()}
        starred = True
    save_starred(data)
    return starred


def get_starred_issue_keys() -> list[str]:
    """
    Get list of starred issue keys, sorted by most recently starred first.
    """
    data = load_starred()
    starred_items = [
        (key, info["starred_at"]) for key, info in data["starred"].items()
    ]
    # Sort by starred_at timestamp, most recent first
    starred_items.sort(key=lambda x: x[1], reverse=True)
    return [key for key, _ in starred_items]
