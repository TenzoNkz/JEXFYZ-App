# JE-PROBLEM-APP-SIGNED-RELEASE-BACKTICK-ESCAPE-001 — Signed Build App preflight rejects valid backticked task row

- Status: READY_FOR_REPAIR.
- Category: CI-WORKFLOW / BUILD / RELEASE-INTEGRITY.
- First reported: 2026-12-07 (Asia/Jakarta).
- Last updated: 2026-12-07 (Asia/Jakarta).
- Reporter / source: USER-REQUESTED RECOVERY / VERIFIED CI / SOURCE-INSPECTED.
- Severity / priority: HIGH.
- Confidence: HIGH.

## Owner-reported problem

The owner asked Diskusi to repair the failed Build App. Live evidence identifies a failure in the existing signed GitHub Release workflow, before any App build or signing step.

## Expected versus observed behavior

- Expected: the signed Build App preflight accepts the unique canonical `BUILD_APP_TASK` row containing a Markdown-backticked task ID and the permitted optional semicolon suffix, after validating owner issue, task state, source SHA and Source Validation provenance.
- Observed: the valid `JE-APP-REPAIR-TO-RELEASE-001` row is rejected with `BUILD_APP_TASK status row must contain READY_FOR_BUILD_COMMAND or IN_PROGRESS, one backticked task ID and an optional semicolon suffix.`
- User impact: the signed Release lane cannot reach build, signer verification, source archive, or publication; the existing Release/tag remains unchanged.
- Frequency / recurrence: one verified attempt so far, issue #55 / run 47823795149.

## Affected system and environment

- Component / feature: owner-issue preflight in the JE signed Build App / Release workflow.
- Repository / branch: TenzoNkz/JEXFYZ-App, main.
- Current observed main at Diskusi intake: `062591b92edcc2f72d9c1ebcffda1d4bc037392f`; recursive tree: 350 entries, `truncated=false`.
- Failed run source SHA: `549ba8a1182afd8183fcf6e31e06ef654f2427bd`; run tree: `e0a92b043d727da73e1b71aa7209faf90a53bd70`.
- Exact affected paths:
  - `.github/workflows/jexfyz-app-build-trigger.yml`
  - `tests/repository/test_je_app_workflow_contract.py`
- Related issue / task / decision IDs: issue #55; Build App task `JE-APP-REPAIR-TO-RELEASE-001`; owner decision DEC-BRAIN-024; failed run 47823795149.

## Reproduction and evidence

