# JE X FYZ / JE Cooler — Current Project State

Last reconciled: 2026-11-29T00:45:16+07:00 (Asia/Jakarta). Authority: MASTER_PROMPT.md.

## Current App source and validation

- **Latest validated App/test SHA:** c6206989cb0e30c94578c95b4d9c13bde5d36d71. Validation Only #339 / run 46127470525 / job 140925152695 terminal SUCCESS: locked dependencies PASS; formatter 63 files / 0 changed; analyzer 157 info / 0 warnings / 0 errors; Flutter 362/362 PASS.
- **Built release source SHA:** c1408fff0fae10bf6b98237c4485c2c5fb77c368. Commits from the validated SHA through this Build source were documentation/status only. No App source, tests, workflow or Gradle configuration changed after #339.
- **WP9 UI contract:** disconnected Home locked submenu card is informational without a Connect/Hubungkan CTA. Home's top-left Bluetooth control remains the existing manual Connection entry point; Connection sheet, Settings > Bluetooth and BLE/session ownership are preserved.
- **WP9 Home locked-card screenshot — REVIEWED (2026-11-28):** owner supplied a 691 × 1536 px Home capture labelled as the latest App (English / Light / disconnected). It visibly shows the lock icon, heading and supporting copy without a Connect/Hubungkan CTA; the dedicated top-left Bluetooth entry point remains visible. This visually covers the post-change locked-card state. Current latest published package is Build #174 on source `c1408fff0fae10bf6b98237c4485c2c5fb77c368`; the owner labels the image as the latest App, but the image contains no EXIF or embedded source marker, so exact package provenance is owner-confirmed rather than cryptographically established.

## Build App #174 — COMPLETED / SUCCESS

- Owner request: explicit "Eksekusi Build App!" in BUILD_APP workspace.
- Trigger: Issue #51 / ID 6662377983; exact issue title/body token; one new issue, no duplicate or retry.
- Actions: workflow 374946166 / run 46128979174 / attempt 1 / job 140929762652; terminal SUCCESS; steps 1–21 and cleanup 39–43 all SUCCESS.
- Immutable build SHA: c1408fff0fae10bf6b98237c4485c2c5fb77c368; issue, run, Release, direct tag target and source ZIP source marker match.
- Toolchain: Flutter 3.47.2, Dart 3.13.2, Java 17.0.21.1, Gradle 9.3.1.
- QC: analyzer 157 info / zero warnings and errors; Flutter 362/362; Android Gradle BUILD SUCCESSFUL in 2m41s (162 tasks, 161 executed, 1 up-to-date). Native :app:testDebugUnitTest was NO-SOURCE. Release APK built.
- Signing: one RSA-4096 signer; V1/V2/V3 true; DN CN=JE X FYZ, OU=JE X FYZ, O=JE X FYZ, L=Indonesia, ST=Central Java, C=ID; pinned certificate SHA-256 dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0.
- Protected version: Android Gradle versionName "Telegram @horizontalzzz"; Flutter package 1.0.0+3.
- Release ID 403010611 / tag jexfyz-latest / exact target c1408fff0fae10bf6b98237c4485c2c5fb77c368. Exactly two assets:
  - APK ID 803959642 / 56,213,595 bytes / SHA-256 dc5576c0018175878ef708721ebcb77098cd1ab03c742be7a0cbe616d5c58288.
  - Source ZIP ID 803959641 / 3,340,231 bytes / SHA-256 5ed5e3dd18e6fc7bf42aae3b5c5dbe9ddaaad6fa0602a7889efdf85c66805968.
- Step 21 downloaded both assets again, compared SHA-256 against runner-local outputs, validated ZIP integrity/source marker and rechecked downloaded APK V1/V2/V3, signer and pinned certificate. Gate SUCCESS.
- Warnings: 157 analyzer infos, package updates outside constraints, Kotlin/Android/Gradle deprecations, 3 ELF DWARF warnings, JAR timestamp/META-INF verifier warnings and one transient watcher message. None failed a gate; no retry/repair.
- Full evidence is in APP_BUILD_REPORT.md. Latest package summary and procedure baseline are in BUILD_NOTES.md.

## Remaining visual/device acceptance — NOT INCLUDED IN HOSTED BUILD

The updated Home locked card has now been captured and reviewed in the owner-provided latest-App screenshot (English / Light / disconnected, 691 × 1536 px): no Connect/Hubungkan CTA is visible and the top-left Bluetooth control remains available. The current repository Release is Build #174 on source `c1408fff0fae10bf6b98237c4485c2c5fb77c368`; the screenshot is owner-attributed to the latest package but contains no embedded source/build identifier. Other Dashboard tabs, Settings subpages, Usage Statistics, additional dialogs/sheets and Floating Monitor configuration/native overlay are not individually established by this new image. Cooler BLE discovery/session, command behavior, telemetry, Firmware interaction, thermal/electrical performance and OTA remain DEFERRED / NOT TESTED until physical cooler access. Hosted Build/CI and this screenshot do not prove those areas. No device or Firmware operation was performed in BUILD_APP.

## WP0–WP10 App rework status — COMPLETED

