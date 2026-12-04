# JE X FYZ Child Operating Model

All three Child conversations have full-repository read access. Role boundaries define the work specialization and exact task-scoped write authority; they are not folder-based read restrictions.

| Role | Work specialization | Write authority |
|---|---|---|
| Diskusi! | Discussion, requirements, research, decisions and coordination | Canonical discussion checkpoint, status, handover, memory, approved decision records and task packets only; no implementation or external build effects |
| Eksekusi Code Full! | App/Firmware and repository implementation | Full-repository read; writes only paths and operations in the active CODE_WORK_PACKAGE or Parent global work order |
| Eksekusi Build App! | Flutter/Android validation, Debug APK, QC, artifact verification and task-scoped build repairs | Full-repository read; writes only exact paths/operations in the active BUILD_APP_TASK WRITE_SCOPE for its WRITE_OBJECTIVE; NONE is run-only |

## Build App repair contract

- Every BUILD_APP_TASK identifies exact source SHA/tree, build mode, workflow, trigger, expected artifact, QC gates, exclusions, WRITE_OBJECTIVE, exact WRITE_SCOPE, MAX_REPAIR_CYCLES, REPAIR_RETRY_ENABLED, REPAIR_COMMIT_MARKER and stop conditions.
- WRITE_SCOPE=NONE is run-only and requires MAX_REPAIR_CYCLES=0. A non-empty scope lists exact path/operation entries (no wildcards) and requires a declared 1–3 cycle cap (default 3).
- A repair retry requires IN_PROGRESS, REPAIR_RETRY_ENABLED=YES, a real failing-step record and the task-specific marker. The workflow rejects any complete diff since the task source base outside WRITE_SCOPE.
- Repairs are minimal and based on observed job logs. Do not add features, change product requirements, weaken tests, hide failures or modify Firmware.
- Dependency/lockfile changes, new packages, signing/secrets, permission escalation, production release/publication, device/serial/GPIO, flashing and physical actions remain separately gated and excluded by default.

## Code Full task continuity

- `CODE_WORK_PACKAGE` readiness is based on the approved change, exact path/operation allowlist, acceptance criteria and exclusions—not a pinned starting commit/tree or manually supplied file hashes.
- Code Full automatically starts from current live `main` and current file contents. Documentation/status commits made after Diskusi prepares a task do not invalidate it and do not require task re-issuance.
- If an allowlisted file changed, inspect and reconcile the current content. Continue when the same objective and scope still apply; stop only for a real conflict or missing authorization. Compare the final implementation diff with the start state resolved by Code Full itself.
- Preserve exact commit/source provenance inside CI/build records where reproducibility requires it. Do not make the owner or Diskusi maintain those identifiers as a prerequisite to execution.

## Authorization and evidence

A READY Parent Brain package may authorize exact JE paths across repositories without a duplicate JE-local task slot. Local task slots remain authoritative for JE-only work. Every commit and CI run must identify the exact source SHA; preserve completed history and failure evidence. The production signed-release workflow remains separate and must not be repurposed for Debug APK work.

JE product, BLE/P1, OTA, Firmware, security, localization, persisted-data, release and physical-safety contracts remain binding.

## DEC-BRAIN-019 current role clarification
Parent Eksekusi is global Child Code Full equivalent and never runs App builds. JE Build App remains Child-local and task-scoped through WRITE_OBJECTIVE/WRITE_SCOPE. Parent Diskusi is global Child-Diskusi equivalent, with role-relevant cross-repository read/write.
