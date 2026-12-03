# JE X FYZ Child Operating Model

All three Child conversations have full-repository read access. Role boundaries define the work specialization and exact task-scoped write authority; they are not folder-based read restrictions.

| Role | Work specialization | Write authority |
|---|---|---|
| Diskusi! | Discussion, requirements, research, decisions and coordination | Canonical discussion checkpoint, status, handover, memory, approved decision records and task packets only; no implementation or external build effects |
| Eksekusi Code Full! | App/Firmware and repository implementation | Full-repository read; writes only paths and operations in the active CODE_WORK_PACKAGE or Parent global work order |
| Eksekusi Build App! | Flutter/Android validation, Debug APK, QC, artifact verification and bounded build repairs | Full-repository read; writes only exact App/build paths and operations in the active BUILD_APP_TASK REPAIR_ALLOWLIST, up to MAX_REPAIR_CYCLES |

## Build App repair contract

- Every BUILD_APP_TASK identifies exact source SHA/tree, build mode, workflow, trigger, expected artifact, QC gates, exclusions, explicit REPAIR_ALLOWLIST, MAX_REPAIR_CYCLES and stop conditions.
- Default maximum is 3 repair cycles. A higher cap requires explicit task-specific authorization.
- The task allowlist names exact paths and permitted operations. The workflow must reject any repair commit whose complete diff since the task source base is outside that allowlist.
- Repairs are minimal and based on observed job logs. Do not add features, change product requirements, weaken tests, hide failures or modify Firmware.
- Dependency/lockfile changes, new packages, signing/secrets, permission escalation, production release/publication, device/serial/GPIO, flashing and physical actions remain separately gated and excluded by default.

## Authorization and evidence

A READY Parent Brain package may authorize exact JE paths across repositories without a duplicate JE-local task slot. Local task slots remain authoritative for JE-only work. Every commit and CI run must identify the exact source SHA; preserve completed history and failure evidence. The production signed-release workflow remains separate and must not be repurposed for Debug APK work.

JE product, BLE/P1, OTA, Firmware, security, localization, persisted-data, release and physical-safety contracts remain binding.
