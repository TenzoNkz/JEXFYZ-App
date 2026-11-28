| Last updated | 2026-11-29T01:26:00+07:00 (Asia/Jakarta) |

> Event-driven project marker. It is not a live heartbeat or a GitHub lock.

## Current marker

| Field | Value |
|---|---|
| **STATUS** | **COMPLETE** |
| SESSION STATUS | COMPLETE — Diskusi confirmed the existing Build #174 APK is the package to use for the deferred physical cooler test. |
| WORK STATUS | COMPLETE — Build #174 includes the validated WP9 locked-card removal; the App source/test tree built by #174 matches Validation Only #339, with only documentation/status changes after that validation. No new Build is required for the planned hardware test unless App source changes before testing. |
| WORKSPACE | DISKUSI |
| Mode | Read-only package/source provenance review and documentation-only status update. |
| Request | 2026-11-29 — owner asks whether the physical cooler test later needs a new Build App or can use the latest release. |
| Started / completed | 2026-11-29T01:26:00+07:00 / 2026-11-29T01:26:00+07:00 (Asia/Jakarta) |
| Verified package | Build App #174 / run 46128979174 / job 140929762652 / source c1408fff0fae10bf6b98237c4485c2c5fb77c368 / release tag jexfyz-latest. APK SHA-256 dc5576c0018175878ef708721ebcb77098cd1ab03c742be7a0cbe616d5c58288. |
| Source parity | Latest validated App/test SHA c6206989cb0e30c94578c95b4d9c13bde5d36d71, Validation Only #339, 362/362 tests PASS. Project records the code/test/config/workflow/Gradle/asset tree used for Build #174 as identical to the validated tree; differences were documentation/status only. WP9 lock-card CTA removal is included in that validated code. |
| Decision | Use the existing Build #174 APK for the future cooler hardware test. No new Build is needed unless App source changes or a concrete test-blocking defect is found before the test. |
| External operation | Build App #174 is prior terminal SUCCESS. No Build, Validation Only, device or Firmware operation started in this Discussion. |
| Next action | When the cooler is available, install/use Build #174 and record device/app/package details with the BLE, command, telemetry and physical test results. |