- **WP10 final closure:** COMPLETED on 2026-11-29 after a fresh explicit owner command. The closure scope reconciled live main, all tracked-path dispositions, all 12 formatter-touched files, relevant comments, widget/source-contract limitations, exact-SHA test evidence, release boundary, residual platform evidence and durable handover. WP10 changed project documentation only; no App source/test/config/workflow or protected scope changed.
- **Live inventory:** preflight main HEAD 98c4273e688aa4902c9e11a0a1815c5c451826c7; recursive tree 251e88b0251efbe90850aea2763591106a520349; 185 entries / 139 tracked blobs / 46 tree entries; truncated=false. REPOSITORY_UPGRADE_PLAN has 139 unique path rows for all 139 blobs, with no missing, stale or duplicate path.
- **Latest App source/test validation:** Validation Only #339 / run 46127470525 / job 140925152695, exact source/test SHA c6206989cb0e30c94578c95b4d9c13bde5d36d71, terminal SUCCESS: locked dependencies PASS; formatter 63 files / 0 changed; analyzer 157 info / 0 warnings / 0 errors; Flutter 362/362 PASS. The code/test/config/workflow tree at WP10 preflight is identical to the tree tested by #339; only 11 Markdown paths differ.
- **Test review:** test/widget_test.dart contains 120 declarations (17 widget and 103 regular), 89 source reads across 45 bodies and 10 whitespace-normalized source-fragment checks. These are lexical structural assertions, not AST-aware runtime proofs. No test was weakened or removed; the limitation is retained.
- **Current package:** Build App #174 / run 46128979174 / job 140929762652 remains terminal SUCCESS on immutable source c1408fff0fae10bf6b98237c4485c2c5fb77c368; tag jexfyz-latest targets that commit. This Build predates WP10 and is not a WP10 action.
- **Remaining limitations:** Whole-App visual status is VISUAL NOT VERIFIED; only the updated Home locked-card screenshot and earlier owner-accepted individual views are reviewed. Android/OEM/native Floating Monitor runtime, SQLite v1→v2 fixture and Usage Statistics 1h/6h/24h profiles were not run. Local Flutter/Dart/Gradle/ADB/emulator checks are BLOCKED / NOT RUN. Cooler BLE, commands, telemetry, Firmware interaction, thermal/electrical behavior and OTA remain DEFERRED / NOT TESTED. Protected BLE App identity/security and owner-review assets remain unchanged.
- **Next App work package:** NONE within WP0–WP10. WP10 is the final planned package and is COMPLETED. Any new work requires a new explicit owner command in the correct workspace.

## Post-WP10 maintenance assessment — no immediate source repair identified

The 2026-11-29 Discussion review found no failing current-source Validation Only gate or specific functional source defect requiring an immediate patch. The App Code WP0–WP10 sequence remains closed; this assessment does not reopen it.

- **Native Android test coverage:** Build #174's `:app:testDebugUnitTest` reported `NO-SOURCE`; no native JUnit test sources ran. This is a coverage gap, not evidence that the APK build failed. Consider adding deterministic JVM tests for pure Kotlin/native contracts when a separate native-maintenance scope is authorized; hardware/service integration still needs its own runtime evidence.
- **Toolchain/dependency maintenance:** Build #174 recorded 157 analyzer info-level diagnostics (zero warnings/errors), 31 dependency versions newer but outside current constraints, and Android/Kotlin DSL/Gradle deprecation notices. Kotlin Gradle Plugin 2.2.20 was noted as approaching the Flutter 3.47.2 supported floor. Do not perform a bulk dependency or toolchain upgrade; plan a separate compatibility-matrix migration with locked dependency and full regression gates.
- **Packaging/signature warnings:** three generated ELF libraries contain DWARF debug information; JAR verification notes missing signing timestamp and META-INF entries outside its JarInputStream signature view. APK V1/V2/V3 verification and the pinned signer check passed. Review/mitigate these warnings only through a separately scoped packaging/security assessment; do not alter signing configuration based on warnings alone.
- **Security boundary:** BLE App identity/authentication remains protected/blocked pending a separately owner-approved trusted-device design. Do not infer cryptographic peer authentication from the P1 protocol or the current successful build.
- **Visual/platform boundary:** the owner-provided Home lock-card screenshot is reviewed and accepted for that state; whole-App visual status remains VISUAL NOT VERIFIED because other surfaces and native Floating Monitor rendering were not all evidenced. This is an evidence limitation, not a demonstrated visual defect. Cooler BLE/commands/telemetry/Firmware/thermal/electrical/OTA remain DEFERRED / NOT TESTED.
- **Documentation correction:** BUILD_NOTES.md's current Build #174 summary has been updated to reflect the later owner-provided Home screenshot; APP_BUILD_REPORT.md remains a historical Build-time ledger and its original timestamped statement is retained.

**Disposition:** no mandatory App source repair is identified from the current evidence. Any native-test, toolchain, packaging/security or BLE identity follow-up is a new separately scoped work item requiring a fresh explicit owner command in the appropriate workspace.

## Post-WP10 Firmware safety/security audit — 2026-11-29

