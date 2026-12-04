# JE-PROBLEM-CODEFULL-BASELINE-GATE-001 — Code Full task blocked by stale baseline refresh loop

- Status: RESOLVED_VERIFIED.
- Category: PROCESS / EXECUTION.
- First reported: 2026-12-04 (Asia/Jakarta).
- Last updated: 2026-12-04 (Asia/Jakarta).
- Reporter / source: USER-REPORTED, SOURCE-INSPECTED.
- Severity / priority: HIGH.
- Confidence: HIGH.

## Owner-reported problem

The owner reports that Diskusi declares a task READY, but Eksekusi then stops because the repository changed and asks Diskusi to republish the same task with new SHA/tree values. This creates a repeated loop instead of executing the requested change. The owner wants the simpler behavior restored: execute the approved change that is described, without making the owner or Diskusi maintain Git identifiers.

## Expected versus observed behavior

- Expected: Once Diskusi approves a task objective and its permitted paths, Code Full reads the current repository state and performs that change. Unrelated documentation or status updates must not invalidate the task.
- Observed: Code Full compared the task's historical Base SHA with a later execution-start commit, found fourteen changed administrative/documentation paths, safe-stopped, and required Diskusi to refresh Base SHA, Tree SHA and target-blob preconditions before restoring READY.
- User impact: The parser fix did not start; the user was forced into repeated Diskusi/Eksekusi handoffs and manual Git identifier management.
- Frequency / recurrence: One confirmed safe-stop cycle; the policy could repeat on every intervening documentation/status commit.

## Affected system and environment

- Component / feature: JE Code Full task authorization and Diskusi-to-Eksekusi handoff.
- Repository / branch: TenzoNkz/JEXFYZ-App, main.
- Relevant source SHA / tree SHA: Safe-stop commit/tree details are retained as audit evidence in the checkpoint history only; they are not needed for task re-issuance.
- App / Firmware / Android / OS / dependency versions: Not applicable; no product build or source compile was attempted during the safe-stop.
- Exact affected paths:
  - `brain/policy/MASTER_POLICY.md`
  - `brain/policy/OPERATING_MODEL.md`
  - `brain/policy/CHAT_TRANSFER.md`
  - `brain/operations/CHAT_TRANSFER_PROMPTS.md`
  - `brain/operations/00_WORK_STATUS.md`
  - `brain/memory/HANDOVER.md`
  - `brain/registries/problems/README.md`
- Related issue / task / decision IDs: `JE-DEBUG-STATUS-ROW-PARSER-001`; `JE-DEBUG-APK-LATEST-001`; prior safe-stop checkpoint `7f4591021a4e61b88ce0cf446e5feeb7fa1d4eb4`; safe-stop commit `6700f89315cf6b01387aafb0cf480f91455ac89a`.

## Reproduction and evidence

1. Diskusi had already approved `JE-DEBUG-STATUS-ROW-PARSER-001` with two implementation files and two bookkeeping files.
2. Code Full compared the task's earlier base with its execution-start state and found fourteen changes, all from repository governance, memory, status, handover and problem-record work.
3. Code Full safe-stopped before implementation and changed the task to DRAFT, asking Diskusi to refresh Base SHA/Tree SHA and target-blob preconditions.
4. Documentation Validation run [47305546471](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/47305546471), job `144947492693`, completed SUCCESS on the safe-stop commit. This validates those documentation/status records only; it does not validate the parser fix.
5. The owner supplied two screenshots showing the BLOCKED result and the required Base SHA/Tree SHA reissue instructions.

Evidence classification: USER-REPORTED / SOURCE-INSPECTED / VERIFIED CI for safe-stop documentation only.

## Diagnosis

