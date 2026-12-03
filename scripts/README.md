# Repository Scripts

Run repository maintenance tools from the repository root.

- python3 scripts/check_task_slots.py — fail-closed validation of current task slots, explicit NONE placeholders, all three bare starters, exact source provenance and task-scoped Build App WRITE_OBJECTIVE/WRITE_SCOPE.

The checker validates recorded task state; it does not create authorization, run Flutter or establish build acceptance.

An empty slot is valid only when its status row is NONE and exactly one matching `### SLOT — NONE` placeholder with one `- Status: `NONE`` line exists in the active checkpoint. Historical task records remain immutable and are not parsed as active work.
