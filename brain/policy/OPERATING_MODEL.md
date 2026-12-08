# JE X FYZ Child Operating Model

Last reconciled: 2026-12-08 (Asia/Jakarta). Authority: JE Master Policy and owner decision DEC-BRAIN-024.

JE uses exactly three independent conversations with separate counters and sequential ownership:

| Role | Responsibility | Completion handoff |
|---|---|---|
| Diskusi! | Discusses requirements, investigates failures, decides scope/acceptance, and saves canonical decisions plus a complete CODE_WORK_PACKAGE in the repository. | Hands the approved package to Eksekusi Code Full!. |
| Eksekusi Code Full! | Implements the approved App code and tests, repairs in-scope code failures, and runs read-only GitHub Actions Source Validation / repository checks until the exact final SHA is clean. It never packages or releases the App. | Records exact SHA/tree and successful validation runs/jobs, then creates the linked BUILD_APP_TASK for Eksekusi Build App!. |
| Eksekusi Build App! | Owns signed App Build/Release, diagnoses real failures, and autonomously repairs App source/tests, Android build configuration, evidenced dependency/toolchain causes and the guarded build/validation workflow pipeline under `APP_REPAIR_DOMAIN_V2`; it revalidates every repair SHA and continues to verified Release/assets or a genuine blocker. | Records each repair's root cause/diff/CI provenance and final Release/tag/APK/source-archive evidence or a concrete blocker. |

## DEC-JE-025 — One-prompt autonomous completion

A single initial owner command starts the selected executor's entire authorized lane. The executor keeps working through inspection, implementation, failure diagnosis, in-scope root-cause correction, regression tests and required verification until the acceptance criteria pass or a concrete blocker remains. Do not require another owner prompt for ordinary continuation, and do not send a fixable failure to Diskusi or another executor.

- **Code Full loop:** consume exactly one READY `CODE_WORK_PACKAGE`; inspect its complete exact path/operation allowlist and relevant callers, state owners, tests, fixtures, validation tools and workflow consumers; implement all approved changes; batch justified in-scope fixes; rerun focused checks, Documentation Validation and Flutter Source Validation until terminal SUCCESS on the same exact implementation SHA. No Build App issue, packaging, signing or publication is part of this lane.
- **Build App loop:** consume the linked active `BUILD_APP_TASK`; for the DEC-BRAIN-024 continuous signed task verify V2 is ACTIVE, trigger the existing guarded workflow, diagnose actual run/job/step logs, repair every fixable failure inside the fixed V2 domain—including the signed Build App workflow itself—then require exact-SHA Source Validation SUCCESS and a fresh owner-authored issue for each justified retry. Continue through signed Release/tag and downloaded asset integrity checks or a genuine blocker.
- **True blockers only:** exact path/domain outside authorization, unresolved requirement or owner decision, protected BLE/P1/OTA/authentication/data/signing/Firmware/physical-safety change, unavailable owner-controlled secret/certificate/permission, or an actual runner/network/service dependency. Record the precise evidence and resolver. Never broaden scope or weaken quality gates to avoid a blocker.

## Normal delivery sequence

1. Diskusi prepares and saves one complete CODE_WORK_PACKAGE. No App/Firmware implementation changes or external triggers occur in Diskusi.
2. Code Full consumes that package, implements the full approved scope and its regressions, then runs the read-only Source Validation workflow. It fixes in-scope failures and repeats until Documentation Validation and Flutter Source Validation meet the package's exact-SHA acceptance. It does not trigger Android packaging.
3. After exact-SHA source closeout, Code Full records the linked BUILD_APP_TASK with current source SHA/tree and successful validation run/job provenance. The task must be internally consistent with the active status row and checkpoint packet.
4. Build App triggers the existing issue-guarded signed Build App workflow. The issue must be owner-authored and contain the exact workflow marker, one task ID and one EXPECTED_SOURCE_SHA. The workflow must verify that the expected SHA is current main and has a terminal-success Source Validation run/job before signing/building or publishing.
5. If any Build App, Android, App test, dependency/toolchain, repository script/test or guarded-pipeline failure occurs, Build App inspects the actual run/job/step and logs, identifies the root cause, and repairs it inside `APP_REPAIR_DOMAIN_V2` (including the signed workflow itself). It commits only the minimum correction, preserves protected invariants, waits for terminal exact-SHA Source Validation SUCCESS, updates task provenance and creates a fresh owner-authored issue trigger. A fixable V2 failure is never handed back to Code Full or Diskusi. Never reuse a consumed issue or repeat an unchanged failing run.
6. Continue evidence-led repair/revalidation/build attempts until the existing GitHub Release/tag `jexfyz-latest` is successfully published and both the APK and matching source archive have been downloaded and verified byte-for-byte, or a genuine external/owner/protected-boundary blocker remains. No arbitrary repair-cycle cap applies to this DEC-BRAIN-024 signed-release flow; blind/no-change retries are prohibited.

