| Last updated | 2026-11-29T02:05:00+07:00 (Asia/Jakarta) |

> Event-driven project marker. It is not a live heartbeat or a GitHub lock.

## Current marker

| Field | Value |
|---|---|
| **STATUS** | **COMPLETE** |
| SESSION STATUS | COMPLETE — Diskusi completed a broad static Firmware/App safety and security audit and reconciled the source pointers, technical findings and handover. |
| WORK STATUS | COMPLETE — key Firmware risks, current safeguards, evidence gaps and recommended follow-up priorities are documented. No executable source or protected operation was changed or performed. |
| WORKSPACE | DISKUSI |
| Mode | Read-only source review, static security/safety analysis and documentation-only project-memory updates. |
| Request | 2026-11-29 — owner requests full project analysis, with special focus on Firmware risks and needed improvements. |
| Started / completed | 2026-11-29T01:50:08+07:00 / 2026-11-29T02:05:00+07:00 (Asia/Jakarta) |
| Source under review | `firmware/JEXFYZ-V7.2.ino`, current main blob `842e2a3952739001b232a3d9e327c592ff9a6b5a`; FW_VERSION V7.2. Static source inspection only. |
| Confirmed App baseline | WP0–WP10 remains COMPLETED. Validation Only #339 / run 46127470525 / job 140925152695 PASS 362/362 on SHA c6206989cb0e30c94578c95b4d9c13bde5d36d71. Build App #174 / run 46128979174 / job 140929762652 SUCCESS on source c1408fff0fae10bf6b98237c4485c2c5fb77c368. |
| Highest-priority findings | Local OTA uses a source-defined shared SoftAP credential and no separate HTTP upload authentication; Online OTA uses `setInsecure()`; no sketch-level signed firmware manifest/publisher check or semantic anti-rollback; actual Secure Boot/eFuse/Flash Encryption state unknown. BLE official-App identity is not implemented. Rapid Hotside-rise shutdown is not implemented. Peltier/Fan interlock uses logical Fan state without tach/RPM input found. NTC calibration/placement, current/rail feedback and independent thermal cutoff lack evidence. |
| Additional findings | Local OTA hard-limit timer starts from SoftAP startup, not first client interaction as earlier prose implied. Two reset reports remain undiagnosed. OTA safe-state disables both Fan and Peltier while pre-empting ordinary NTC scheduling; prolonged-update thermal behavior is unverified. Current Firmware tests are App-side source contracts, not C++ compile/runtime tests. |
| Existing safeguards | Invalid NTC fail-safe; absolute Hotside threshold and stable re-arm; fail-closed persistent Voltage Lock; 200ms selector deadtime; 1s rail guard; conditional active-ramp pause/resume; cooperative millis() scheduler; OTA URL/redirect/size/stream/image-magic checks and radio handoff. These were verified statically, not on hardware. |
| Documentation commits | FIRMWARE_NOTES.md 97093ac664d44fc8186e74c6cb505fe3bc10caa1; Firmware technical reference ac6613e8bbbf3248227a5bffb0ee7662515ffaf9; OTA_PROTECTION.md 62d76fe36d1f0a2f5e14906ed00c88b55180c944; OTA_REGRESSION_MEMORY.md a51478452774d7d65c7d896782df166d24d53eb7; BLE_APP_AUTH.md 4ea4b648eccda8b88e38a66934055260c979fc5a; VOLTAGE_TRANSITION_MEMORY.md ff32cb4889cad645746bb4da603ba844199b4c50; REPOSITORY_UPGRADE_PLAN.md 7baea3df957345c609b79e65bb703a23f4427b16; PROJECT_STATE.md 08e372507807127a8b907c5e571c21b591076a43; HANDOVER.md 9913af3633ce58a14bc282157e62fea4b6b86cea; CHAT_TRANSFER.md 8dadc181f711c56e7c4864c9833d04344a735180. |
| Deferred/unverified | Arduino-ESP32 Core 3.3.7 compile, exact Firmware BIN/source identity, Secure Boot/eFuse/Flash Encryption state, NVS power-cycle, real BLE/OTA, NTC calibration, fan RPM, rail/current, thermal response, reset cause and physical cooler operation remain NOT RUN / UNVERIFIED / DEFERRED. |
| Scope boundary | No Firmware/App executable source, tests, configuration, workflow, BIN, Firebase production, BLE/P1 wire, OTA, signing, Build, flash or device operation changed or ran. WP0–WP10 App sequence remains closed. Any future implementation requires a fresh explicit owner command in the correct workspace. |
| Next action | Review the prioritized recommendations in Diskusi. Wait for cooler access for physical measurements; separately authorize any Firmware/OTA/BLE security implementation before changes or release. |
