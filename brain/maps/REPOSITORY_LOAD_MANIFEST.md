# Repository Load Manifest — JE X FYZ

Load the complete recursive Git tree from live `main` and require `truncated=false`. Every role reads the complete repository; progressive content loading is allowed after the tree inventory is verified. Read the Master Policy, Operating Model, Chat Rules, status, active checkpoint, starters, memory index, project state, handover, Parent integration, layout profile and relevant skills.

## Diskusi!

Read all repository areas, source, tests, policies, docs, scripts, workflows, evidence and hardware/safety records. Always read `brain/registries/problems/README.md`, then read every unresolved record that matches the current owner request or active next action. Use those records to recover context without asking the owner to repeat a known complaint. Create/update one standalone record per distinct issue. Write only approved decisions, task packets, discussion checkpoint, status, handover and durable memory. Do not implement source or trigger builds.

## Eksekusi Code Full!

Read all repository areas. Consume only one active CODE_WORK_PACKAGE. Read any problem record linked by that package and preserve exact failure evidence within the package's authorized paths. Write only the exact paths and operations in that task or the current Parent global work order. Inspect callers, tests, workflows, configs, product requirements and safety constraints relevant to the objective.

## Eksekusi Build App!

Read all repository areas plus App source, Pub/Android configuration, validation/build workflows, task packet, any linked problem record and relevant callers/tests. Consume only one Child-local BUILD_APP_TASK. Preserve actual failing-step evidence in the task's authorized records; do not exceed its write scope. Run locked dependency resolution, formatter check, analyzer, tests, Android Debug APK build, QC and artifact/checksum verification. A task may authorize minimum evidence-led repairs only through exact WRITE_OBJECTIVE/WRITE_SCOPE; WRITE_SCOPE=NONE is run-only. Enforce the declared MAX_REPAIR_CYCLES (0 for NONE, otherwise 1–3) and reject any out-of-scope diff. Parent Eksekusi never runs App builds.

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
