# JE-PROBLEM-DEBUG-BUILD-STATUS-ROW-001 — Debug Build preflight rejects the valid BUILD_APP_TASK row

- Status: SUPERSEDED — DEC-BRAIN-024 makes the signed GitHub Release lane the normal Build App route; a standalone Debug APK stage is not mandatory. Tasks 001/002/003 and issues #52/#53/#54 remain consumed history.
- Category: CI-WORKFLOW / BUILD.
- First reported: 2026-12-04 (Asia/Jakarta).
- Last updated: 2026-12-08 (Asia/Jakarta).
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
- Frequency / recurrence: Three confirmed owner-triggered preflight failures across task 001, task 002 and task 003. Earlier parser and Android wrapper incidents are preserved below; the latest task-003 failure is a fresh status-row formatting rejection.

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
- Unknowns / limitations: The parser correction passed exact-SHA Documentation Validation and Source Validation, but it has not yet been exercised by a post-fix Build App dispatch. No Debug APK or artifact has been produced.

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

- Fix commit / exact SHA: d9ba5fe15761765a7a44d0ef687c9d3f0bb31786 — SOURCE-INSPECTED; parser fix committed and read back.
- Documentation Validation: SUCCESS — run 47309636179 / job 144961367473 on exact SHA d9ba5fe15761765a7a44d0ef687c9d3f0bb31786; 60/60 repository tests passed, including parser regression coverage.
- Source Validation: SUCCESS — run 47309636633 / job 144961371303 on exact SHA d9ba5fe15761765a7a44d0ef687c9d3f0bb31786; locked dependencies PASS, formatter 63 files / 0 changed, analyzer SUCCESS, Flutter tests 366/366 PASS.
- Debug Build post-fix dispatch / APK / artifact: NOT RUN / NOT VERIFIED.
- Current disposition: OPEN — FIX_APPLIED_NOT_VERIFIED.
- The parser fix is verified at source/CI level; end-to-end Build App acceptance remains pending.

## Update — parser fix implemented; Build App end-to-end verification pending

