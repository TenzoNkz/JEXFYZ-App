# JE X FYZ / JE Cooler — Current App Build Procedure

Last reconciled: 2026-12-04 (Asia/Jakarta). Authority: [MASTER_POLICY.md](../../brain/policy/MASTER_POLICY.md).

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

## Authorization and trigger

- Only an explicit owner command in the dedicated **Eksekusi Build App!** workspace authorizes the guarded App Build/QC/release workflow.
- Read the full live `.github/workflows/jexfyz-app-build-trigger.yml` before any trigger. It is issue-triggered only; required title: `JE X FYZ — EKSEKUSI BUILD APP TRIGGER`; required body token: `JEXFYZ_EKSEKUSI_BUILD_TRIGGER_V1`.
- Do not add push/PR release triggers, duplicate a trigger or weaken workflow gates.
- Preserve Android Gradle `versionName "Telegram @horizontalzzz"`.
- Produce only the guarded ordinary obfuscated production-signed APK and corresponding source ZIP. Do not produce an App Bundle.

## Required release gates

1. Confirm live `main`, intended source SHA, workflow and exact trigger input.
2. Pass architecture/security/license/dependency checks, Dart analyzer and the full Flutter suite.
3. Pass Android Gradle packaging and enforce V1/V2/V3 signing plus the pinned production certificate.
4. Verify source-ZIP path/license/source-marker checks and exact correspondence to the built source.
5. Confirm Release publication and exact live tag target.
6. Download the published APK and ZIP; verify asset count, names, sizes, digests and identity against build outputs.
7. Record actual results, warnings, skips and physical-evidence limits in APP_BUILD_REPORT.md.

## Evidence-based repair and retry

- Diagnose the failing job/step from its actual logs. Repair the root cause; never lower test expectations or bypass a gate.
- Commit justified repairs to `main`, verify the new source SHA and only then consider a new explicitly authorized trigger.
- Retry only for a concrete fix or documented transient infrastructure cause; never launch duplicate builds blindly.
- Stop as BLOCKED when a required permission, runner, secret, external service or owner/device action is unavailable.
- A successful App package does not authorize Firmware compilation, BIN publication/replacement, Firebase mutation, OTA, flashing or device operations.

## History ownership

[APP_BUILD_REPORT.md](../../evidence/app/APP_BUILD_REPORT.md) is the append-only source of truth for attempt-by-attempt Build and Validation evidence. [CHANGELOG.md](../../brain/memory/CHANGELOG.md) records dated project decisions and changes. This file intentionally contains only the current package pointer and guarded procedure; do not copy historical attempt narratives back here.


## Non-publishing Debug APK validation

Routine Android Debug APK build/QC uses the dedicated `.github/workflows/jexfyz-app-debug-build.yml` workflow. It is separate from the production signed-release workflow above and has only `contents: read` permissions. It requires an owner-authored task trigger (or guarded owner workflow dispatch), exact BUILD_APP_TASK identity and source SHA, locked Pub resolution, formatter/analyzer/tests, Debug APK creation and artifact checksum/round-trip validation.

The active Child-local BUILD_APP_TASK may authorize bounded build-blocking App/build repairs only through its exact `WRITE_OBJECTIVE` and `WRITE_SCOPE`. `WRITE_SCOPE=NONE` is run-only with `MAX_REPAIR_CYCLES=0`; a non-empty scope lists exact path/operation entries and declares a 1–3 retry cap (default 3). Every retry verifies the complete source-base-to-head diff against WRITE_SCOPE, marker and retry state. Dependency/lockfile changes, signing/secrets, permission escalation, production publication, Firmware and physical operations remain excluded. Never use or repurpose `jexfyz-app-build-trigger.yml` for a Debug APK.