**Scope:** static source review in Diskusi of active `firmware/JEXFYZ-V7.2.ino` (blob `842e2a3952739001b232a3d9e327c592ff9a6b5a`), source-contract tests and the canonical Firmware/OTA/BLE/rail notes. This is not an Arduino build, firmware binary review, eFuse readout, OTA run or hardware inspection. No executable source or protected Firmware/OTA behavior was changed.

### High-priority findings

- **OTA trust chain:** Local OTA uses a fixed SoftAP passphrase stored in the sketch and exposes `/update` without a separate HTTP request-auth check. Online OTA uses `cloudClient.setInsecure()`, so server certificate identity is not authenticated. The sketch performs URL/redirect/status/length/size/image-magic/stream checks but no app-level signed manifest or publisher digest check. ESP32-C3 Secure Boot V2 may enforce signed images if enabled/provisioned; actual device eFuse/bootloader state and signed BIN provenance are **UNKNOWN / UNVERIFIED**. Online version validation is syntax plus exact equality; the sketch has no semantic anti-rollback rule, and Local OTA has no source-level version ordering check. OTA remains protected/frozen.
- **BLE App identity:** encrypted bonded Just Works pairing and `SYNC_READY` do not prove the peer is the official App. The source has no per-install key proof, firmware-pinned App trust anchor, challenge-response, authenticated enrollment or replay protection. A third-party bonded BLE client may be able to issue normal commands; `BLE_APP_AUTH.md` remains BLOCKED.
- **Thermal rise requirement:** rapid Hotside-rise/rate-of-rise shutdown is an explicit owner requirement but is **NOT IMPLEMENTED** in V7.2. The absolute limit is the only thermal authority; NTC is sampled once per second. Do not invent a slope threshold or add averaging contrary to the owner's instruction; derive it from measured thermal response/noise.
- **Fan failure detection:** Peltier gating checks the logical `fanOn` state, not tach/RPM or airflow. No fan feedback input was found in the sketch. A physical fan stall/disconnect may not be detected if the software command remains ON. Confirm the actual fan wiring/tach capability and any independent thermal cutout before claiming fan-failure safety.
- **Sensor and power observability:** the code assumes a 10 kΩ / Beta-3950 NTC, 10 kΩ divider and 3.3 V reference, with no in-repository calibration/placement record or second sensor. `currentVoltage` is the selector's software state; Fan/Peltier telemetry is control state, not measured RPM/current/output voltage. No power-path schematic, current/voltage sensor data, thermal-fuse specification or complete component datasheet set was found in the reviewed repository evidence.
- **OTA timing/output concerns:** the Local OTA 60-second hard-limit timer is measured from SoftAP start, not reset on first client connection, despite earlier “after interaction” prose. OTA safe outputs turn both Peltier and Fan OFF, and OTA priority pre-empts the ordinary NTC scheduler. This is the current protected contract, but cooldown/thermal behavior during a prolonged update remains unverified.

### Existing controls confirmed

Invalid NTC forces Peltier OFF, Fan 100%, Adaptive OFF and requests 5 V safe state. Absolute Hotside limit, stable-below-limit re-arm, fail-closed persistent Voltage Lock, 200 ms break-before-make, 1 second rail guard, active-only 5 second Peltier soft-start pause/resume and cooperative `millis()` scheduling are present in source. Online OTA retains its allowlist, redirect, status, size, stream and image-magic checks. These strengths do not resolve the authentication, measured-feedback or physical-validation gaps above.

### Evidence limitations and recommended sequence

- `test/firmware_qc_contract_test.dart` is an App-side Flutter test reading Firmware source text. It does not compile or execute the C++ state machine. It also asserts the current SoftAP password literal; revisit that assertion only as part of an approved credential redesign.
- No exact Arduino-ESP32 Core 3.3.7 compile log, source-to-BIN checksum, eFuse/Secure Boot state, independent signed-image report, reset waveform, NTC calibration, fan RPM/current measurement, power-path schematic or physical thermal trace is recorded.
- Priorities for a separately authorized workstream: (1) inspect actual Secure Boot/eFuse/flash-encryption provisioning and design OTA image/publisher authentication, local-update auth and anti-rollback; (2) design BLE trusted-App enrollment and challenge-response; (3) design and bench-validate rapid Hotside-rise protection, fan-failure detection and NTC calibration/independent cutoff; (4) add host-side Firmware state-machine tests and exact Arduino compile/BIN provenance; (5) verify rail/reset/OTA thermal behavior on the physical cooler.
- **No implementation or operation was performed:** no Firmware source, BIN, Firebase production, OTA, P1 wire, signing material, App source, Build, flash or device operation changed or ran. Keep OTA and Firmware authorization boundaries intact. WP0–WP10 App rework remains COMPLETED; this is a new static audit, not a reopening of that sequence.

## Current disposition

BUILD_APP work item #174 is COMPLETED_SUCCESS. Live Actions reconciliation found no active run, retry or pending Release publication. WP0–WP10 App rework is COMPLETED; no next WP is pending in this sequence. Any new Build requires a fresh explicit owner command.
