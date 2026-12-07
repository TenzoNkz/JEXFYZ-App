# JE-PROBLEM-BUILD-APP-REPAIR-DOMAIN-TOO-NARROW-001 — Build App cannot self-repair its own delivery pipeline

- Status: READY_FOR_REPAIR.
- Category: PROCESS / CI-WORKFLOW / BUILD-RELEASE.
- First reported: 2026-12-07 (Asia/Jakarta).
- Last updated: 2026-12-07 (Asia/Jakarta).
- Reporter / source: OWNER REQUEST / POLICY AND WORKFLOW INSPECTED.
- Severity / priority: HIGH.
- Confidence: HIGH.

## Owner-reported problem

The owner requests that Eksekusi Build App! receive repair capability comparable to Eksekusi Code Full! so that App build/release errors, failures, broken tooling and pipeline defects can be diagnosed and repaired without prematurely stopping or handing a fixable issue back to Code Full.

## Expected versus current behavior

- Expected: after consuming the linked DEC-BRAIN-024 signed-release BUILD_APP_TASK, Build App owns the evidence-led App-delivery recovery loop, including App code/tests, Android/native build configuration, justified dependency/toolchain causes, Source Validation and signed Build App workflow definitions, repository build scripts/contract tests, and the limited operational metadata required to continue the same task.
- Current: the Build App task and its enforcement only authorize an exact App Dart/test/Kotlin/Android-build-file allowlist. The signed workflow explicitly prohibits self-modification. Repository policy routes a release-workflow defect back to Diskusi and Code Full.
- Verified example: issue #55 / run 47823795149 failed before Android build or signing, because the signed workflow's backtick parser was over-escaped. The active Build App task could not repair this workflow defect under its previous App-only WRITE_SCOPE.
- User impact: a fixable App delivery pipeline defect requires an extra handoff and stops Build App from self-recovering end-to-end.

## Evidence and current boundaries

- Repository: TenzoNkz/JEXFYZ-App, branch main.
- Existing linked Build App task: JE-APP-REPAIR-TO-RELEASE-001; issue #55 is consumed and must never be reused.
- Failure: run 47823795149, preflight job 146644760930, step 3; build job 146644875627 and publish job 146644876639 were skipped. No new APK, signing operation, artifact or Release mutation occurred.
- Confirmed parser root cause remains separately tracked in JE-PROBLEM-APP-SIGNED-RELEASE-BACKTICK-ESCAPE-001.
- This request is a distinct process/authorization defect: the task authorization and enforcement domain are narrower than the owner's intended repair-to-release lane.

## Resolution design and authorization

Introduce the versioned task token `WRITE_SCOPE=APP_REPAIR_DOMAIN_V2` for the DEC-BRAIN-024 signed-release task only. This is a finite, fixed repair domain implemented identically in `scripts/check_task_slots.py` and the guarded signed workflow; it is not an unrestricted wildcard.

The domain is intended to include:
- App Dart source and App-owned tests.
- Android/native source and build configuration, excluding protected manifests/permissions, secrets and signing material.
- Dependency manifests/lockfiles and toolchain configuration only where concrete failing evidence proves they are necessary and the minimum correction preserves reproducible locked resolution.
- The guarded signed Build App and read-only Source Validation workflow definitions.
- Repository build scripts and repository contract tests.
- The canonical Build App task template and build notes.
- Only the existing task/status/handover/problem records explicitly required to update and continue the same Build App task.

Protected exclusions remain:
- Secret values, private keys, keystores, signing credentials and signer/certificate rotation.
- App ID/version, production Firebase credentials/config, privileged permission or exported-component escalation, approved binary assets/artwork.
- BLE/P1 protocol/security, protected OTA, Firmware source, hardware/device/serial/GPIO, flashing, energized loads and physical work.
- Any path outside the fixed V2 domain, unrelated feature expansion or unrelated project governance.

The executor must preserve and continuously validate owner-only issue-open trigger, exact current-main/task/source SHA, exact-SHA Source Validation and Documentation Validation provenance, read-only validation, least-privilege job permissions, immutable action pins, architecture/security checks, official signer/certificate identity, APK signatures, source archive parity, existing Release/tag identity, asset count, hashes and downloaded-byte verification. No test or security gate may be weakened to force completion.

## Acceptance criteria

1. The task-slot checker accepts `APP_REPAIR_DOMAIN_V2` only for the DEC-BRAIN-024 signed GitHub Release mode and rejects the token for Debug, run-only, other authorization modes or malformed tasks.
2. The checker defines and tests the fixed allow/deny rules, including workflow self-repair and evidence-backed dependency/toolchain changes; protected paths and unrelated repository paths remain rejected.
3. The signed workflow independently enforces the same V2 domain over the complete original `REPAIR_BASE_SHA..HEAD` diff, including every repair commit and task marker; no path can bypass the domain by status, rename or metadata exception.
4. The signed workflow retains owner/task/current-main/exact-SHA Source Validation/Documentation Validation, least-privilege, pinned actions, signing/certificate, APK/source archive, Release/tag and downloaded-asset integrity guards.
5. The real Build App task-row Bash parser regression is fixed and tested against the actual extracted workflow function; the runtime Markdown tick is exactly byte `0x60`.
6. Repository checker/workflow contract tests pass; Documentation Validation and Flutter Source Validation both reach terminal SUCCESS on one identical final SHA; formatter has zero changed files, analyzer has zero warnings/errors and all Flutter tests pass.
7. After same-SHA validation closeout, update the existing JE-APP-REPAIR-TO-RELEASE-001 task (do not create a duplicate): migrate its WRITE_SCOPE to APP_REPAIR_DOMAIN_V2, refresh source/tree and run/job provenance plus REPAIR_BASE_SHA, preserve repair count 0, retry NO, failure NONE and the existing task marker.
8. Only after the implementation and tests above pass may Build App create a fresh owner-authored trigger issue. Never reopen or reuse #55 or issues #52/#53/#54.

## Status and next action

- Policy intent has been updated in the current Diskusi lane; this is not yet effective workflow authorization.
- The actual checker and signed workflow still need Code Full implementation and exact-SHA CI proof.
- No workflow was triggered, no App build/signing/release was run, and no trigger issue was created by this Diskusi task.
- Next action: execute the expanded CODE_WORK_PACKAGE `JE-APP-BUILD-PREFLIGHT-BACKTICK-ESCAPE-001` in the existing Eksekusi Code Full! conversation.

## Resume without the original chat

- Search terms: Build App scope, `APP_REPAIR_DOMAIN_V2`, continuous repair, workflow self-repair, issue #55, run 47823795149.
- Current problem status: READY_FOR_REPAIR.
- Task owner: Eksekusi Code Full! for checker/workflow enforcement and tests; Build App receives the active domain only after successful exact-SHA validation and existing-task migration.
- Owner input required: NONE.
