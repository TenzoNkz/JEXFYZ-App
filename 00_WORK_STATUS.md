| Last updated | 2026-11-29T01:50:08+07:00 (Asia/Jakarta) |

> Event-driven project marker. It is not a live heartbeat or a GitHub lock.

## Current marker

| Field | Value |
|---|---|
| **STATUS** | **IN_PROGRESS** |
| SESSION STATUS | IN_PROGRESS — Diskusi conducts a broad static Firmware/App risk audit, with emphasis on BLE identity, OTA authenticity, thermal/fan protections and validation coverage. |
| WORK STATUS | IN_PROGRESS — source-level findings have been identified and durable Firmware/OTA documentation is being reconciled. No executable source, tests, configuration, workflow, BIN, build, OTA, flashing or device operation is authorized. |
| WORKSPACE | DISKUSI |
| Mode | Read-only source review, static security/safety analysis and documentation-only project-memory updates. |
| Request | 2026-11-29 — owner requests a full analysis to identify bugs/risks and Firmware improvement needs, granting broad analytical freedom. |
| Started / updated | 2026-11-29T01:50:08+07:00 / 2026-11-29T01:50:08+07:00 (Asia/Jakarta) |
| Source under review | `firmware/JEXFYZ-V7.2.ino`, blob `842e2a3952739001b232a3d9e327c592ff9a6b5a`; App source/test baseline remains Validation Only #339 PASS 362/362 and Build App #174 SUCCESS. |
| Main findings | OTA update-chain authentication gaps (SoftAP static credential/no separate HTTP auth, Online `setInsecure`, no sketch-level signed manifest or anti-rollback; Secure Boot/eFuse state unknown); BLE official-App identity not implemented; rapid Hotside-rise protection absent; Fan interlock is logical only with no tach/RPM input found; NTC/rail/current calibration and physical observability unverified; Local OTA timer prose/source mismatch. |
| Documentation updates | FIRMWARE_NOTES.md, Firmware technical reference, OTA_PROTECTION.md, OTA_REGRESSION_MEMORY.md, BLE_APP_AUTH.md, VOLTAGE_TRANSITION_MEMORY.md, REPOSITORY_UPGRADE_PLAN.md and HANDOVER.md are being reconciled. No Firmware/App executable code changed. |
| Next action | Complete documentation/checkpoint read-back, retain strict unverified/hardware boundaries, close Diskusi audit with prioritized recommendations. |
