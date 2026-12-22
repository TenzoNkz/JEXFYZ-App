# JE X FYZ / JE Cooler — Current App Build Procedure

Last reconciled: 2026-12-09 (Asia/Jakarta). Authority: JE Master Policy and owner decision DEC-JE-026; preserve existing DEC-BRAIN-024 signed-release authority.

## Current operating path — one owner conversation

The owner makes one request in the current JE conversation. The assistant handles implementation, regression tests, validation, build, repair and reporting; no separate Code Full or Build App conversation is required.

- Unified gate: .github/workflows/jexfyz-app-validation.yml runs Flutter dependency resolution, read-only formatter, analyzer, all Flutter tests, repository Python tests, task-slot checks and Markdown link validation in one job.
- documentation-validation.yml remains an optional manual-only rerun. It is not a second normal gate and does not require another SHA/run/job match.
- Automatic delivery: after the internal BUILD_APP_TASK and status record are updated together, a successful Validation Only workflow_run on main automatically starts .github/workflows/jexfyz-app-build-trigger.yml. Preflight reads task/source data from GitHub and verifies the event, main head, successful job, active task, ancestry and V2 controls.
- No manual issue: the owner never creates a release trigger issue or pastes EXPECTED_SOURCE_SHA. A validation event without an active task handoff is a no-op.
- Unified evidence: active continuous signed-release tasks store the same Validation Only run/job and source SHA in source/documentation evidence fields. The assistant fills these internal values automatically.
- Build App pipeline: Java 17, Flutter 3.47.2, Gradle 9.3.1, architecture/security checks, dependencies, analyzer/tests, signed Android APK, official certificate checks, matching source archive, existing jexfyz-latest GitHub Release, and downloaded-asset identity/integrity verification.
- Publication remains limited to the owner-authorized existing jexfyz-latest Release/tag. No AAB, Play Store, Firebase App Distribution or other channel.
- V2 repair: evidence-led fixes remain inside the frozen APP_REPAIR_DOMAIN_V2 classifier. A fixable build, App, test or workflow failure is repaired in the same conversation; a corrected push and successful unified validation automatically continue the task. Never weaken tests, signing, permissions or release gates.
- SHA/run/job identifiers stay in system and CI provenance only. The assistant resolves and compares them; the owner is not asked to find or reconcile them.

## Security and acceptance boundaries

Preserve the existing signer/certificate, App ID/version, BLE/P1 security, protected OTA, permissions, persisted data, localization, Firmware safe-output/thermal/timing behavior and pinned workflow actions. Do not access private signing secrets or rotate the signer.

No device/serial/GPIO, flashing, OTA execution, actuator, energized load or physical operation is implied. CI success does not prove ArduinoDroid compilation, Firmware BIN identity, installed Android/OEM visual behavior, BLE, OTA or physical safety. Record these separately as NOT VERIFIED until their actual evidence exists.

Only a genuine missing owner decision/authorization, protected security/safety dependency, unavailable owner-controlled secret/certificate/permission, or actual runner/network/service outage is a blocker. Ordinary fixable failures are not blockers.

## Historical three-lane delivery mechanics (superseded by DEC-JE-026)

The following records are retained as historical audit context only. They describe the former Diskusi → Code Full → Build App routing, separate owner counters, separate Documentation/Source Validation workflows and owner-authored issue trigger. Do not use those owner-facing mechanics for future work.

### Historical DEC-BRAIN-024 lane notes — archived for traceability (do not follow as current routing)

JE's normal App delivery path is now Diskusi → Code Full → Build App → existing signed GitHub Release:

- Diskusi! discusses requirements, acceptance and protected boundaries, then saves the complete CODE_WORK_PACKAGE and status/checkpoint in the repository. It does not implement App code or trigger external builds.
- Eksekusi Code Full! owns approved App source/tests/workflow implementation. It runs read-only Flutter Source Validation and repository Documentation Validation on the exact final SHA, fixes in-scope source/test failures and repeats until terminal SUCCESS. It never builds/releases the App.
- Eksekusi Build App! consumes the linked BUILD_APP_TASK and triggers the existing owner-guarded `.github/workflows/jexfyz-app-build-trigger.yml`. That workflow already provides the signed Release pipeline: Java 17, Flutter 3.47.2, Gradle 9.3.1, architecture/security checks, dependencies, analyzer/tests, Android release APK, official certificate gates, corresponding source archive, GitHub Release publication and downloaded asset verification.
- The normal release path does not require a separate Debug APK workflow. The Debug workflow remains available only for a separately requested Debug test.
- The owner authorizes the existing `jexfyz-latest` GitHub Release to follow automatically after all required gates pass. Do not upload an AAB, Play Store or Firebase App Distribution.

### DEC-JE-025 — one-prompt completion

One initial Build App command is the entrypoint for the complete linked signed-release task. Continue through failure diagnosis, minimum in-domain repair, regression coverage, exact-SHA Source Validation, fresh owner issue attempts and release-asset verification without requiring another owner prompt for ordinary failures. A fixable `APP_REPAIR_DOMAIN_V2` failure is not handed back to Code Full or Diskusi.

### Build App self-repair loop

- When the signed Build App workflow fails, Build App must diagnose the actual failed job/step and may repair any evidence-backed App-delivery defect included in the active task's repair domain.
- Every repair must preserve all existing tests and release/security gates, add regression coverage when appropriate, and pass Source Validation on its exact newly committed SHA before a fresh build trigger.
- Update the active Build App task's exact SHA/tree and successful Source Validation run/job, then create one fresh owner-authored issue containing the exact task ID and expected source SHA. Never reuse an issue event already consumed.
- Continue until the existing GitHub Release and both downloaded assets are verified, or a genuine external/owner/dependency/credential/permission/security/safety blocker remains. No arbitrary three-cycle cap applies; blind or unchanged retries are prohibited.
- Under activated DEC-BRAIN-024 APP_REPAIR_DOMAIN_V2, Build App may self-repair the signed Build App and read-only Source Validation workflow definitions, repository build tooling and contract tests within the fixed classifier, task marker and cycle checks. Preserve all immutable authority, least-privilege permission, production signer, identity, BLE/P1/OTA/Firmware and Release-integrity contracts. If a workflow step is frozen byte-for-byte against the task baseline, a correction to that step must be validated and included in the newly activated baseline before another initial trigger; subsequent repair attempts must preserve that frozen step. Physical/device work and protected product/security surfaces remain excluded.

### Current signed-release guard contract — APP_REPAIR_DOMAIN_V2 — Code Full implementation

