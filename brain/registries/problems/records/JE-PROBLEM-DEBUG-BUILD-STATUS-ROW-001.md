# JE-PROBLEM-DEBUG-BUILD-STATUS-ROW-001 — Debug Build preflight rejects the valid BUILD_APP_TASK row

- Status: READY_FOR_REPAIR.
- Category: CI-WORKFLOW / BUILD.
- First reported: 2026-12-04 (Asia/Jakarta).
- Last updated: 2026-12-04 (Asia/Jakarta).
- Reporter / source: USER-REPORTED lane expectation, then SOURCE-INSPECTED and LOG-VERIFIED defect.
- Severity / priority: MEDIUM.
- Confidence: HIGH.

## Owner-reported problem

The owner expects the dedicated Build App lane to execute the Android Debug Build task after it is explicitly triggered from that lane. Code Full must remain source-quality validation only and must not automatically create an APK. The owner-triggered Build App attempt did start an Actions run, but the Debug Build did not proceed.

This record is the durable recovery entry for the first failed attempt. A new Diskusi chat must load this record and continue from the next action; the owner must not need to restate the incident.

## Expected versus observed behavior

- Expected: The owner-authored Build App trigger for the exact READY task is accepted. The workflow validates the task packet, source SHA/tree and Source Validation run/job before continuing to Flutter/Android checks and Debug APK QC.
- Observed: Issue #52 opened the non-publishing Debug Build workflow, but run #47294833623 failed in the preflight task-slot guard before the task packet or Source Validation API provenance was checked.
- User impact: A valid READY Build App task could not reach the build/QC stages.
- Frequency / recurrence: One confirmed attempt recorded so far; subsequent attempts must be appended here.

## Affected system and environment

- Component / feature: GitHub Actions owner-triggered Android Debug Build task preflight.
- Repository / branch: TenzoNkz/JEXFYZ-App, main.
- Run source SHA / main SHA: 52f7d1da14fd468bab9549070e387935917107a3.
- Exact Build App source SHA: d738bab10174a80a12c3fe0468d930b1c2cb7850.
- Exact Build App source tree SHA: e139de094ab4baccb3e2cbe76cc6f05c403b91d9.
- Affected paths:
  - .github/workflows/jexfyz-app-debug-build.yml
  - brain/operations/00_WORK_STATUS.md (canonical row consumed by the guard)
  - brain/operations/CHAT_TRANSFER.md (canonical task packet consumed by the guard)
- Related issue / task / decision IDs: GitHub issue #52; Code task JE-DEBUG-STATUS-ROW-PARSER-001; Build App task JE-DEBUG-APK-LATEST-001; Parent decision DEC-BRAIN-020; Parent finding FIND-BRAIN-020.

## Reproduction and evidence

1. The owner-authored issue #52 was opened with the existing exact Build App title, marker, task ID and expected source SHA.
2. The issue event started Debug Build run #47294833623, job 144911714659, attempt 1.
3. Runner setup and checkout of main succeeded. Step 3, Verify owner trigger, task contract, repair ancestry, source tree and Source Validation provenance, failed.
4. Flutter project verification, Java/Flutter setup, locked dependency resolution, formatter, analyzer, Flutter tests, Android Debug APK build, APK metadata/certificate checks, upload, download and artifact round-trip steps were all SKIPPED. The run produced zero artifacts.
5. The current status row stored the exact task ID inside Markdown backticks, followed by a semicolon and run-only metadata.
6. The workflow uses fixed-string grep checks that expect the bare task ID immediately followed by the Markdown table delimiter. Those checks do not match the actual valid row. This is the confirmed root cause of the preflight failure.
7. The separate production signed-release workflow run #47294833380 was SKIPPED; no release or publication occurred.

Evidence links:
- Owner trigger issue: https://github.com/TenzoNkz/JEXFYZ-App/issues/52
- Debug Build run #47294833623: https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/47294833623
- Job ID: 144911714659
- Skipped production workflow run #47294833380: https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/47294833380
- Source Validation for Build App source: run #47277230951, job 144853834175, SUCCESS on exact source SHA d738bab10174a80a12c3fe0468d930b1c2cb7850.

## Diagnosis

- Root cause: CONFIRMED.
- Explanation: The Debug Build preflight uses grep -Fq to match a status row with the task ID in bare text and directly before |. The canonical 00_WORK_STATUS.md row wraps the exact task ID in Markdown backticks and appends a semicolon plus WRITE_SCOPE=NONE and MAX_REPAIR_CYCLES=0 metadata. Both READY and IN_PROGRESS comparisons therefore fail even though the row is valid.
- Supporting evidence: Complete log for job 144911714659, plus source inspection of .github/workflows/jexfyz-app-debug-build.yml and the exact status file at the run SHA.
- Alternative causes ruled out: The issue title/marker/body and owner author matched; runner setup and checkout succeeded; the failure occurred at the task-row guard. This run does not establish whether later Source Validation API checks or Flutter/Android stages pass, because they were never reached.
- Unknowns / limitations: The parser fix has not yet been implemented or revalidated. No Debug APK was built.

