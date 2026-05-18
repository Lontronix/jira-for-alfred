#!/usr/bin/env python3
# coding=utf-8

import json
import sys

import jfa.starred as starred


def main(issue_key: str) -> None:
    """Toggle the starred status of an issue and output notification message."""
    if not issue_key:
        print("No issue selected")
        return

    is_now_starred = starred.toggle_star(issue_key)

    if is_now_starred:
        message = f"Starred {issue_key}"
    else:
        message = f"Unstarred {issue_key}"

    # Output just the message - Alfred will pass this to next action
    print(message)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) >= 2 else "")