- The normal signed DEC-BRAIN-024 repair contract migrates from an exact App-only path list to the single fixed token `APP_REPAIR_DOMAIN_V2`. The token is not a wildcard supplied by the task owner and cannot be expanded by a Build App repair.
- The fixed implementation domain permits App-owned Dart/native source and tests; Android/Gradle build and wrapper configuration; an evidenced App dependency/toolchain cause; the guarded signed Build App and read-only Source Validation workflows; repository build scripts and Python contract tests; the Build App task template and validation notes; and MODIFY-only task/status/handover metadata for the same active task.
- The domain protects Firmware/hardware, BLE/P1 protocol/security and the central `main.dart` command/session authority, protected OTA/password flows, App identity/security verification, Android manifest/permission/exported-component changes, production Firebase config/credentials, approved binary artwork/assets/Android resources, signer identity and signing material, generated APK/AAB/binaries, instrumentation/physical/device/serial/GPIO/flashing paths, unrelated repository files and every DELETE operation. Only the two task/status metadata files are metadata-class operations; they do not consume repair cycles. As a path-level defense against adding a newly named protected module, basenames containing `ota`, `p1`, `firmware`, `firebase`, `security`, `identity`, `signing`, `ble`, `bluetooth`, `gatt`, `radio` or `permission` are rejected in both classifiers.
- `scripts/check_task_slots.py` and the signed workflow hold matching path classifiers. The signed preflight compares both classifier definitions with the versions stored at the original `REPAIR_BASE_SHA` on every V2 dispatch. Build App may repair the workflow around those guards, but cannot weaken or expand the domain classifier itself.
- The V2 task token is accepted only for `SIGNED_GITHUB_RELEASE`, `CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER`, owner authorization `DEC-BRAIN-024`, `MAX_REPAIR_CYCLES=UNBOUNDED`, non-empty objective, fixed `REPAIR_BASE_SHA`, task-specific marker and matching exact-SHA Source Validation/Documentation provenance. Historical finite-cycle exact-path tasks and run-only `WRITE_SCOPE=NONE` keep their prior semantics. The packet carries one activation field: legacy exact scope is allowed only with `PENDING`; `APP_REPAIR_DOMAIN_V2` is allowed only with `ACTIVE`, and signed preflight rejects all other combinations.
- For every repair attempt, the workflow checks the complete `REPAIR_BASE_SHA..HEAD` diff and every commit separately. Only classifier-approved implementation/metadata changes pass. Each implementation-bearing commit must contain the exact task marker and `JE-BUILD-APP-REPAIR: <task ID>` line. `REPAIR_CYCLES_USED` equals the number of implementation-bearing repair commits; metadata-only commits and attempts without a repair commit do not increment it.
- The Source Validation workflow remains main-only and read-only (`permissions: contents: read`). Its path filter includes App Dart/tests, `app/android/**` (including Gradle wrapper/native build files), `app/pubspec.yaml`/`app/pubspec.lock`, `scripts/**`, `tests/repository/**`, and the signed Build App/validation workflows. The documentation workflow validates the Build App template/notes and task/handover Markdown separately.
- The signed workflow remains owner-authored issue-open only. It requires one exact task ID and one current `EXPECTED_SOURCE_SHA`, matches status-row and packet task/state, verifies the full main ancestry/tree, and checks terminal-success Source Validation and Documentation Validation runs/jobs. Its `preflight` job receives `actions: read` plus `contents: read`; build/sign has only `contents: read`; publication alone receives `contents: write`. Preserve the pinned actions, official signing identity, Java 17, Flutter 3.47.2, Gradle 9.3.1, V1/V2/V3 verification, source archive parity, exact Release tag and downloaded asset-integrity gates. In addition, V2 preflight compares the workflow authority/preflight/build/publish headers, critical signing/test/security/source-archive/publisher steps, all action pins, permission capabilities, Gradle application identity/version and Flutter package version with the original `REPAIR_BASE_SHA`; Build App may repair surrounding build/setup steps but not signer, identity, authorization or release-integrity gates.
- The status-row parser now creates the backtick byte with Bash `printf -v markdown_tick '\\x60'` and asserts it is exactly one ASCII byte before building the regex. Regression tests execute the parser extracted from the actual signed workflow and verify valid READY/IN_PROGRESS rows, suffixes, exact task IDs, collisions and malformed rows. V2 regression tests execute the shell classifier and compare its allow/deny result against the Python checker.
- Owner issue #55 was consumed by signed run `47823795149` / preflight job `146644760930`. Step 3 failed because the previous parser expanded `\\\\140` as literal characters instead of a backtick; build and publish were skipped, and no APK/artifact was produced. Issue #55 remains immutable history; do not reuse it.
- **Activation gate:** before V2 activation, keep the existing Build App task paused on its prior exact path scope. V2 becomes effective only after the Python/Bash classifiers and regression tests pass Documentation Validation and Flutter Source Validation on one identical source SHA, and the same `JE-APP-REPAIR-TO-RELEASE-001` packet is migrated with that SHA/tree, matching run/job provenance and `REPAIR_BASE_SHA`. No duplicate task or trigger issue is created by Code Full. The continuous task carries exactly one `Repair domain activation state` field: `PENDING` for its legacy exact path scope during validation, then `ACTIVE` only with `WRITE_SCOPE=APP_REPAIR_DOMAIN_V2` after migration. The task-slot checker accepts the legacy scope only with PENDING; the signed workflow requires both the V2 token and ACTIVE before it will dispatch.
- No Build App trigger, APK, signing, Release, Firmware, BLE/P1 device, OTA, physical or hardware operation has been run by this Code Full package.

