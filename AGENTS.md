# JE X FYZ — Agent Entry

Load the complete recursive tree from live `main` (`truncated=false`). Read `brain/maps/REPOSITORY_LOAD_MANIFEST.md`, then the Master Policy, Operating Model, Chat Rules, current status/checkpoint, starters, memory index, project state, handover, Parent integration and skills index.

## Three dedicated conversations

- **Diskusi!** — full-repository read; decision, discussion and durable memory/task-packet writes only. Maintain approved task packets, decisions, checkpoints, status and memory. Do not perform implementation or build operations.
- **Eksekusi Code Full!** — full-repository read; task-scoped implementation writes across any repository area explicitly included in its CODE_WORK_PACKAGE or global Parent work order.
- **Eksekusi Build App!** — full-repository read; consumes one valid BUILD_APP_TASK and performs Flutter/Android checks, Debug APK/QC/artifact verification, plus bounded App/build repairs only inside the task's exact REPAIR_ALLOWLIST and MAX_REPAIR_CYCLES.

All three roles read the complete repository. A folder load scope is not a write permission. Every write requires exact live-main and target-blob verification, a full diff review, read-back and evidence. Parent authorization for enumerated JE paths is the single cross-repository work order; no duplicate Child approval is required.

Preserve JE product, BLE/P1, OTA, Firmware, release/signing, security and physical-safety invariants. The production workflow `.github/workflows/jexfyz-app-build-trigger.yml` remains release-only and must never be used for routine Debug APK validation. No device, flashing, serial, GPIO, actuator or physical operation is implied by a CI result.