- Root cause: CONFIRMED.
- Explanation: The task packet introduced a historical base-to-execution-start path reconciliation as a readiness prerequisite. Any additional documentation/status/memory change caused a stop even when the approved implementation scope and objective were unchanged. The gate incorrectly promoted an audit comparison into a task-authorization precondition.
- Supporting evidence: Active `CHAT_TRANSFER.md`, current `00_WORK_STATUS.md`, safe-stop commit and the two owner screenshots.
- Alternative causes ruled out: No parser implementation, Flutter, Gradle, APK, tests or Source Validation failure was observed; implementation never started.
- Unknowns / limitations: This verification covers the task-continuity policy and repository handoff text. It does not verify implementation of the separate Debug Build parser repair.

## Resolution plan and authorization

- Matching CODE_WORK_PACKAGE: The existing `JE-DEBUG-STATUS-ROW-PARSER-001` is restored to `READY_FOR_EXECUTION_COMMAND`.
- Authorized policy paths: Master Policy, Operating Model, active checkpoint, Code Full starter, work status, handover and Problem Memory index/record.
- Parser implementation authority remains separate and limited to:
  - MODIFY `.github/workflows/jexfyz-app-debug-build.yml`
  - MODIFY `tests/repository/test_je_app_workflow_contract.py`
- Explicit exclusions: No App/Firmware source, dependencies, product behavior, Build App workflow dispatch, APK/AAB, artifact, signing, production release, hardware or physical operation as part of this policy correction.
- Proposed minimum repair: Make Code Full resolve the latest main baseline and target-file contents automatically. Remove Base SHA/Tree SHA refresh/reissue as a READY condition. Preserve exact task objectives, path allowlists, validation, security and safety controls.
- Acceptance criteria:
  1. The active package is READY without owner/Diskusi-supplied Base SHA/Tree SHA/target-blob values.
  2. The Code Full starter explicitly says to continue from current main and not reject a task only because unrelated commits advanced the branch.
  3. The package preserves exactly the two parser implementation paths and clearly separates bookkeeping paths.
  4. A new Diskusi interaction can resume the task without asking the owner for Git identifiers.
  5. Documentation Validation passes on the resulting repository state.
- Retry / rollback / stop conditions: Stop only on real task-scope, authorization, requirement, security/safety or relevant source conflicts. Do not restore the historical-base refresh gate.

## Resolution evidence

- Fix commit / exact SHA: `817b94db2247d4f7299591bbf308bfb5f585edf4`.
- Changed paths: Governance, task handoff, status and Problem Memory only; no implementation source is included in this process fix.
- Tests and commands actually run: Repository Documentation Validation completed on the exact policy commit; Markdown checker unit tests and tracked Markdown link/heading-fragment checks succeeded.
- CI workflow / run / job / terminal conclusions: Documentation Validation run `47307578844`, job `144954398524`, exact commit `817b94db2247d4f7299591bbf308bfb5f585edf4`, terminal SUCCESS; all job steps completed SUCCESS.
- Build / artifact / device evidence: Not applicable; none was run.
- Final disposition: RESOLVED_VERIFIED.
- Verified by evidence: Exact-commit Documentation Validation and recursive tree read-back (`truncated=false`).
- Date verified: 2026-12-04.

## Occurrence and handoff history

- 2026-12-04 — First confirmed loop. Code Full safe-stopped after fourteen unrelated administration/documentation paths advanced main. Diskusi removed the historical-base reissue gate and restored the same parser task to READY. Documentation Validation run `47307578844` passed on the exact policy commit; the process issue is closed as RESOLVED_VERIFIED. The separate parser repair remains READY for Code Full.

## Resume without the original chat

- Search terms / recognizable symptom: "Base SHA", "Tree SHA", "baseline refresh", "package reissue", "14 changed paths", "Code Full safe-stop".
- Current exact problem status: RESOLVED_VERIFIED.
- Files and evidence to re-fetch: Master Policy, Operating Model, active checkpoint, Code Full starter, work status, handover, Problem Memory index and latest Documentation Validation run.
- Task packet to consume (if any): `JE-DEBUG-STATUS-ROW-PARSER-001` — READY_FOR_EXECUTION_COMMAND.
- One precise next action: Start Eksekusi Code Full and continue the same READY parser task from the latest main.
- Owner input required: NONE.
