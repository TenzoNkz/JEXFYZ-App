---
name: patrol-native-e2e
description: Plan and run scoped Flutter Android end-to-end tests that must interact with native Android surfaces such as runtime permission dialogs and notifications, using Patrol when the project has explicitly approved the dependency.
---

# Patrol Native E2E — JE X FYZ

## Objective
Use Patrol only when a user journey crosses the Flutter/native Android boundary and ordinary widget tests cannot establish the behavior. Typical candidates include Bluetooth permission dialogs, notification shade/taps, system theme changes and Android lifecycle interactions.

## Admission gate
- Inspect pubspec.yaml, pubspec.lock, Flutter/Dart versions, Android Gradle Plugin, Gradle, Kotlin and min/target SDKs.
- Confirm an actual test requirement and write observable acceptance criteria before proposing Patrol.
- Check the current official Patrol documentation, supported Flutter/Android versions, license, CLI requirements, transitive dependencies and maintenance status.
- Do not add Patrol or change dependency locks automatically. Dependency introduction requires its own bounded Code WP and compatibility evidence.
- If Patrol is not installed, keep this skill at planning/research level and report the exact setup requirement.

## Test design
1. Separate UI behavior from OS permission behavior; use widget tests for pure Flutter logic where possible.
2. Define deterministic preconditions for permission state, notification state, app installation and Android settings.
3. Use stable semantics or keys. Avoid coordinate-only assertions unless the native dialog exposes no stable identifier.
4. Cover allowed and denied permission paths, permanent denial/recovery where supported, cancellation, app resume and retry.
5. Assert the resulting App state, not only that a native button was tapped.
6. Capture logs and screenshots on failure; ensure test data and permission state are reset between cases.
7. Keep each E2E flow short and independent; avoid coupling unrelated features into one long scenario.

## JE Cooler boundaries
- Do not use Patrol tests as proof of physical cooler BLE, P1 protocol, telemetry, Firmware, Peltier or OTA acceptance.
- Do not connect to, command or provision physical hardware under this skill while the hardware workstream is on hold.
- Never replace existing Flutter widget/source-contract coverage merely to adopt Patrol.
- Never weaken existing tests to make a native test pass.
- App Build, signing, Release and Firebase production remain separately guarded.

## Acceptance
Report exact Patrol/package/CLI versions, Android target, source SHA, test command, cases executed, pass/fail totals, screenshots/log paths and environment limitations. If Patrol was not installed or executed, label the result PROPOSED / NOT RUN.