1. Owner-authored issue [#55](https://github.com/TenzoNkz/JEXFYZ-App/issues/55) opened with the correct title, trigger marker, `TASK_ID=JE-APP-REPAIR-TO-RELEASE-001` and `EXPECTED_SOURCE_SHA=549ba8a1182afd8183fcf6e31e06ef654f2427bd`.
2. Signed Build App workflow run [47823795149](https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/47823795149), attempt 1, checked out main at the expected SHA and passed the issue/task-slot checker before failing preflight job `146644760930`, step 3, “Verify owner trigger, task state and exact-SHA Source Validation”.
3. Exact failing log: job 146644760930 prints the row-parser rejection above, then exits code 1. Build job `146644875627` and publish job `146644876639` are SKIPPED.
4. The workflow source at `.github/workflows/jexfyz-app-build-trigger.yml` line 124 currently uses `printf -v markdown_tick '\\\\140'`. The resulting Bash variable is four printable characters `\\140` (bytes `5c 31 34 30`), not ASCII backtick `0x60`. The Bash printf form with the single octal escape produces `0x60`; the current over-escaped form cannot match the valid row.
5. The existing task-slot checker passed and the preflight reached the row parser, so this is not evidence of a malformed status row or an App implementation/build failure.
6. Evidence classification: VERIFIED CI / LOG-VERIFIED / SOURCE-INSPECTED; shell byte check reproduced the escape behavior.

Evidence links:
- Issue #55 (consumed): https://github.com/TenzoNkz/JEXFYZ-App/issues/55
- Signed Build App run #47823795149: https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/47823795149
- Preflight job: 146644760930; failing step: 3.

## Diagnosis

- Root cause: CONFIRMED.
- Explanation: the shell format string passed to `printf -v` has one extra escaping level. It materializes the literal sequence `\\140` instead of a single backtick byte. Consequently the dynamically composed regular expression requires backslash/digits around the task ID rather than Markdown backticks.
- Supporting evidence: exact runner log, current workflow line, and independent Bash byte check.
- Alternative causes ruled out: issue title/author/token/task ID/expected SHA were accepted; branch/main checkout succeeded; `scripts/check_task_slots.py` passed; the parser emitted the exact row-pattern failure. Build and publish jobs did not run.
- Unknowns / limitations: this run does not establish any Flutter/Android, signing, artifact, Release or download verification outcome because those jobs were skipped.

## Resolution plan and authorization

- Matching CODE_WORK_PACKAGE: `JE-APP-BUILD-PREFLIGHT-BACKTICK-ESCAPE-001` — Diskusi prepares a separate READY task for Child Eksekusi Code Full!.
- Authorized implementation paths and operations:
  - MODIFY `.github/workflows/jexfyz-app-build-trigger.yml`
  - MODIFY `tests/repository/test_je_app_workflow_contract.py`
- Required minimum repair: make the parser's `markdown_tick` equal exactly one byte `0x60`, retain the existing state/task/suffix regex and fail-closed behavior, and add behavioral regression tests that execute the actual `parse_build_app_task_row()` Bash function extracted from this workflow.
- Acceptance criteria:
  1. Tests execute the workflow's real row parser against valid READY and IN_PROGRESS rows with Markdown-backticked task IDs; exercise the optional semicolon suffix and verify the parsed state/task outputs.
  2. Tests reject malformed, missing-backtick, wrong-task, duplicate-row and otherwise invalid inputs without accepting a prefix collision.
  3. Focused repository tests pass; Documentation Validation reaches terminal SUCCESS; Flutter Source Validation reaches terminal SUCCESS on the identical exact SHA.
  4. The exact diff contains only the two MODIFY paths above; owner/issue/task/source-SHA/Source-Validation API gates, permissions, pinned actions, signing/certificate gates, source-archive checks and Release asset verification remain unchanged.
  5. Read back the exact final blobs and complete recursive tree (`truncated=false`). No Build App issue or workflow is triggered from Diskusi or Code Full.
- Exclusions / protected invariants: no App/Firmware implementation source or App-owned tests; no dependency/lockfile, toolchain, secrets, signing/certificate, app identity, permission, BLE/P1, OTA, Firebase/backend, Release publication logic, hardware or physical changes.
- Retry / rollback / stop conditions: do not reuse issue #55 or issues #52/#53/#54. Stop if correcting the regex would require changing task schema, privilege, signing or publication gates; record a separate problem/package for any distinct failure.

## Resolution evidence

- Fix commit / exact SHA: NOT APPLIED.
- Changed paths: NONE.
- Tests and CI: pending Code Full execution.
- Build / artifact / Release: no new APK, signing action, artifact, tag or Release was produced by run 47823795149; previous Release remains untouched.
- Final disposition: READY_FOR_REPAIR.
- Verified by evidence: live GitHub Actions run/job/step, exact workflow source, and Bash byte reproduction.
- Date verified: 2026-12-07.

## Occurrence and handoff history

- 2026-12-07 — First verified signed Release preflight failure. Issue #55 was consumed. The failure was routed to Diskusi because the Build App task excludes its own workflow-definition changes. No retry or duplicate trigger was created.

## Resume without the original chat

- Search terms / recognizable symptom: signed Build App step 3; backticked BUILD_APP_TASK row; `markdown_tick`; issue #55; run 47823795149.
- Current exact problem status: READY_FOR_REPAIR.
- Files and evidence to re-fetch: active checkpoint/status, `.github/workflows/jexfyz-app-build-trigger.yml`, `tests/repository/test_je_app_workflow_contract.py`, issue #55, run 47823795149 and job 146644760930 logs.
- Task packet to consume: `JE-APP-BUILD-PREFLIGHT-BACKTICK-ESCAPE-001`.
- One precise next action: start the dedicated Child Eksekusi Code Full! conversation and consume only this new READY package; then update the linked existing Build App task after exact-SHA validations succeed.
- Owner input required: NONE.