### Immutable history

- Debug tasks JE-DEBUG-APK-LATEST-001/002/003 and issues #52/#53/#54 remain consumed history. Do not reopen/reuse them.
- The previous Gradle runtime bootstrap mismatch is RESOLVED_VERIFIED; preserve the pinned runtime Gradle 9.3.1 and temporary launcher convention. Do not commit generated Gradle wrapper binaries.
- Existing Release ID `403010611` / tag `jexfyz-latest` is the only approved target; preserve the current signer and existing gates.

## DEC-BRAIN-023 Amendment 1 — Debug runtime Gradle bootstrap aligned — 2026-12-07

- Stage A implementation COMPLETED at exact source SHA 7e465596a302efa6aec4720732558ed425cbd1b5, recursive tree 3ca00bc4fb382c478dbc3d0faf681ea52a75b391 (348 entries; complete).
- Exact implementation diff from base b6c3452e320ce4b8fb911a8205a162a8d6c9e25e: only MODIFY .github/workflows/jexfyz-app-debug-build.yml and MODIFY tests/repository/test_je_app_workflow_contract.py.
- Debug workflow uses immutable Gradle setup action pin 8da46b539cd8fe6ab27ca75128919a18d757604c for Gradle 9.3.1 and creates a temporary executable gradlew shell shim only when no executable launcher is present. It invokes installed runtime Gradle; no wrapper binary, Windows launcher or wrapper properties are committed or required.
- Java 17, Flutter 3.47.2, exact-source/tree and Source Validation API checks, owner/task/repair/cycle gates, read-only permissions, locked dependencies, formatter/analyzer/tests, APK identity/debug-certificate controls and artifact round-trip integrity remain required. Signed Release workflow was not modified.
- Exact-SHA Documentation Validation: run 47700300551 / job 146242574406 / SUCCESS. Exact-SHA Flutter Source Validation: run 47700300623 / job 146242611317 / SUCCESS. Both validated identical final SHA 7e465596a302efa6aec4720732558ed425cbd1b5.
- Ordinary-push Debug run 47700300741 / job 146242576538 completed SKIPPED with zero artifacts. It did not build an APK.
- JE-DEBUG-APK-LATEST-003 was created run-only after both exact-SHA validations, then its owner issue #54 triggered Debug run 47701429020 / job 146246137307. Preflight step 3 FAILED because the BUILD_APP_TASK status cell lacked Markdown backticks around the task ID. All Java/Flutter/Gradle/build/QC/artifact steps were SKIPPED; zero artifacts. Task is BLOCKED, 0/0 repair cycles, retry NO; no rerun or Release is authorized.


## Parent global reset — source-only validation — 2026-12-04

- JE main source validation: SUCCESS — run `47210696537`, job `144626984790`, exact source SHA `dbc3f47762baf72683b5e5e152921004d8bcb54c`.
- Toolchain: Flutter 3.47.2 / Dart 3.13.2; locked dependency resolution PASS; formatter PASS (63 Dart files, zero changed); analyzer PASS; Flutter tests 366/366 PASS.
- The only source/test correction after the initial Parent reset validation was canonical formatting of `app/test/github_actions_workflow_contract_test.dart`, an exact Parent-authorized MODIFY path.
- Both Child task slots remain `CODE_WORK_PACKAGE = NONE` and `BUILD_APP_TASK = NONE`. This run was Source Validation only: no Android build, APK, Build App workflow, artifact, signing, release or physical operation was performed.


