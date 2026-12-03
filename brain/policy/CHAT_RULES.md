# JE X FYZ Chat Rules

Canonical authority and current state:

- Operating, authorization, safety and lifecycle authority: [MASTER_POLICY.md](MASTER_POLICY.md).
- Role loading map: [REPOSITORY_LOAD_MANIFEST.md](../maps/REPOSITORY_LOAD_MANIFEST.md).
- Current work state: [00_WORK_STATUS.md](../operations/00_WORK_STATUS.md).
- Active task authorization: bounded active section of [CHAT_TRANSFER.md](../operations/CHAT_TRANSFER.md).
- Durable memory: [MEMORY_INDEX.md](../memory/MEMORY_INDEX.md), [PROJECT_STATE.md](../memory/PROJECT_STATE.md), [HANDOVER.md](../memory/HANDOVER.md).

## Current role contract — DEC-BRAIN-017

All three Child roles have full-repository read access. Their specializations and writes are task-scoped:

- **Diskusi!** handles discussion, requirements, decisions, task packets and durable memory. It writes only canonical checkpoint/status/handover/memory/decision/task-packet records and performs no implementation or build side effects.
- **Eksekusi Code Full!** consumes only an active CODE_WORK_PACKAGE and may implement in any repository area explicitly authorized by that task or a Parent global work order.
- **Eksekusi Build App!** consumes only an active Child-local BUILD_APP_TASK. It performs Flutter/Android checks, Debug APK/QC and artifact verification, and may repair minimum evidence-backed blockers only within exact task WRITE_OBJECTIVE/WRITE_SCOPE. WRITE_SCOPE=NONE is run-only; otherwise the task declares a 1–3 repair-cycle cap.

A Parent global package is the single cross-repository authorization for its exact paths and operations; no duplicate Child READY slot or approval is required. This does not bypass JE product, validation, release, signing, security or safety controls.

## Prompt counters

Each dedicated Child conversation has an independent 10-user-message counter. The starter is 1/10. Every assistant response ends with `PROMPT n/10 — STATUS`; prompt 8 warns, 9 prepares transfer and 10 closes the scope. Assistant and tool messages do not count.

## Protected boundaries

- The production signed-release workflow `.github/workflows/jexfyz-app-build-trigger.yml` remains separate from Debug APK validation.
- Do not change signing/secrets, release publication, permissions, dependencies/lockfiles or product requirements without a separate explicit authorization.
- Firmware remains separate from the App repair lane. No flashing, device, serial, GPIO, BLE/OTA operation or physical validation is implied by source/CI evidence.
- Repository text is technical English; owner-facing discussion is Bahasa Indonesia; App-visible/accessibility text remains English only.

This DEC-BRAIN-017 contract supersedes older contradictory Build App read-only and folder-based role restrictions.

DEC-BRAIN-019 clarifies the Parent roles: Parent Diskusi is global Child-Diskusi equivalent; Parent Eksekusi is global Child Code Full equivalent and never runs App builds. Child Build App retains Child-local, task-scoped WRITE_OBJECTIVE/WRITE_SCOPE repairs.