- Updated: 2026-12-04 (Asia/Jakarta), following live Parent/Child repository audit.
- Lifecycle status: `FIX_APPLIED_NOT_VERIFIED`. The original preflight defect has a source-level correction and exact-SHA validation, but this problem remains open until the Child-owned Build App task passes the post-fix preflight and its required build/QC/artifact gates.
- Parser fix source commit: `d9ba5fe15761765a7a44d0ef687c9d3f0bb31786`.
- Current workflow blob: `0d921569f04dea6eb8955f0559fcffdaaa9b21eb` at `.github/workflows/jexfyz-app-debug-build.yml`.
- Regression test blob: `3a619e0a63e6271a22d493d95d37e6ebc50df93b` at `tests/repository/test_je_app_workflow_contract.py`.
- Documentation Validation: SUCCESS — run `47309636179`, job `144961367473`, exact SHA `d9ba5fe15761765a7a44d0ef687c9d3f0bb31786`; 60/60 repository tests passed, including the Bash parser regression cases; 141 Markdown files passed link/fragment checking.
- Source Validation: SUCCESS — run `47309636633`, job `144961371303`, exact SHA `d9ba5fe15761765a7a44d0ef687c9d3f0bb31786`; locked dependencies PASS, formatter 63 files / 0 changed, analyzer step SUCCESS, Flutter tests 366/366 PASS.
- The live workflow remains registered/active at `.github/workflows/jexfyz-app-debug-build.yml`. Its initial entry points remain the owner-authored issue event and owner-only `workflow_dispatch`; no Code Full `workflow_run` or ordinary push-to-build trigger was introduced.
- Issue [#52](https://github.com/TenzoNkz/JEXFYZ-App/issues/52) remains OPEN and already contains the exact task payload. Its initial issue event was consumed by pre-fix run [47294833623](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/47294833623), which failed at preflight step 3; the downstream Flutter and APK steps were skipped. Do not create another issue.
- Remaining acceptance: the dedicated Child `Eksekusi Build App!` lane must re-check task `JE-DEBUG-APK-LATEST-001` and use its existing owner-only `workflow_dispatch` fallback on `main`, with the unchanged source SHA `d738bab10174a80a12c3fe0468d930b1c2cb7850`. Verify the post-fix task preflight, then formatter/analyzer/tests, Debug APK metadata/certificate, artifact SHA-256 and byte-for-byte round trip. Parent Diskusi and Parent Eksekusi must not dispatch or build.
- No APK, artifact, release, signing, Firmware/device/physical operation is claimed.

## Occurrence and handoff history

- 2026-12-04 — First confirmed owner-triggered attempt. Issue #52 started run #47294833623; step 3 rejected the valid task-status row. The incident was diagnosed from the live workflow source and complete job log. The linked Code Full parser-fix task was prepared. No retry or duplicate issue was created.

## Resume without the original chat

- Search terms: Debug Build preflight; BUILD_APP_TASK; exact task ID row; backticks; run-only suffix; issue #52; run #47294833623.
- Current exact problem status: FIX_APPLIED_NOT_VERIFIED.
- Files and evidence to re-fetch: active CHAT_TRANSFER.md, 00_WORK_STATUS.md, .github/workflows/jexfyz-app-debug-build.yml, tests/repository/test_je_app_workflow_contract.py, issue #52, original pre-fix run/job #47294833623/144911714659, parser-fix SHA d9ba5fe15761765a7a44d0ef687c9d3f0bb31786 and exact-SHA Source/Documentation Validation runs #47309636633/#47309636179.
- Task packet already closed: JE-DEBUG-STATUS-ROW-PARSER-001. Do not reopen or duplicate it.
- One precise next action: Start/continue the dedicated Child Eksekusi Build App! conversation and consume READY task JE-DEBUG-APK-LATEST-001. Use owner-only workflow_dispatch on main with task_id=JE-DEBUG-APK-LATEST-001 and expected_source_sha=d738bab10174a80a12c3fe0468d930b1c2cb7850. Issue #52 is already open; do not create a duplicate issue.
- Owner input required: NONE at this checkpoint; ask only if live evidence introduces a new material choice or authorization requirement.

## Update — second independent task-packet heading preflight defect

- Updated: 2026-12-06 (Asia/Jakarta), after the owner-authorized Parent takeover.
- New occurrence: Owner issue #52 was reopened once to deliver its supported reopened event. Debug Build run [47676755543](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/47676755543), job 146168216491, attempt 1, failed at step 3, "Verify owner trigger, task contract, repair ancestry, source tree and Source Validation provenance". Runner setup, checkout and owner/title/marker/body checks succeeded. Every Flutter/Android/dependency/formatter/analyzer/test/APK/metadata/artifact step was SKIPPED. No APK or artifact was produced.
- Exact source/task evidence: run head/main SHA 414f681253183fe34b1815b37564ebaaaed05a4e; task source SHA d738bab10174a80a12c3fe0468d930b1c2cb7850; source tree e139de094ab4baccb3e2cbe76cc6f05c403b91d9; Source Validation run 47277230951 / job 144853834175 is API-verified SUCCESS on the exact task SHA.
- Second root cause: the workflow extracts the task packet with awk condition "$0 == heading". The canonical heading is "### BUILD_APP_TASK — JE-DEBUG-APK-LATEST-001 — Latest non-publishing Android Debug APK", so the exact equality does not match. The resulting packet is empty and the subsequent silent test -n "$packet" exits the guard. This occurs after the status-row parser and Source Validation provenance fields would otherwise be read; it is independent of the earlier backtick/suffix status-row issue.
- Fix objective: match the heading by exact task-ID prefix followed by the required em-dash delimiter, while accepting a bare exact heading for compatibility; stop at the next task heading. Reject prefix-colliding task IDs and add regression tests that execute the workflow's actual Bash extractor.
- New code work package: JE-DEBUG-PACKET-HEADING-EXTRACTOR-001 in the Parent takeover. Implementation is limited to .github/workflows/jexfyz-app-debug-build.yml and tests/repository/test_je_app_workflow_contract.py; this record and the two task-state metadata files are closeout evidence.
- Old Build App task JE-DEBUG-APK-LATEST-001 remains run-only and must not be broadened or retriggered. Issue #52 remains OPEN with its original payload; its reopened event is consumed. A fresh Build App task and owner issue are required after the corrected source SHA passes exact-SHA Source Validation and Documentation Validation.
- Current disposition: IN_PROGRESS — the parser correction has been committed for validation, but end-to-end Build App acceptance and APK/artifact remain NOT VERIFIED.


## Update — DEC-BRAIN-023 task 002 reaches Android project wrapper gate — 2026-12-07

- Owner-authorized task: `JE-DEBUG-APK-LATEST-002`, owner-authored issue [#53](https://github.com/TenzoNkz/JEXFYZ-App/issues/53), exact source baseline `0697991672d0fad8aa86fc3f3bab486c5c70858f`. Issue #52 remains immutable consumed history for task 001.
- Workflow repair commits were limited to the task's two exact implementation paths and two package-authorized execution metadata paths: cycle 1 `a5323a2bdf0b1eff24e1beb201da8b438b4b80e7`, cycle 2 `88f66e1b532f23d709a09265cb5f3242a11d6403`, cycle 3 `ae2f6490c3d40ad01c5818a75c04c3f2839d9ed2`. Exact `WRITE_SCOPE` remained `.github/workflows/jexfyz-app-debug-build.yml` and `tests/repository/test_je_app_workflow_contract.py`; repair budget is 3/3 exhausted.
- Exact-SHA Documentation Validation [run 47683021774](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/47683021774) / job `146188190907` SUCCESS and Flutter Source Validation [run 47683021831](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/47683021831) / job `146188191136` SUCCESS on final repair SHA `ae2f6490c3d40ad01c5818a75c04c3f2839d9ed2`.
- Owner-triggered Debug Build [run 47683021824](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/47683021824) / job `146188191395`, attempt 1: owner/task/source/repair/validation preflight passed; step 4 `Verify complete Flutter project` failed before Java/Flutter. The exact tree contains `app/pubspec.yaml` and `app/pubspec.lock` but does not contain `app/android/gradlew`, `app/android/gradlew.bat` or `app/android/gradle/wrapper/gradle-wrapper.jar`. API lookups for each missing path returned 404. All Java, Flutter, dependency, formatter, analyzer, tests, APK build, signing-metadata, upload/download and artifact-round-trip steps were SKIPPED; artifact list is empty.
- Disposition: BLOCKED — `ANDROID_WRAPPER_FILES_MISSING` and `MAX_REPAIR_CYCLES_REACHED (3/3)`. Retry flag is NO. Do not commit a fourth repair or add these project files under this task's workflow/test-only WRITE_SCOPE. A separately authorized task/package must supply/restore the Android wrapper baseline before a fresh Debug build attempt.
- Existing signed Release is NOT STARTED; no Release issue, tag update, signing secret access or asset mutation occurred because Debug APK/artifact acceptance failed. No App source/dependency/lockfile change, Firmware compile/flash, device/serial/GPIO or physical action occurred.


## Update — DEC-BRAIN-023 task 003 preflight status-row failure — 2026-12-07

- Verified against live GitHub Actions API after the active checkpoint was re-fetched. Owner-authored issue [#54](https://github.com/TenzoNkz/JEXFYZ-App/issues/54) remains OPEN and contains the exact task-003 trigger token and expected source SHA; its issue-open event has already been consumed.
- Active task: `JE-DEBUG-APK-LATEST-003`; source SHA `7e465596a302efa6aec4720732558ed425cbd1b5`; source tree `3ca00bc4fb382c478dbc3d0faf681ea52a75b391`. The authoritative task packet is in the active section of `brain/operations/CHAT_TRANSFER.md`.
- Debug run [47701429020](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/47701429020) / job `146246137307`, attempt 1, completed FAILURE on main at head SHA `53c6efb3313460d0e0b6e716c444153eab8c1150`. Step 3, “Verify owner trigger, task contract, repair ancestry, source tree and Source Validation provenance”, failed because the BUILD_APP_TASK status row did not contain the required backticked task ID.
- Steps 4–17, including Java/Flutter/Gradle setup, project verification, locked Pub, formatter, analyzer, Flutter tests, APK build, metadata/certificate checks, artifact upload/download and round-trip verification, were SKIPPED. The run produced zero artifacts.
- Task contract remains `WRITE_OBJECTIVE=NONE`, `WRITE_SCOPE=NONE`, `MAX_REPAIR_CYCLES=0`, `REPAIR_RETRY_ENABLED=NO`, cycles `0/0`. The consumed issue #54 must not be reopened, edited or reused; do not rerun the workflow, create a duplicate trigger or attempt a metadata repair within task 003.
- Stage A remains COMPLETED: Documentation Validation run/job `47700300551 / 146242574406` and Flutter Source Validation `47700300623 / 146242611317` both reached SUCCESS on exact SHA `7e465596a302efa6aec4720732558ed425cbd1b5`. These source validations do not imply a Debug APK build.
- Existing signed Release remains NOT ELIGIBLE. No APK, AAB, artifact, signing, Release, Firmware, BLE/P1, OTA, device, GPIO, flashing or physical operation occurred.
- Routing: Parent Eksekusi is the sole executor for Parent package `BRAIN-JE-LOGOS-CLEAR-001` Amendment 1 / Phase 2. This Diskusi record does not authorize a Child implementation task or a new Build App trigger. Any later Debug attempt requires a separate owner-approved package and fresh task.
- Current disposition: BLOCKED — task 003 is terminal under its zero-repair/no-retry contract. Preserve all earlier occurrences as historical evidence.


## Update — owner-authorized Child Code Full successor — 2026-12-07

- Owner decision: The owner explicitly affirmed that the prior Parent Eksekusi-only routing is superseded for the remaining JE Debug parser remediation and transferred this bounded successor to the dedicated Child `Eksekusi Code Full!` lane.
- Current successor package: `JE-DEBUG-STATUS-ROW-CONTRACT-TEST-001`, READY_FOR_EXECUTION_COMMAND; exact implementation scope is limited to `.github/workflows/jexfyz-app-debug-build.yml` and `tests/repository/test_je_app_workflow_contract.py`. The active package and acceptance criteria are in `brain/operations/CHAT_TRANSFER.md`.
- Root-cause scope: the Debug workflow parser requires Markdown backticks around the task ID, while the task-003 canonical status row did not contain them. The successor package adds a test-only guard that runs the live status file through the existing strict Bash parser and verifies that its task ID/state match the active checkpoint packet; the production workflow/parser remains unchanged. The workflow parser itself remains unchanged.
- Task 003 remains BLOCKED / WRITE_SCOPE=NONE / MAX_REPAIR_CYCLES=0 / retry NO. Issue #54 is still consumed by run 47701429020 / job 146246137307. No retry, metadata repair within task 003, duplicate issue, APK build, artifact, Release or physical operation is authorized.
- Follow-on: after the Code Full package passes exact-SHA Documentation and Flutter Source Validation, Diskusi will prepare a separate fresh Build App successor task. It will require its own trigger. The previous conditional Release authorization does not carry over.
- Current disposition: SUPERSEDED by owner decision DEC-BRAIN-024. The Debug-specific failure and all task/issue/run evidence are retained; do not reopen task 003, create a replacement Debug task, or reuse issues #52/#53/#54 unless the owner separately requests a new Debug-only workstream.
