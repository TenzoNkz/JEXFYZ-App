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
- **Eksekusi Build App!** consumes only an active Child-local BUILD_APP_TASK. For the DEC-BRAIN-024 signed-release task, `WRITE_SCOPE=APP_REPAIR_DOMAIN_V2` grants autonomous evidence-led repair across App source/tests, Android/native build configuration, necessary dependency/toolchain causes, the signed Build App and Source Validation workflows, repository build tooling/contract tests, Build App notes/template and its own operational metadata. It must preserve every existing test and source/validation/signing/release gate. `WRITE_SCOPE=NONE` remains run-only for other task modes.

A Parent global package is the single cross-repository authorization for its exact paths and operations; no duplicate Child READY slot or approval is required. This does not bypass JE product, validation, release, signing, security or safety controls.

## Prompt counters

Each dedicated Child conversation has an independent 10-user-message counter. The starter is 1/10. Every assistant response ends with `PROMPT n/10 — STATUS`; prompt 8 warns, 9 prepares transfer and 10 closes the scope. Assistant and tool messages do not count.

## DEC-JE-025 — One-prompt execution and lane ownership

One initial command drives the selected executor through its full authorized task, all evidence-backed fixes inside its exact scope, and every required verification until acceptance or a concrete blocker. Code Full owns source-level implementation and exact-SHA Documentation/Source Validation only; its handoff to Build App after successful closeout is intentional. Build App owns the linked signed-release task and repairs all failures inside active `APP_REPAIR_DOMAIN_V2`, including its own signed workflow, without returning fixable V2 failures to Code Full or Diskusi. Preserve exact allowlists, the fixed V2 classifier, task markers/cycle accounting, every existing test, read-only Source Validation, owner-authored fresh issue events and all security/release/safety gates. `WRITE_SCOPE=NONE` remains run-only and historical finite scopes/cycle limits remain unchanged. See [MASTER_POLICY.md](MASTER_POLICY.md) and [OPERATING_MODEL.md](OPERATING_MODEL.md) for the normative loop.

## Protected boundaries

- The production signed-release workflow `.github/workflows/jexfyz-app-build-trigger.yml` remains separate from Debug APK validation.
- Build App may repair its own guarded Release/validation workflow and evidenced dependency/toolchain causes only inside `APP_REPAIR_DOMAIN_V2`; it may not access or change secret values/private signing keys, rotate the production signer/certificate, alter App ID/version, weaken owner/exact-SHA/source-validation/least-privilege/security/release gates, or expand product requirements.
- Firmware remains separate from the App repair lane. No flashing, device, serial, GPIO, BLE/OTA operation or physical validation is implied by source/CI evidence.
- Repository text is technical English; owner-facing discussion is Bahasa Indonesia; App-visible/accessibility text remains English only.

This DEC-BRAIN-017 contract supersedes older contradictory Build App read-only and folder-based role restrictions.

DEC-BRAIN-019 clarifies the Parent roles: Parent Diskusi is global Child-Diskusi equivalent; Parent Eksekusi is global Child Code Full equivalent and never runs App builds. Child Build App retains Child-local, task-scoped WRITE_OBJECTIVE/WRITE_SCOPE repairs.


## DEC-BRAIN-021 — Child App delivery lifecycle, bounded self-repair and separate Release

- Keep exactly three independent Child conversations: Diskusi!, Eksekusi Code Full! and Eksekusi Build App!, each with its own 10-owner-prompt counter. Do not create a fourth Release chat.
- Preserve the sequence: approved Code Full implementation → source-quality CI only → terminal exact-SHA Source Validation SUCCESS → owner-triggered Child Build App → task-scoped self-repair when explicitly authorized → complete QC and one verified non-publishing APK artifact → a later, separately owner-authorized Release.
- Code Full pushes and Source Validation success never initiate Android packaging. Initial Build App entry remains the exact owner-authored issue or owner-only workflow_dispatch in the Child Build App lane. Ordinary pushes must be a no-op.
- A Build App repair continuation is accepted only for the same unique active BUILD_APP_TASK in IN_PROGRESS, REPAIR_RETRY_ENABLED=YES, a real failing run/job/step record, a task-specific commit marker, a remaining 1–3 cycle budget, and an exact complete-diff match to the task's MODIFY/ADD/DELETE WRITE_SCOPE. No wildcards, implicit directories, unlisted metadata or workflow self-writes are allowed. WRITE_SCOPE=NONE requires WRITE_OBJECTIVE=NONE and MAX_REPAIR_CYCLES=0.
- Before any Android packaging on a repair commit, the workflow must find and verify a terminal-success Source Validation run and successful job from .github/workflows/jexfyz-app-validation.yml for the exact pushed commit SHA; run/job provenance must not be inferred from the base-source packet. Initial owner-triggered runs must verify the task's exact source-validation run/job through the Actions API as well.
- Repair continuation must preserve the exact source ancestry/tree, current task identity, owner/branch restrictions, read-only token permissions, pinned actions, dependency/secret/signing boundaries, APK identity/QC and exactly-one artifact SHA/size/byte-for-byte round trip. No automatic retry loop or permission escalation.
- Release is a later stage in this same Child Build App conversation and needs separate explicit owner authorization bound to the completed task/source/artifact, version/tag, notes/channel and signing gates. The JE production signed Release workflow remains separate and unchanged. No Debug Build or Code Full event may publish a Release.
- Exclude dependency/lockfile and toolchain upgrades, secrets/signing, production publication, Firmware, BLE/P1, OTA, device/serial/GPIO, flashing and physical operations unless a separate owner decision explicitly authorizes them.
