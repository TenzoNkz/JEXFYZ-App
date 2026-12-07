# Repository Load Manifest — JE X FYZ

Load the complete recursive Git tree from live `main` and require `truncated=false`. Every role reads the complete repository; progressive content loading is allowed after the tree inventory is verified. Read the Master Policy, Operating Model, Chat Rules, status, active checkpoint, starters, memory index, project state, handover, Parent integration, layout profile and relevant skills.

## Diskusi!

Read all repository areas, source, tests, policies, docs, scripts, workflows, evidence and hardware/safety records. Always read `brain/registries/problems/README.md`, then read every unresolved record that matches the current owner request or active next action. Use those records to recover context without asking the owner to repeat a known complaint. Create/update one standalone record per distinct issue. Write only approved decisions, task packets, discussion checkpoint, status, handover and durable memory. Do not implement source or trigger builds.

## Eksekusi Code Full!

Read all repository areas. Consume only one active CODE_WORK_PACKAGE. Read any problem record linked by that package and preserve exact failure evidence within the package's authorized paths. Write only the exact paths and operations in that task or the current Parent global work order. Inspect callers, tests, workflows, configs, product requirements and safety constraints relevant to the objective.

## Eksekusi Build App!

Read all repository areas plus App source, Pub/Android configuration, validation/build/release workflows, task packet, any linked problem record and relevant callers/tests. Consume only one Child-local BUILD_APP_TASK. For the DEC-BRAIN-024 signed-release task, `WRITE_SCOPE=APP_REPAIR_DOMAIN_V2` authorizes evidence-led end-to-end App-delivery repairs across the fixed domain: App Dart/tests, Android/native build, necessary dependency/toolchain files, the guarded Build/Release and Source Validation workflows, repository build scripts/tests, build notes/template and the task's own operational metadata. The checker and signed workflow must independently reject protected paths and forbidden gate changes. For other task modes, retain exact WRITE_SCOPE semantics; `WRITE_SCOPE=NONE` is run-only. Each repair requires a real failed run/job/step, minimum root-cause change, task marker, monotonic count, complete domain-diff validation, exact-SHA Source Validation SUCCESS and a fresh owner-authored trigger. Continue until verified signed Release/assets or a genuine external/owner/protected-boundary blocker. Parent Eksekusi never runs App builds.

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


## DEC-BRAIN-021 — Child App delivery lifecycle, bounded self-repair and separate Release

- Keep exactly three independent Child conversations: Diskusi!, Eksekusi Code Full! and Eksekusi Build App!, each with its own 10-owner-prompt counter. Do not create a fourth Release chat.
- Preserve the sequence: approved Code Full implementation → source-quality CI only → terminal exact-SHA Source Validation SUCCESS → owner-triggered Child Build App → task-scoped self-repair when explicitly authorized → complete QC and one verified non-publishing APK artifact → a later, separately owner-authorized Release.
- Code Full pushes and Source Validation success never initiate Android packaging. Initial Build App entry remains the exact owner-authored issue or owner-only workflow_dispatch in the Child Build App lane. Ordinary pushes must be a no-op.
- A Build App repair continuation is accepted only for the same unique active BUILD_APP_TASK in IN_PROGRESS, REPAIR_RETRY_ENABLED=YES, a real failing run/job/step record, a task-specific commit marker, a remaining 1–3 cycle budget, and an exact complete-diff match to the task's MODIFY/ADD/DELETE WRITE_SCOPE. No wildcards, implicit directories, unlisted metadata or workflow self-writes are allowed. WRITE_SCOPE=NONE requires WRITE_OBJECTIVE=NONE and MAX_REPAIR_CYCLES=0.
- Before any Android packaging on a repair commit, the workflow must find and verify a terminal-success Source Validation run and successful job from .github/workflows/jexfyz-app-validation.yml for the exact pushed commit SHA; run/job provenance must not be inferred from the base-source packet. Initial owner-triggered runs must verify the task's exact source-validation run/job through the Actions API as well.
- Repair continuation must preserve the exact source ancestry/tree, current task identity, owner/branch restrictions, read-only token permissions, pinned actions, dependency/secret/signing boundaries, APK identity/QC and exactly-one artifact SHA/size/byte-for-byte round trip. No automatic retry loop or permission escalation.
- Release is a later stage in this same Child Build App conversation and needs separate explicit owner authorization bound to the completed task/source/artifact, version/tag, notes/channel and signing gates. The JE production signed Release workflow remains separate and unchanged. No Debug Build or Code Full event may publish a Release.
- Exclude dependency/lockfile and toolchain upgrades, secrets/signing, production publication, Firmware, BLE/P1, OTA, device/serial/GPIO, flashing and physical operations unless a separate owner decision explicitly authorizes them.
