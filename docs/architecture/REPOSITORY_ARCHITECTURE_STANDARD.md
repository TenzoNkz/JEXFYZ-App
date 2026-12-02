# Repository Architecture and Exact-Alignment Standard

Status: OWNER-DECIDED — canonical structure and hygiene contract for Brain-Memory, JE X FYZ and LOGOS S10.

## Exact alignment objective

The three repositories are one shared engineering system with three distinct bodies. Equivalent roles MUST occupy the exact same relative path. Root directory order, folder taxonomy, spelling, case, depth and navigation pattern MUST remain aligned. Product source, hardware facts and evidence remain local to their owning repository; parity never means copying incompatible payload.

## Exact root contract

Every root contains exactly three tracked files: `.gitignore`, `AGENTS.md` and `README.md`. The exact common root directory sequence is:
1. `.agents/`
2. `.github/`
3. `archive/`
4. `app/`
5. `brain/`
6. `docs/`
7. `evidence/`
8. `firmware/`
9. `hardware/`
10. `scripts/`
11. `tests/`

No loose technical Markdown, status, changelog, build report, Flutter package file, source file or miscellaneous directory may remain at root. Parent has README-only indexes in app/, firmware/ and hardware/; no Child source, BOM or pin map is copied into Parent.

## Shared paths and governance roles

All three use `.agents/skills/`, `.github/skills/`, `.github/workflows/documentation-validation.yml`, `archive/`, `app/`, `brain/{policy,operations,memory,maps,integration,registries}/`, `docs/{architecture,decisions,design,engineering,glossary,interfaces,legal,product,records,research,requirements,safety,templates,validation}/`, `evidence/{app,firmware,hardware,repository}/`, `firmware/sketches/`, `hardware/{components,datasheets,interfaces,pinout,power,thermal,hydraulic}/`, `scripts/` and `tests/{app,firmware,integration,repository}/`.

Exact governance files live in:
- `brain/policy/{MASTER_POLICY,OPERATING_MODEL,CHAT_RULES}.md`
- `brain/operations/{00_WORK_STATUS,CHAT_TRANSFER,CHAT_TRANSFER_PROMPTS,SYNC_PROTOCOL}.md`
- `brain/memory/{MEMORY_INDEX,PROJECT_STATE,HANDOVER,CHANGELOG}.md`
- `brain/maps/{REPOSITORY_LOAD_MANIFEST,REPOSITORY_UPGRADE_PLAN,REPOSITORY_GUIDE,REPOSITORY_LAYOUT_PROFILE,SKILLS_INDEX}.md`
- `brain/integration/PARENT_BRAIN.md`

Parent owns global registries. Child registry paths are local indexes/pointers, never duplicate global copies. Flutter tests stay in app/test; root tests are repository, firmware-host and integration tests.

## Role boundaries

Parent uses exactly Diskusi! and Eksekusi!. Parent Diskusi writes only the bounded save-state markers and matching current status. Parent Eksekusi implements the approved READY package across named repositories.

Child Diskusi may edit all paths except app/** and firmware/**. Child Code Full has full repository read/write for the approved task, subject to product/safety/evidence limits. Child Build App is strictly read-only: commands/build/QC only, no file changes, no repair exception. File defects return to Code Full. CODE_WORK_PACKAGE precedes BUILD_APP_TASK.

## Mechanical hygiene

New/modified text uses UTF-8 without BOM, LF and exactly one final newline. Markdown uses spaces, no trailing whitespace, consistent heading hierarchy and aligned table columns. Directory names are lowercase kebab-case; technical Markdown filenames use UPPER_SNAKE_CASE.md except ADR IDs/tool-required names; skill slugs are lowercase kebab-case. One fact has one canonical home.

## Evidence and acceptance

.agents/skills/<slug>/SKILL.md is canonical; .github/skills mirror bytes exactly. Archives are immutable. Every tracked file has one inventory row. Generated outputs, caches, binaries, machine-local config and credentials are not committed. A phase passes only after exact-SHA read-back, changed-path comparison, complete tree, parity, mirror, link, inventory and exact-SHA CI checks. Skipped or failed gates are not passes.
