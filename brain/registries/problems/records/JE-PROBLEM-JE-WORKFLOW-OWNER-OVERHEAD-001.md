# JE-PROBLEM-JE-WORKFLOW-OWNER-OVERHEAD-001 — Owner-facing execution process too complicated

- Status: SUPERSEDED.
- Category: PROCESS / CI / DEVELOPER-EXPERIENCE.
- First reported: 2026-12-09 (Asia/Jakarta).
- Last updated: 2026-12-29 (Asia/Jakarta).
- Reporter / source: USER-REPORTED.
- Severity / priority: HIGH — repeated workflow friction blocks ordinary delivery.
- Confidence: HIGH — the current prompts, task checker, validation workflows and signed-release trigger explicitly require multiple lane handoffs, separate validation evidence and owner-authored SHA-bearing issue events.

## Owner-reported problem

The owner reports that the JE workflow has become far too complicated. Routine changes require switching between multiple project conversations and manually matching SHA values and other technical provenance. The owner asked to fix the entire working method, not merely to explain the current process.

## Expected versus observed behavior

- Expected: One JE project conversation carries a normal request through requirement recovery, implementation, regression tests, unified validation, signed App delivery when authorized, in-scope repair and final reporting. The owner gives one instruction and does not find/copy SHAs, run/job IDs, tree/blob IDs, task IDs or create a GitHub issue.
- Observed: The former process uses separate Diskusi / Code Full / Build App conversations and counters; separate Source and Documentation Validation workflows; task packet/status handoffs; and a fresh owner-authored GitHub issue with an exact task ID and EXPECTED_SOURCE_SHA for each signed-build attempt.
- Impact: The owner must operate internal repository/CI machinery instead of describing the desired result. A routine source change can feel blocked by administrative chat and ID matching.

## Root-cause evidence

- `brain/operations/CHAT_TRANSFER_PROMPTS.md` contains three large role-specific starters.
- `brain/policy/MASTER_POLICY.md`, `OPERATING_MODEL.md` and `CHAT_RULES.md` prescribe separate conversations and independent counters.
- `.github/workflows/jexfyz-app-validation.yml` and `.github/workflows/documentation-validation.yml` are separate automatic workflows whose success must be reconciled.
- `.github/workflows/jexfyz-app-build-trigger.yml` listens for an owner-authored issue containing a task ID and copied EXPECTED_SOURCE_SHA.
- `scripts/check_task_slots.py` requires the three lane starters and stores source/documentation run/job/SHA provenance in the active task packet.

## Approved resolution direction — DEC-JE-026

- One owner-facing JE conversation and one owner-message counter. Keep internal task records as authorization/audit data, not chat routing.
- One Validation Only workflow/job for locked Flutter dependencies, formatter, analyzer, full Flutter tests, repository Python/task-slot tests and Markdown link checks.
- Standalone Documentation Validation becomes manual-only, not a second required gate.
- The signed-release workflow starts automatically from a successful Validation Only workflow_run on main only when the validated commit deliberately updates both task metadata records. It resolves source/task information internally.
- Keep exact SHA, run/job, ancestry and artifact identity checks as machine-enforced integrity controls. They must never be owner action items.
- Preserve DEC-BRAIN-024 release authority, APP_REPAIR_DOMAIN_V2 fail-closed repair boundaries, signer identity, BLE/P1, OTA, Firmware, data, security and physical-safety constraints.

## Verification acceptance

1. The repository exposes one short owner-facing Perbaiki! starter; legacy three-chat prompts are superseded, not deleted from history.
2. Task-slot and workflow contract tests enforce one starter, one unified validation run/job and no owner-authored issue/SHA trigger.
3. Unified Validation Only passes all Flutter, repository, task-slot and Markdown checks on the current main commit.
4. The signed workflow independently validates the successful workflow_run event/job, owner/main/current source, active task metadata, ancestry, task status, V2 classifier and protected release invariants.
5. A successful validation without an intentional active task metadata handoff is a no-op; a valid handoff automatically starts signed delivery.
6. Signed APK, matching source archive, certificate, tag and downloaded bytes remain fully verified before reporting Release success.
7. CI success does not imply Firmware compilation, Android/OEM visual acceptance, BLE/OTA runtime or physical safety.

## Current state and next action

- The one-workspace policy, one starter, combined Validation Only workflow, workflow_run release trigger, checker changes, regression tests, documentation and memory updates have been prepared as one governance patch.
- No App/Firmware implementation source, App-owned test/golden, APK, signing, Release, device or physical action is part of this process patch.
- Status remains FIX_APPLIED_NOT_VERIFIED until the single unified Validation Only workflow reaches terminal SUCCESS on the committed main state. If it fails, correct the in-scope process/test/workflow root cause without returning the owner to a different chat.

## Supersession disposition — DEC-BRAIN-043 / DEC-BRAIN-044 — 2026-12-29

The original acceptance criterion requiring one owner-facing JE chat and one JE counter has been superseded by the owner's current model: Brain-Memory Parent uses `Diskusi!` and `Eksekusi!`; every JE/LOGOS Child retains `Diskusi!`, `Eksekusi Code Full!` and `Eksekusi Build App!`. Do not reactivate the retired one-JE-chat / `Perbaiki!` requirement.

The independent automation objective remains verified on current pre-note JE main `0e41e8ce00fe59eabaebbaad907af76417671b78`: Validation Only run `52506985567` / job `162442931027` terminal SUCCESS. The workflow completed locked dependency resolution, formatter, analyzer, all Flutter tests and `141/141` repository/task-slot/Markdown tests (including the two historical failing test modules). The Debug Build workflow was SKIPPED because no active task metadata handoff existed.

This record is retained as superseded process history. Any new friction under the selected three-Child-chat model must be filed against the current process rather than reopening this retired acceptance contract. No App/Firmware source, Build App configuration/workflow, issue, APK, signing, Release or physical operation changed as part of this disposition.
