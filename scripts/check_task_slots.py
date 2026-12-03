#!/usr/bin/env python3
"""Fail-closed task-slot contract for JE X FYZ."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUS = ROOT / "brain" / "operations" / "00_WORK_STATUS.md"
CHECKPOINT = ROOT / "brain" / "operations" / "CHAT_TRANSFER.md"
STARTERS = ROOT / "brain" / "operations" / "CHAT_TRANSFER_PROMPTS.md"
SHA_RE = re.compile(r"^[0-9a-f]{40}$")


def _slot(status: str, name: str) -> str:
    rows = re.findall(rf"^\|\s*{re.escape(name)}\s*\|\s*(.*?)\s*\|", status, re.M)
    if len(rows) != 1:
        raise ValueError(f"{name}: expected exactly one current status row; found {len(rows)}")
    return rows[0].strip()


def _field(packet: str, label: str) -> str:
    match = re.search(rf"^-\s*{re.escape(label)}\s*(.*?)\s*$", packet, re.M)
    return match.group(1).strip() if match else ""


def validate(status: str, checkpoint: str, starters: str) -> list[str]:
    errors: list[str] = []
    try:
        _slot(status, "CODE_WORK_PACKAGE")
        build_slot = _slot(status, "BUILD_APP_TASK")
    except ValueError as exc:
        return [str(exc)]

    active = checkpoint.split("<!-- ACTIVE_CHECKPOINT_START -->", 1)[-1].split(
        "<!-- ACTIVE_CHECKPOINT_END -->", 1
    )[0]
    build_starter = re.search(
        r"##\s*3\.\s*Eksekusi Build App![^\n]*\n\s*~~~text\n([^\n]+)",
        starters,
    )
    if not build_starter or build_starter.group(1).strip() != "Eksekusi Build App!":
        errors.append("Build App starter must begin with exact bare command Eksekusi Build App!.")

    if re.search(r"^\|\s*(?:APP_EXECUTION_TASK|CODE_EXECUTION_TASK)\s*\|", status, re.M):
        errors.append("Retired task alias must not appear in current status slots.")

    if build_slot.upper().startswith("NONE"):
        return errors

    task_match = re.search(r"([A-Z][A-Z0-9]+(?:-[A-Z0-9]+)+)", build_slot)
    if not task_match:
        errors.append("BUILD_APP_TASK must name exactly one current task ID or be NONE.")
        return errors
    task_id = task_match.group(1)
    headings = re.findall(
        rf"^###\s*BUILD_APP_TASK\s*[—-]\s*{re.escape(task_id)}\b.*$",
        active,
        re.M,
    )
    if len(headings) != 1:
        errors.append(f"BUILD_APP_TASK: expected one active packet heading for {task_id}.")

    packet_start = active.find(headings[0]) if headings else -1
    packet = active[packet_start:] if packet_start >= 0 else ""
    next_heading = re.search(r"^###\s+(?!BUILD_APP_TASK)", packet, re.M)
    if next_heading:
        packet = packet[: next_heading.start()]

    required = (
        "Exact source SHA:",
        "Exact recursive source tree SHA:",
        "Source Validation run/job/result:",
        "REPAIR_ALLOWLIST:",
        "MAX_REPAIR_CYCLES:",
    )
    for label in required:
        if not _field(packet, label):
            errors.append(f"BUILD_APP_TASK: missing {label}")

    source_sha = _field(packet, "Exact source SHA:")
    tree_sha = _field(packet, "Exact recursive source tree SHA:")
    if not SHA_RE.fullmatch(source_sha):
        errors.append("BUILD_APP_TASK: Exact source SHA must be 40 lowercase hexadecimal characters.")
    if not SHA_RE.fullmatch(tree_sha):
        errors.append("BUILD_APP_TASK: Exact recursive source tree SHA must be 40 lowercase hexadecimal characters.")

    validation = _field(packet, "Source Validation run/job/result:")
    if len(re.findall(r"\b\d{8,}\b", validation)) < 2 or "SUCCESS" not in validation:
        errors.append("BUILD_APP_TASK: Source Validation must record run, job and SUCCESS.")

    repair_allowlist = _field(packet, "REPAIR_ALLOWLIST:")
    if repair_allowlist:
        entries = [part.strip() for part in repair_allowlist.split(";") if part.strip()]
        if not entries:
            errors.append("BUILD_APP_TASK: REPAIR_ALLOWLIST must contain explicit path operations.")
        for entry in entries:
            if not re.match(r"^(?:MODIFY|ADD)\s+app/(?:lib|test|android)/", entry):
                errors.append(f"BUILD_APP_TASK: repair path is outside the App/build repair boundary: {entry}")
            if any(token in entry for token in ("pubspec.yaml", "pubspec.lock", "gradle-wrapper", "firmware/")):
                errors.append(f"BUILD_APP_TASK: forbidden repair path: {entry}")

    try:
        cycles = int(_field(packet, "MAX_REPAIR_CYCLES:"))
        if cycles < 1 or cycles > 3:
            errors.append("BUILD_APP_TASK: MAX_REPAIR_CYCLES must be between 1 and 3.")
    except ValueError:
        errors.append("BUILD_APP_TASK: MAX_REPAIR_CYCLES must be an integer.")

    status_value = build_slot.split("—", 1)[0].strip().upper()
    if status_value not in {"DRAFT", "BLOCKED", "READY_FOR_BUILD_COMMAND", "IN_PROGRESS", "COMPLETED", "SUPERSEDED"}:
        errors.append("BUILD_APP_TASK: unsupported active status.")
    return errors


def main() -> int:
    missing = [path for path in (STATUS, CHECKPOINT, STARTERS) if not path.is_file()]
    if missing:
        for path in missing:
            print(f"Missing required task-state file: {path.relative_to(ROOT)}")
        return 1
    try:
        errors = validate(
            STATUS.read_text(encoding="utf-8"),
            CHECKPOINT.read_text(encoding="utf-8"),
            STARTERS.read_text(encoding="utf-8"),
        )
    except (OSError, UnicodeError) as exc:
        print(f"Unable to read task-state files: {exc}")
        return 1
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("JE task-slot validation passed: unique slots, bare starter and bounded Build App repair contract.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
