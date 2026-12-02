# Repository Load Manifest — JE X FYZ

Load the complete recursive Git tree from live `main` with `truncated=false`. Load this file together with MASTER_POLICY, OPERATING_MODEL, CHAT_RULES, current status, active checkpoint, starters, memory, project state, handover, Parent integration, layout profile and skills index.

## Diskusi!

May inspect and maintain every repository path EXCEPT `app/**` and `firmware/**`. This includes docs, brain, evidence, hardware records, workflows, scripts, tests and repository configuration within the approved scope.

## Eksekusi Code Full!

Has full repository read/write for the approved CODE_WORK_PACKAGE. Load all relevant App/Firmware source, tests, docs, configuration, workflows, scripts, hardware and safety requirements. Preserve task, product, release, OTA and physical-safety gates.

## Eksekusi Build App!

Strictly read-only to the entire repository. Run dependency resolution, Dart formatter check, analyzer, tests, Android build, QC and artifact/checksum inspection. Never create/edit/delete/move/format-in-place/commit files. Return every file defect to Code Full.

## Canonical structure

- `app/`: full Flutter package root.
- `firmware/sketches/JEXFYZ-V7.2/`: primary sketch.
- `brain/`: policy, operations, memory, maps, Parent integration and local registry indexes.
- `docs/`: canonical specs and procedures.
- `evidence/`: source-revision-linked reports.
- `hardware/`: verified hardware records only.
- `scripts/`, `tests/`: repository tools and tests.
- `.agents/skills/`: skill source; `.github/skills/`: byte-identical mirrors.
- `archive/`: immutable history.
