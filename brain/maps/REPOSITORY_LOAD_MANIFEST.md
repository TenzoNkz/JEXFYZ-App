# Repository Load Manifest — JE X FYZ

Load the complete recursive Git tree from live `main` and require `truncated=false`. Every role reads the complete repository; progressive content loading is allowed after the tree inventory is verified. Read the Master Policy, Operating Model, Chat Rules, status, active checkpoint, starters, memory index, project state, handover, Parent integration, layout profile and relevant skills.

## Diskusi!

Read all repository areas, source, tests, policies, docs, scripts, workflows, evidence and hardware/safety records. Write only approved decisions, task packets, discussion checkpoint, status, handover and durable memory. Do not implement source or trigger builds.

## Eksekusi Code Full!

Read all repository areas. Consume only one active CODE_WORK_PACKAGE. Write only the exact paths and operations in that task or the current Parent global work order. Inspect callers, tests, workflows, configs, product requirements and safety constraints relevant to the objective.

## Eksekusi Build App!

Read all repository areas plus App source, Pub/Android configuration, validation/build workflows, task packet and relevant callers/tests. Consume only one active BUILD_APP_TASK. Run locked dependency resolution, formatter check, analyzer, tests, Android Debug APK build, QC and artifact/checksum verification. Repair a build-blocking App/build defect only within the task's exact REPAIR_ALLOWLIST; enforce MAX_REPAIR_CYCLES (default 3) and reject any out-of-scope diff.

## Canonical structure

- `app/`: complete Flutter application and App-owned tests.
- `firmware/`: ESP32-C3 source and owner-operated Firmware handoff.
- `brain/`: policy, operations, memory, Parent integration and local registries.
- `docs/`: canonical specs and validation procedures.
- `evidence/`: exact-SHA reports.
- `scripts/`, `tests/`: repository tools and tests.
- `.agents/skills/`: canonical skills; `.github/skills/`: byte-identical mirrors.
- `archive/`: immutable historical records.

Folder load scope does not grant writes. Before every write, verify live HEAD and target blob SHA; after every write, inspect full diff, read back exact content and run applicable validators.