## Build App repair envelope

- The signed DEC-BRAIN-024 task declares `WRITE_SCOPE=APP_REPAIR_DOMAIN_V2`. This fixed versioned domain includes App Dart/native code and tests, Android build configuration, necessary dependency/toolchain files, the guarded signed Build App and read-only Source Validation workflow definitions, repository build scripts/contract tests, Build App task template/notes, and the limited operational records required to update the same task and handoff.
- Build App may modify, add or remove files only inside the domain's exact roots/paths and only when an actual failing run/job/step establishes the need. The task checker and signed workflow independently enforce the same domain manifest and protected exclusions; there is no generic wildcard or unrestricted repository-write token.
- Build App preserves all existing regression tests and adds focused coverage for repaired defects. Workflow changes retain owner-only issue-open triggers, current-main/exact-SHA provenance, read-only Source Validation, least-privilege job permissions, immutable action pins, architecture/security checks, official signer/certificate identity, V1/V2/V3 signature checks, source archive parity, Release/tag identity and downloaded-asset count/hash/byte equality. No gate may be removed, skipped, weakened or hidden.
- Dependency manifest/lockfile or toolchain edits are allowed only when actual failure logs prove they are necessary and no smaller safe correction exists; retain locked reproducibility, avoid arbitrary/new packages, document the reason, and run full dependency/analyzer/test/Android-build/security/compatibility checks.
- The domain permanently excludes secret values/private key material, signer/certificate rotation, App ID/version, production Firebase credentials/config, permission/exported-component escalation, approved assets/binaries, BLE/P1 protocol/security, protected OTA, Firmware/hardware, device/serial/GPIO, flashing, energized loads and physical tests. These are real protected blockers for owner/Diskusi decision.
- A fixable issue inside this domain must not be handed back to Code Full. Every repair requires the same active task and original `REPAIR_BASE_SHA`, concrete failure evidence, task marker, monotonic count, exact complete-diff validation, terminal exact-SHA Source Validation SUCCESS and a fresh owner-authored issue. `MAX_REPAIR_CYCLES=UNBOUNDED` means continue only with justified corrections until verified Release or a genuine blocker; no blind retries.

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

- Preserve JE Cooler identity, approved artwork, Flutter/Dart/Java/Gradle compatibility unless an evidence-backed minimum toolchain correction is required, P1 framing/ACK/telemetry semantics, one BLE/session owner, authoritative device state, localization, persisted schemas and existing user data. Build App may repair build-toolchain causes only inside `APP_REPAIR_DOMAIN_V2` and must rerun the complete compatibility/security checks.
- OTA remains frozen. BLE App identity authorization remains a separate unresolved security workstream. Do not claim these are fixed by App source validation or release.
- Firmware remains a separate owner-compiled `.ino` deliverable. No firmware compile/flash, BIN publication, BLE hardware, OTA operation, power/load test or physical cooler acceptance occurs in this App delivery sequence.

## DEC-BRAIN-024 adoption

JE adopts the simple three-lane model for future JE App work. This supersedes the older 1–3 cycle Build App cap and the separate Debug-then-Release requirement for this JE-specific flow. The old Parent DEC-BRAIN-023 takeover is historical only for its named package; it does not route future JE App work to Parent Eksekusi. LOGOS remains unchanged.