## Current package baseline — Build #174 RELEASED / VERIFIED — 2026-11-28

- Published Build #174: Actions run `46128979174` / job `140929762652`, terminal SUCCESS on immutable source `c1408fff0fae10bf6b98237c4485c2c5fb77c368`.
- Release #403010611 and tag `jexfyz-latest` point to the same source SHA. Fresh APK/source-ZIP download and identity checks passed.
- Validation Only #339 is the latest recorded App source/test validation: run `46127470525` / job `140925152695`, exact SHA `c6206989cb0e30c94578c95b4d9c13bde5d36d71`, 362/362 Flutter tests, analyzer 157 info / zero warnings/errors.
- Flutter 3.47.2 / Dart 3.13.2, Java 17 and Gradle 9.3.1 were used. Android Gradle passed. Native `:app:testDebugUnitTest` was NO-SOURCE.
- Android `versionName` remains exactly `Telegram @horizontalzzz`; Flutter package version is `1.0.0+3`.
- Exact asset checksums, signing identity, complete gate evidence, warnings and every historical attempt are preserved in [APP_BUILD_REPORT.md](../../evidence/app/APP_BUILD_REPORT.md).

## Authorization and trigger — DEC-BRAIN-024

- Only the dedicated JE **Eksekusi Build App!** lane may create the owner-authored issue event for the active `BUILD_APP_TASK`. Code Full completion and ordinary App pushes must never package, sign or publish.
- Required title: `JE X FYZ — EKSEKUSI BUILD APP TRIGGER`. The body must contain exactly one task ID and one expected current source SHA, in the schema required by the active task and guarded workflow.
- The existing signed workflow must verify repository-owner authorship, exact task ID, exact current source SHA and a terminal-success Source Validation run/job on that exact SHA before production signing/build/publication.
- Every new Build App attempt, including repair continuation, uses a fresh issue event bound to the newly validated SHA. Never reopen/reuse a consumed issue, blindly repeat a no-change failure, or use ordinary push/PR events to trigger publication.
- The owner has authorized automatic progression from all successful Build App gates to the existing GitHub Release/tag `jexfyz-latest`; no separate second Release command is required for the DEC-BRAIN-024 workstream.
- Preserve the existing workflow, least-privilege write scope, signing secret/certificate identity and exact Release asset controls. Do not create another release workflow/channel or change signing material.

## Required release gates

1. Verify current `main`, the active Build App task, owner-authored issue title/marker, task ID, expected source SHA and successful exact-SHA Source Validation run/job.
2. Pass the existing architecture/security audit, locked dependency resolution, Dart formatter, Flutter analyzer and full Flutter test suite.
3. Pass Android release packaging and the existing V1/V2/V3 signing checks with the pinned production certificate. Preserve app ID `com.horizontalzzz.jexfyz`, Flutter version `1.0.0+3` and Android version name `Telegram @horizontalzzz`.
4. Verify the corresponding source ZIP contains the exact source SHA and only approved source paths, with required notices and no secrets.
5. Publish only to the existing GitHub Release/tag `jexfyz-latest`; verify that the tag points to the exact build source SHA and that exactly one APK plus one matching source archive are present.
6. Download both assets; verify names, file counts, sizes, SHA-256, byte-for-byte correspondence, APK signature schemes and certificate identity.
7. Record exact issue/task/source SHA/tree, run/job/step results, repair attempts, tag target, asset IDs/sizes/digests, warnings/skips and residual visual/device limitations in `APP_BUILD_REPORT.md`.

## Evidence-based repair and retry — continuous JE repair-to-release

