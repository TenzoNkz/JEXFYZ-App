# JE X FYZ Child Operating Model

Last reconciled: 2026-12-07 (Asia/Jakarta). Authority: JE Master Policy and owner decision DEC-BRAIN-024.

JE uses exactly three independent conversations with separate counters and sequential ownership:

| Role | Responsibility | Completion handoff |
|---|---|---|
| Diskusi! | Discusses requirements, investigates failures, decides scope/acceptance, and saves canonical decisions plus a complete CODE_WORK_PACKAGE in the repository. | Hands the approved package to Eksekusi Code Full!. |
| Eksekusi Code Full! | Implements the approved App code and tests, repairs in-scope code failures, and runs read-only GitHub Actions Source Validation / repository checks until the exact final SHA is clean. It never packages or releases the App. | Records exact SHA/tree and successful validation runs/jobs, then creates the linked BUILD_APP_TASK for Eksekusi Build App!. |
| Eksekusi Build App! | Runs the existing guarded signed App Build workflow, diagnoses real failures, repairs App source/tests/native build issues in its task repair envelope, revalidates each repair SHA, and repeats until GitHub Release is published and downloaded assets verify or a genuine blocker remains. | Records final Release/tag/APK/source-archive evidence or a concrete blocker in canonical project records. |

## Normal delivery sequence

1. Diskusi prepares and saves one complete CODE_WORK_PACKAGE. No App/Firmware implementation changes or external triggers occur in Diskusi.
2. Code Full consumes that package, implements the full approved scope and its regressions, then runs the read-only Source Validation workflow. It fixes in-scope failures and repeats until Documentation Validation and Flutter Source Validation meet the package's exact-SHA acceptance. It does not trigger Android packaging.
3. After exact-SHA source closeout, Code Full records the linked BUILD_APP_TASK with current source SHA/tree and successful validation run/job provenance. The task must be internally consistent with the active status row and checkpoint packet.
4. Build App triggers the existing issue-guarded signed Build App workflow. The issue must be owner-authored and contain the exact workflow marker, one task ID and one EXPECTED_SOURCE_SHA. The workflow must verify that the expected SHA is current main and has a terminal-success Source Validation run/job before signing/building or publishing.
5. If the Build App workflow finds an App code/test/native-build failure, Build App inspects the actual run/job/step, repairs the root cause inside the declared App repair envelope, commits the correction, waits for exact-SHA Source Validation SUCCESS, updates the task's source/validation provenance and creates a fresh owner-authored trigger issue. Never reuse a consumed issue or repeat an unchanged failing run.
6. Continue evidence-led repair/revalidation/build attempts until the existing GitHub Release/tag jexfyz-latest is successfully published and the APK plus matching source archive have been downloaded and verified byte-for-byte, or a genuine external, owner, security, dependency, permission or safety blocker remains. JE has no arbitrary three-cycle repair cap for this flow; blind/no-change retries are prohibited.

## Build App repair envelope

- May repair approved App-owned Dart source/tests and named Android native/build files needed to resolve an observed Build App failure. The exact active BUILD_APP_TASK declares the allowed repair roots/paths and the source/test regression expectation.
- Must preserve the entire regression suite, product requirements, App identity, telemetry truth, localization, persistence and security controls. Every code repair must pass Source Validation on its exact new SHA before another Build App trigger.
- Does not modify dependency manifests or lockfiles, add packages, upgrade the toolchain, change app identity, alter production signing secrets/certificates, escalate workflow permissions, change production Firebase/backend, or modify the production Release workflow from within the repair loop.
- Firmware, BLE/P1 protocol/security, protected OTA, device/serial/GPIO, flashing, energized loads and physical work are out of scope. Route a workflow-definition defect to Diskusi and Code Full; do not self-modify the release workflow during a Build App attempt.
- A genuine protected/out-of-scope blocker must be recorded with exact evidence and the resolver. Do not weaken or skip a required gate to complete a release.

## Build App and Release

- Build App and GitHub Release are one sequential delivery lane in the same Eksekusi Build App! conversation. The owner has authorized the existing guarded JE GitHub Release to follow automatically after all Build App gates pass; no separate second Release request is required for this workstream.
- Use only the existing signed workflow and existing jexfyz-latest GitHub Release/tag. Preserve the current production certificate/signing checks, matching source archive, least-privilege workflow controls, asset count and downloaded-byte verification.
- The non-publishing Debug APK workflow is not a mandatory pre-release stage. Use it only when a separate task explicitly requires a Debug artifact.
- No AAB, Play Store, Firebase App Distribution or other store/channel publication is authorized.

## Task continuity and evidence

- Code Full consumes only a live READY CODE_WORK_PACKAGE. Build App consumes only the linked live BUILD_APP_TASK. Neither slot authorizes the other lane.
- Executors resolve current live main and current file contents themselves; owner/Diskusi does not need to maintain Base SHA/Tree SHA or target blob hashes. Preserve exact SHA/tree/run/job in validation and release evidence.
- Preserve completed, superseded and consumed tasks/issues/runs as immutable history. Use a fresh issue event for each Build App attempt; never reopen or reuse an event that has already triggered a workflow.
- Distinguish Source Validation SUCCESS, signed Build App SUCCESS, GitHub Release publication, downloaded asset integrity, visual/OEM validation, BLE/OTA/security and physical cooler acceptance. A Release does not prove hardware or whole-App visual acceptance.

## Protected product boundaries

- Preserve JE Cooler identity, approved artwork, Flutter 3.47.2 / Java 17 / Gradle 9.3.1 compatibility, P1 framing/ACK/telemetry semantics, one BLE/session owner, authoritative device state, localization, persisted schemas and existing user data.
- OTA remains frozen. BLE App identity authorization remains a separate unresolved security workstream. Do not claim these are fixed by App source validation or release.
- Firmware remains a separate owner-compiled `.ino` deliverable. No firmware compile/flash, BIN publication, BLE hardware, OTA operation, power/load test or physical cooler acceptance occurs in this App delivery sequence.

## DEC-BRAIN-024 adoption

JE adopts the simple three-lane model for future JE App work. This supersedes the older 1–3 cycle Build App cap and the separate Debug-then-Release requirement for this JE-specific flow. The old Parent DEC-BRAIN-023 takeover is historical only for its named package; it does not route future JE App work to Parent Eksekusi. LOGOS remains unchanged.