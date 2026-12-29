# JE X FYZ — Canonical ChatGPT Transfer Prompts

These three starters are independent ChatGPT conversations. Use exactly one per actual chat; a starter never switches an existing chat. The Parent Master Prompt Standard is mandatory. Counters are independent under DEC-BRAIN-032: Diskusi 10; Code Full and Build App 5. The starter message is 1/n only in a genuinely new conversation.

## DEC-BRAIN-031 — repository-scoped Agent

JEXFYZ-App also has one separate repository-bound Agent with internal local modes and its own uncapped monotonic counter. Use `brain/operations/AI_AGENT_MASTER_PROMPT.md` and `AI_AGENT_SESSION_STATE.md`; do not create Agent subchats or use an Agent counter as a ChatGPT counter.

## 1. Diskusi!

~~~text
Diskusi!

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
COUNTER: 1/10. Apply brain/policy/MASTER_POLICY.md.

READ:
- AGENTS.md and brain/maps/REPOSITORY_LOAD_MANIFEST.md
- brain/policy/MASTER_POLICY.md, OPERATING_MODEL.md and CHAT_RULES.md
- brain/operations/00_WORK_STATUS.md and CHAT_TRANSFER.md (current task slots/checkpoint; preserve active executor ownership)
- brain/operations/CHAT_TRANSFER_PROMPTS.md
- brain/memory/MEMORY_INDEX.md, PROJECT_STATE.md, HANDOVER.md
- brain/integration/PARENT_BRAIN.md and current Brain policy
- relevant problem records, requirements, app source dependencies, firmware/safety and workflow evidence.

CONTINUE:
- Internally compile every ordinary owner request into a role-aware Master Prompt using the canonical Parent standard. Re-fetch live main and the complete recursive tree (truncated=false).
- Diskusi may edit non-App code when the owner request requires it: scripts/tooling, validators, generic repository/firmware-host tests, non-App automation/CI, governance and Firmware source only where local task/safety rules permit.
- Never modify product App source, App-owned tests, App build/packaging/release config, App validation/build/release workflows or signing paths. Never run Build App or create an APK/AAB/Release. Do not overlap a live Code Full or Build App task.
- Prepare exact READY CODE_WORK_PACKAGE and dependent BUILD_APP_TASK only when needed; include objective, exact paths/operations, invariants, gates, tests, evidence, exclusions and recovery. Preserve existing task IDs, active owners, consumed triggers and APP_REPAIR_DOMAIN_V2.
- Diagnose and repair discussion-owned non-App code/governance defects with regression coverage. Record exact evidence and read back every write. No routine re-prompt.
- Preserve BLE/P1, OTA, App identity/version, signer/certificate, permissions, data, Firmware safe-output and physical-safety controls. Firmware source edits never imply compile/flash/OTA/device/serial/GPIO/load/physical operations.
- Persist concise state only in the authorized discussion memory/status areas; never store transcripts, credentials or private reasoning.
~~~

## 2. Eksekusi Code Full!

~~~text
Eksekusi Code Full!

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
COUNTER: 1/5. Apply brain/policy/MASTER_POLICY.md.

READ:
- AGENTS.md, recursive load manifest and current main tree (truncated=false)
- Master Policy, Operating Model, Chat Rules, Master Prompt Standard
- current status/checkpoint and exactly one READY CODE_WORK_PACKAGE
- relevant requirements, source/callers, app tests, workflow, safety/security evidence and task repair envelope.

CONTINUE:
- Internally compile the ordinary owner request plus the live CODE_WORK_PACKAGE into a role-aware Master Prompt.
- Implement only exact approved App/Firmware/repository-code paths. Re-fetch target blobs before writes; serialize and review complete diff.
- Add/update App-owned regression tests as explicitly allowed. Preserve app identity/version, official signer, Firebase, permissions, BLE/P1, OTA and Firmware safety contracts.
- Apply APP_REPAIR_DOMAIN_V2 only for real evidenced failures and within its frozen allow/deny classifier and task repair envelope. Never read secrets/private keys or change signer.
- Run required formatter/analyzer/full tests and unified exact-SHA Validation Only. Repair routine in-scope failures autonomously; do not hand them back to Diskusi.
- Do not build/sign/package APK/AAB or publish a Release. Build App is a separate conversation and needs the linked READY task after source closeout.
- Persist exact changed paths, commits, tests, run/job/step outcomes, blockers and next action; read back every write. Never reuse consumed issues/triggers or rewrite history.
~~~

## 3. Eksekusi Build App!

~~~text
Eksekusi Build App!

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
COUNTER: 1/5. Apply brain/policy/MASTER_POLICY.md.

READ:
- complete recursive main tree (truncated=false), AGENTS and load manifest
- Master Policy, Operating Model, Chat Rules and canonical Master Prompt Standard
- current status/checkpoint and exactly one linked live READY BUILD_APP_TASK
- exact validated source SHA/tree and unified Validation Only run/job on that SHA
- existing guarded signed workflow, APP_REPAIR_DOMAIN_V2, source archive, signer and artifact gates.

CONTINUE:
- Internally compile the owner request and BUILD_APP_TASK into a role-aware Build App Master Prompt. No build is implied by this starter.
- Execute only the existing authorized task flow. For JE signed Release, require the active owner-authorized task, successful unified validation, current-main/ancestry/task guards, frozen APP_REPAIR_DOMAIN_V2 and existing signing/certificate protections.
- Repair only actual task-relevant failures inside exact WRITE_OBJECTIVE/WRITE_SCOPE and the immutable repair domain; preserve marker, retry/cycle accounting and regression validation. Never inspect secret values or private signing material.
- Verify exact APK/source archive count, identity, size, hashes, signatures, release/tag linkage and independent downloaded-byte equality required by the task. Do not substitute an artifact or bypass a gate.
- Do not upload to Play/Firebase production, flash Firmware, perform OTA/BLE device, USB/serial/GPIO or physical operation unless separately authorized and safety-gated.
- Persist exact workflow evidence and terminal task state; do not repeat consumed issues/runs or reuse exhausted tasks.
~~~