- Diagnose every failed job/step from its actual workflow log. Classify it as an App source/test/native-build defect, an in-scope workflow-runtime issue, or a genuine external/owner/dependency/credential/permission/security/safety blocker.
- Build App may repair observed App source/test/native-build failures only within the exact active task repair envelope. Make the smallest root-cause correction, add or update regression coverage, inspect the complete diff, and preserve every existing test and security/release gate.
- After every repair commit, wait for terminal Flutter Source Validation SUCCESS on the exact new SHA. Update the active task's exact SHA/tree and successful run/job provenance, then create one fresh owner-authored issue event for that same task and new SHA.
- Continue evidence-led repair, validation and Build App attempts until the existing `jexfyz-latest` Release and both downloaded assets verify, or a genuine blocker remains. DEC-BRAIN-024 does not use an arbitrary fixed three-cycle cap for this JE task, but it prohibits blind, duplicate, unchanged-source or no-corrective-action retries.
- Stop only when a required owner-controlled secret/certificate/permission or external service/runner/network is unavailable; a protected BLE/P1/OTA/Firmware/hardware/security change is required; the proposed correction would alter the frozen V2 classifier, task authority, signer identity, protected Release-integrity gates or exceed the active task's domain; an unresolved owner decision is essential; or no evidence-backed safe correction remains. Record exact failing run/job/step, the protected or unavailable dependency, and its resolver. A workflow defect by itself is not a blocker when the minimum correction is inside the active V2 domain; Build App owns that repair and must not send it back to Code Full or Diskusi.
- Do not lower test expectations, hide warnings/errors, weaken signatures/certificates, bypass source validation, alter app identity, publish an AAB/store artifact, or change Firebase/backend/physical operation as a workaround.
## History ownership

[APP_BUILD_REPORT.md](../../evidence/app/APP_BUILD_REPORT.md) is the append-only source of truth for attempt-by-attempt Build and Validation evidence. [CHANGELOG.md](../../brain/memory/CHANGELOG.md) records dated project decisions and changes. This file intentionally contains only the current package pointer and guarded procedure; do not copy historical attempt narratives back here.


## Optional non-publishing Debug APK validation

The standalone `.github/workflows/jexfyz-app-debug-build.yml` remains available only when an owner-approved task explicitly requests a Debug APK for development/testing. It is not a mandatory predecessor to the normal signed Build App / GitHub Release flow under DEC-BRAIN-024.

- Debug remains non-publishing and uses `contents: read`; it must not invoke the signed Release workflow.
- A standalone Debug task must still verify its exact task identity/source SHA/Source Validation provenance and all formatter/analyzer/test, APK identity, debug-certificate and artifact checksum/round-trip gates.
- Historical Debug tasks 001/002/003 and issues #52/#53/#54 are consumed. Never reopen or reuse them. Task 003 remains BLOCKED after its single step-3 preflight failure; zero APK/artifacts were produced.
- A Debug APK success is not a signed Release and does not authorize publication. The normal release path is the signed Build App lane only after exact-SHA source validation.

## Release signing identity rotation — 2026-12-22

The production release identity was rotated under DEC-BRAIN-035 before this rebuild. The previous certificate
`dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0` is retired; the workflow now pins
`574ecb6f464a969219bade1f276a0c18d72ccb1e6abcedc63e38c7d2ef4d352f` with the unchanged subject
`CN=JE X FYZ, OU=JE X FYZ, O=JE X FYZ, L=Indonesia, ST=Central Java, C=ID` and a 4096-bit RSA key.

- The new PKCS12 exists only in the repository secrets `ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASSWORD`,
  `ANDROID_KEY_ALIAS` and `ANDROID_KEY_PASSWORD`. No keystore, password or key material is committed, and none is copied
  between repositories.
- A device that holds a build signed by the previous identity must uninstall it once before installing this build.
  Every subsequent build of this app shares the new identity and updates in place.
- The owner never creates a release trigger issue and no manual issue is required; the guarded `workflow_run` delivery is
  unchanged, and `APP_REPAIR_DOMAIN_V2` still governs any in-domain repair.
