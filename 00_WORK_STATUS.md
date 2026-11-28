| Last updated | 2026-11-29T02:08:00+07:00 (Asia/Jakarta) |

> Event-driven project marker. It is not a live heartbeat or a GitHub lock.

## Current marker

| Field | Value |
|---|---|
| **STATUS** | **COMPLETE** |
| SESSION STATUS | COMPLETE — Diskusi completed the broad static Firmware/App safety and security review, reconciled source pointers and risks, updated canonical handover, and verified all final documentation reads. |
| WORK STATUS | COMPLETE — source-level Firmware risks, existing controls, evidence gaps and prioritized recommendations are documented. No executable source or protected operation was changed or performed. |
| WORKSPACE | DISKUSI |
| Mode | Read-only source review, static security/safety analysis and documentation-only project-memory updates. |
| Request | 2026-11-29 — owner requests a full project analysis to find bugs/risks, especially Firmware improvements, granting broad analytical freedom. |
| Started / completed | 2026-11-29T01:50:08+07:00 / 2026-11-29T02:08:00+07:00 (Asia/Jakarta) |
| Source under review | `firmware/JEXFYZ-V7.2.ino`, live main blob `842e2a3952739001b232a3d9e327c592ff9a6b5a`; FW_VERSION V7.2. Static source inspection only. |
| Highest-priority findings | OTA update-chain authentication gaps (source-defined shared SoftAP credential/no separate HTTP upload auth; Online `setInsecure`; no sketch-level signed manifest/publisher verification or semantic anti-rollback; Secure Boot/eFuse/Flash Encryption state unknown); BLE official-App identity not implemented; rapid Hotside-rise safety requirement absent; Peltier interlock uses logical Fan state without tach/RPM input found; NTC calibration/placement and independent cutoff lack evidence. |
| Additional findings | Rail/Fan/Peltier telemetry is commanded state, not measured voltage/current/RPM; Local OTA 60s timer starts at SoftAP startup and contradicts earlier prose; OTA safe-state turns Fan/Peltier off and pre-empts NTC loop; two reset reports lack reset reasons/waveforms; Firmware contract tests are source-text checks, not C++ compile/runtime tests. |
| Existing safeguards | Invalid NTC fail-safe; absolute Hotside threshold and stable re-arm; fail-closed Voltage Lock persistence; 200ms selector deadtime; 1s voltage guard; active-only 5s soft-start pause/resume; cooperative `millis()` scheduler; OTA allowlist/redirect/size/stream/image checks and radio handoff. Static source review only. |
| Documentation commits | FIRMWARE_NOTES.md 97093ac664d44fc8186e74c6cb505fe3bc10caa1; Firmware technical reference ac6613e8bbbf3248227a5bffb0ee7662515ffaf9; OTA_PROTECTION.md 62d76fe36d1f0a2f5e14906ed00c88b55180c944; OTA_REGRESSION_MEMORY.md a51478452774d7d65c7d896782df166d24d53eb7; BLE_APP_AUTH.md 4ea4b648eccda8b88e38a66934055260c979fc5a; VOLTAGE_TRANSITION_MEMORY.md ff32cb4889cad645746bb4da603ba844199b4c50; REPOSITORY_UPGRADE_PLAN.md 7baea3df957345c609b79e65bb703a23f4427b16; PROJECT_STATE.md 08e372507807127a8b907c5e571c21b591076a43; HANDOVER.md 9913af3633ce58a14bc282157e62fea4b6b86cea; CHAT_TRANSFER.md 674410bfa37419d6fe39ac4e1d82033e7f3f90c4. |
| Deferred/unverified | Arduino-ESP32 Core 3.3.7 compile, exact Firmware BIN/source identity, Secure Boot/eFuse/Flash Encryption state, NVS power-cycle, real BLE/OTA, NTC calibration, fan RPM, rail/current, thermal response, reset cause and physical cooler operation remain NOT RUN / UNVERIFIED / DEFERRED. Cooler is unavailable to the owner. |
| Scope boundary | No Firmware/App executable source, tests, configuration, workflow, BIN, Firebase production, BLE/P1 wire, OTA, signing, Build, flash or device operation changed or ran. WP0–WP10 App sequence remains closed. Any future implementation needs a fresh explicit owner command in the correct workspace. |
| External operation | No active Actions or external operation. No Firmware compile/BIN, Build, OTA, Firebase, flash or device operation started in this Discussion. |
| Next action | Use the findings as the basis for a separately authorized Firmware security/safety scope. Wait for cooler access before physical validation; do not start implementation or Firmware release from this Discussion. |
