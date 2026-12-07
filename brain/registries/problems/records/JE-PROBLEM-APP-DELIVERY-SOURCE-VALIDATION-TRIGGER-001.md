# JE-PROBLEM-APP-DELIVERY-SOURCE-VALIDATION-TRIGGER-001 — Source Validation coverage and signed Build App provenance gaps

- Status: RESOLVED_VERIFIED.
- Category: CI-WORKFLOW / RELEASE-INTEGRITY.
- First reported/verified: 2026-12-07 (Asia/Jakarta).
- Reporter/source: OWNER-DIRECTED WORKFLOW REVIEW / SOURCE-INSPECTED.
- Severity/priority: HIGH.
- Confidence: HIGH.

## Problem statement

The intended simple JE delivery sequence requires Code Full to validate every approved App change on its exact SHA, then Build App to trigger the signed pipeline only for that validated source. The live workflow contracts do not currently enforce that complete handoff.

## Expected versus observed

- Expected: repository workflow-test changes, task-slot checker scripts and approved Android native/config changes can trigger read-only Source Validation. The signed Build App workflow accepts a unique task ID and expected source SHA and independently verifies terminal Source Validation SUCCESS plus its successful job on that exact SHA before signing/building/releasing.
- Observed: `.github/workflows/jexfyz-app-validation.yml` excludes `tests/repository/**`, `scripts/**` and `app/android/**` from `push.paths`. The owner-issue guard in `.github/workflows/jexfyz-app-build-trigger.yml` checks the title and marker token but does not require one task ID, one expected source SHA or an exact-SHA Source Validation run/job API proof.
- Impact: a Code Full repository-only regression can pass Documentation Validation but fail to trigger Flutter Source Validation. The release workflow cannot independently prove from its trigger that it is building the exact source SHA whose Source Validation passed.

## Reproduction/evidence

- Current JE main at this finding's intake: `5d8ac798a0c72905a3abd662dec470394583e1bb`; recursive tree `a97d702ec4bdb695ded38a828b6063e080199a82`; 349 entries / 238 blobs; `truncated=false`.
- Source Validation run `47700300623` / job `146242611317` passed on exact source SHA `7e465596a302efa6aec4720732558ed425cbd1b5`. Repository-test-only commit `6be9fe91740f928c31bcfbe2e5fbe38e990222f2` passed Documentation Validation `47776747807` / job `146485721618` (75/75 repository tests) but did not trigger Source Validation because of the path filter.
- Latest main Documentation Validation run `47777161397` / job `146487074748` succeeded; ordinary Debug push run `47777161442` / job `146487077707` was skipped by design.
- The current signed Release workflow has the owner issue/title/token guard and preserves signing/source archive/release integrity checks, but source inspection found no parsing of `TASK_ID` / `EXPECTED_SOURCE_SHA` and no query for exact-SHA Source Validation run/job evidence.

## Root cause

- Confirmed: Source Validation `push.paths` is narrower than the project validation scope and omits repository workflow tests, task-slot checker scripts and native Android source/configuration.
- Confirmed: the signed release workflow trigger contract is event-gated, but it is not yet task/SHA-bound and does not verify the exact Source Validation run/job before production packaging.
- Not a demonstrated App source failure: current App Dart source/tests and Android code are identical to the last fully validated App baseline. This record is about delivery-integrity coverage, not evidence that all App source is broken.

## Approved repair route

- Active CODE_WORK_PACKAGE: `JE-APP-FULL-REBUILD-001` under owner decision DEC-BRAIN-024.
- Exact implementation paths: `.github/workflows/jexfyz-app-validation.yml`; `.github/workflows/jexfyz-app-build-trigger.yml`; `tests/repository/test_je_app_workflow_contract.py`; `scripts/check_task_slots.py`; `tests/repository/test_check_task_slots.py`; `docs/templates/BUILD_APP_TASK_TEMPLATE.md`; related scoped App source/test/Android audit paths.
- Required correction: add the missing Source Validation path coverage for repository tests, task-slot scripts and approved Android paths; extend the task-slot checker/template to support the DEC-BRAIN-024 signed-release continuous repair mode while preserving legacy finite-cycle and run-only contracts; add task ID and expected SHA to the owner-authored Build App issue schema; verify the expected current main SHA and exact-SHA terminal-success Source Validation run/job via GitHub API before signing/build/release; test that normal push/PR cannot release and all original signer/artifact gates remain.
- Acceptance: Documentation Validation and Flutter Source Validation terminal SUCCESS on the same final Code Full SHA; focused workflow contract tests; exact diff/path/readback; release workflow source/SHA preflight test. No Release trigger from Code Full.
- Follow-on: after Code Full exact-SHA closeout, create linked Build App task `JE-APP-REPAIR-TO-RELEASE-001`; Build App repairs evidence-backed App source/build failures, revalidates each new SHA, and uses a fresh owner issue for each attempt until the existing GitHub Release is fully verified or a concrete blocker remains.

## Exclusions and stop conditions

- No App dependency/lockfile, new package, toolchain, secret/certificate/signing, App identity, permissions escalation, Firebase/backend production, Release permission/publication logic, Firmware, BLE/P1 security/protocol, protected OTA, device, serial/GPIO, flashing or physical work.
- Preserve existing issue/task/run/artifact history. Never reuse consumed issues #52/#53/#54 or tasks 001/002/003.
- Stop if required workflow permissions or exact-SHA evidence cannot be verified; do not weaken owner/branch/action-pin/signing/artifact gates.

## Current disposition

- READY_FOR_REPAIR via `JE-APP-FULL-REBUILD-001`.
- No workflow code, issue trigger, Build App run, signing, publication or physical operation has yet been performed for this finding.

## Resume without the original chat

- Read this record, `brain/operations/CHAT_TRANSFER.md`, `brain/operations/00_WORK_STATUS.md`, the two named workflows and the repository workflow contract tests.
- Start the dedicated Child Eksekusi Code Full! conversation and consume only `JE-APP-FULL-REBUILD-001`.
- Required resolver: Child Eksekusi Code Full!, within the recorded task scope.

## Resolution update — DEC-BRAIN-024 Code Full closeout — 2026-12-07

- The original problem scope (Source Validation path coverage and signed trigger task/SHA/Source Validation API provenance) is now `RESOLVED_VERIFIED` by the active full-App Code Full package.
- Exact source SHA: `e5bc41f4bef0d1522a5fb08eb2db3685f17fb6eb`.
- Documentation Validation: SUCCESS — run `47817135968`, job `146622057196`, exact SHA above.
- Flutter Source Validation: SUCCESS — run `47817136014`, job `146622060767`, exact SHA above; locked dependencies PASS, formatter 63 files / 0 changed, analyzer 158 info / 0 warnings / 0 errors, Flutter tests 368/368 PASS.
- The completed workflow contract tests cover Source Validation path filters and the signed issue/task/source-SHA/Actions API preflight. This verifies the original recorded omissions, not end-to-end signed Build App execution.
- Subsequent run `47823795149` exposed a distinct Bash backtick-escape defect in the signed Release task-row parser. Track it separately under `JE-PROBLEM-APP-SIGNED-RELEASE-BACKTICK-ESCAPE-001`; do not reopen this resolved record or reuse consumed issue #55.
- The original evidence and history above are retained. No APK, signing, source archive, Release publication or artifact round-trip is claimed by this resolution update.