## Resolution plan and authorization

- Matching CODE_WORK_PACKAGE: JE-DEBUG-STATUS-ROW-PARSER-001 — READY_FOR_EXECUTION_COMMAND.
- Matching BUILD_APP_TASK: JE-DEBUG-APK-LATEST-001 — READY_FOR_BUILD_COMMAND, run-only (WRITE_OBJECTIVE=NONE, WRITE_SCOPE=NONE, MAX_REPAIR_CYCLES=0).
- Authorized implementation paths are defined by the live Code Full task packet. At the time of this record, its implementation paths are .github/workflows/jexfyz-app-debug-build.yml and tests/repository/test_je_app_workflow_contract.py. Diskusi may update only its own canonical checkpoint/status/memory records. Re-fetch the active packet and current allowlist before action.
- Do not add a workflow_run or ordinary Code Full-to-APK trigger. Preserve owner-only initial Build App initiation. Since issue #52 is already open and its opened event has been consumed, use the task's owner-only workflow_dispatch fallback after Code Full's exact-SHA CI closeout; do not create a duplicate issue.
- Explicit exclusions: App/Firmware implementation, dependencies/lockfiles, production release workflow, signing/secrets, permission escalation, issue mutation, workflow dispatch/retry from Diskusi or Code Full, APK/AAB/artifacts from Diskusi or Code Full, Firmware compile/flash, BLE/P1, OTA, device/serial/GPIO and physical operations.

## Acceptance criteria

1. The Debug Build preflight uniquely identifies the current BUILD_APP_TASK row and parses its exact task ID/state while accepting the canonical Markdown backticks and run-only suffix.
2. The parser accepts a valid READY row and a valid IN_PROGRESS row; rejects missing, duplicated, ambiguous, mismatched, prefix-colliding, NONE, DRAFT and unknown-state rows.
3. Regression tests cover the canonical row shape and fail-closed invalid/ambiguous cases.
4. All existing owner, main-branch, exact task, SHA/tree, Source Validation API, repair scope/cycle, Flutter, APK identity/signature, checksum and artifact round-trip gates remain unchanged and pass.
5. Documentation Validation and Source Validation reach terminal SUCCESS on the exact final Code Full implementation SHA. The Build App workflow is then dispatched only from the dedicated Build App lane using the existing task's owner-only fallback.
6. The Debug Build run reaches the Flutter/Android stages and produces a verified Debug APK artifact only if all preflight and downstream gates pass. This acceptance has not yet been met.

## Resolution evidence

- Fix commit / exact SHA: NOT RUN.
- Tests / CI on fix: NOT RUN.
- Debug APK build / artifact: NOT RUN.
- Current disposition: OPEN — READY_FOR_REPAIR.
- No source fix or Build App retry is claimed.

## Occurrence and handoff history

- 2026-12-04 — First confirmed owner-triggered attempt. Issue #52 started run #47294833623; step 3 rejected the valid task-status row. The incident was diagnosed from the live workflow source and complete job log. The linked Code Full parser-fix task was prepared. No retry or duplicate issue was created.

## Resume without the original chat

- Search terms: Debug Build preflight; BUILD_APP_TASK; exact task ID row; backticks; run-only suffix; issue #52; run #47294833623.
- Current exact problem status: READY_FOR_REPAIR.
- Files and evidence to re-fetch: active CHAT_TRANSFER.md, 00_WORK_STATUS.md, .github/workflows/jexfyz-app-debug-build.yml, tests/repository/test_je_app_workflow_contract.py, issue #52, Debug Build run/job #47294833623/144911714659 and Source Validation run #47277230951.
- Task packet to consume: JE-DEBUG-STATUS-ROW-PARSER-001 in CHAT_TRANSFER.md.
- One precise next action: Start Eksekusi Code Full!, consume the READY parser-fix task, fix the guard and regression tests, and require exact-SHA Documentation Validation and Source Validation; do not build or dispatch the APK from Code Full.
- After Code Full closeout: Start Eksekusi Build App!, re-check the same Build App task and use its owner-only workflow_dispatch fallback with the unchanged task ID and source SHA. Issue #52 is already open; do not create a duplicate issue.
- Owner input required: NONE at this checkpoint; ask only if live evidence introduces a new material choice or authorization requirement.
