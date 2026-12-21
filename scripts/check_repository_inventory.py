#!/usr/bin/env python3
"""Compare the tracked Git file set with REPOSITORY_UPGRADE_PLAN.md."""
from __future__ import annotations

import posixpath
import subprocess
import sys
from collections import Counter
from pathlib import Path

INVENTORY_FILE = "brain/maps/REPOSITORY_UPGRADE_PLAN.md"
SECTION_HEADING = "## Tracked-file inventory"
INVENTORY_PARENT = "brain/maps"
REQUIRED_AGENT_PATHS = ("brain/operations/AI_AGENT_MASTER_PROMPT.md", "brain/operations/AI_AGENT_SESSION_STATE.md")


def parse_inventory(markdown: str) -> list[str]:
    lines = markdown.splitlines()
    try:
        start = next(i for i, line in enumerate(lines) if line.strip() == SECTION_HEADING) + 1
    except StopIteration as exc:
        raise ValueError(f"Missing section: {SECTION_HEADING}") from exc
    paths: list[str] = []
    for line in lines[start:]:
        stripped = line.strip()
        if stripped.startswith("## "):
            break
        if not stripped.startswith("| ["):
            continue
        try:
            target = stripped.split("](", 1)[1].split(")", 1)[0]
        except IndexError as exc:
            raise ValueError(f"Malformed inventory row: {line}") from exc
        if not target or target.startswith(("http://", "https://")):
            raise ValueError(f"Inventory path must be repository-relative: {target}")
        paths.append(target)
    return paths


def tracked_files(root: Path) -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "-z"], cwd=root, check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    return [item.decode("utf-8") for item in result.stdout.split(b"\0") if item]


def inventory_differences(tracked: list[str], listed: list[str]) -> tuple[list[str], list[str], list[str]]:
    tracked_set = set(tracked)
    listed_set = set(listed)
    counts = Counter(listed)
    missing = sorted(tracked_set - listed_set)
    stale = sorted(listed_set - tracked_set)
    duplicates = sorted(path for path, count in counts.items() if count > 1)
    return missing, stale, duplicates


def missing_required_agent_paths(paths: list[str]) -> list[str]:
    return sorted(set(REQUIRED_AGENT_PATHS) - set(paths))


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    inventory_path = root / INVENTORY_FILE
    try:
        listed = [
            posixpath.normpath(posixpath.join(INVENTORY_PARENT, path))
            for path in parse_inventory(inventory_path.read_text(encoding="utf-8"))
        ]
        tracked = tracked_files(root)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"Repository inventory check could not run: {exc}", file=sys.stderr)
        return 2
    missing, stale, duplicates = inventory_differences(tracked, listed)
    missing_agents = missing_required_agent_paths(tracked)
    if missing or stale or duplicates or missing_agents:
        for path in missing_agents:
            print(f"Missing required Agent file: {path}", file=sys.stderr)
        for path in missing:
            print(f"Missing inventory row: {path}", file=sys.stderr)
        for path in stale:
            print(f"Stale inventory row: {path}", file=sys.stderr)
        for path in duplicates:
            print(f"Duplicate inventory row: {path}", file=sys.stderr)
        print("Repository inventory validation failed.", file=sys.stderr)
        return 1
    print(f"Repository inventory validation passed: {len(tracked)} tracked files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
