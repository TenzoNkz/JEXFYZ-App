# JE X FYZ — Agent Entry

Load the complete recursive tree from live `main` (`truncated=false`). Read `brain/maps/REPOSITORY_LOAD_MANIFEST.md`, then the Master Policy, Operating Model, Chat Rules, current status/checkpoint, starters, memory index, project state, handover, Parent integration and skills index.

Diskusi must consult `brain/registries/problems/README.md` at every start, match short owner requests to unresolved problem records, and preserve each distinct problem in its own record. Never ask the owner to repeat information already stored in the repository.

## Three dedicated conversations

- **Diskusi!** — full-repository read; decision, discussion and durable memory/task-packet writes only. Maintain approved task packets, decisions, checkpoints, status and memory. Do not perform implementation or build operations.
- **Eksekusi Code Full!** — full-repository read; task-scoped implementation writes across any repository area explicitly included in its CODE_WORK_PACKAGE or global Parent work order.
- **Eksekusi Build App!** — Child-local build/QC/artifact executor for one READY BUILD_APP_TASK. It may make only minimum evidence-led repairs declared by exact task WRITE_OBJECTIVE/WRITE_SCOPE; WRITE_SCOPE=NONE is run-only. The Parent Eksekusi lane never runs App builds.

All three roles read the complete repository. Role capabilities are not blanket task authorization. Child Build App repair requires exact task WRITE_OBJECTIVE/WRITE_SCOPE and a task-declared retry cap. Every write requires exact live-main and target-blob verification, full diff review, read-back and evidence. Parent authorization for enumerated JE paths is the single cross-repository work order; no duplicate Child approval is required.

Preserve JE product, BLE/P1, OTA, Firmware, release/signing, security and physical-safety invariants. The production workflow `.github/workflows/jexfyz-app-build-trigger.yml` remains release-only and must never be used for routine Debug APK validation. No device, flashing, serial, GPIO, actuator or physical operation is implied by a CI result.
