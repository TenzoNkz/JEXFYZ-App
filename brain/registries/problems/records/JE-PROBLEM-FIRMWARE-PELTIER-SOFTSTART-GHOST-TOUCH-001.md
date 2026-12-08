# JE-PROBLEM-FIRMWARE-PELTIER-SOFTSTART-GHOST-TOUCH-001 — Peltier soft-start correlates with phone ghost touch

- Status: FIX_APPLIED_NOT_VERIFIED.
- Category: FIRMWARE / CI-WORKFLOW / HARDWARE-SAFETY.
- First reported: 2026-12-08 (Asia/Jakarta).
- Last updated: 2026-12-08 (Asia/Jakarta).
- Reporter / source: USER-REPORTED / SOURCE-INSPECTED.
- Severity / priority: HIGH.
- Confidence: MEDIUM for the temporal correlation; LOW for the electrical coupling/root cause.

## Owner-reported problem

The owner reports that severe VBUS ripple occurs during Peltier soft-start and that the switching disturbance is associated with ghost touches on the connected phone touchscreen. The owner requests a Firmware-side mitigation so the change can be executed through Eksekusi Code Full.

## Expected versus observed behavior

- Expected: Peltier activation should introduce a controlled, bounded change in average load demand, without a sudden multi-step duty catch-up after a delayed firmware loop, while all existing cooling/rail/safety behavior remains intact.
- Observed: The owner reports phone ghost touch temporally associated with Peltier soft-start switching. No oscilloscope trace, measured VBUS ripple value at a defined bandwidth, phone charging state, touchscreen error log, or controlled A/B evidence was supplied.
- User impact: Unintended phone touch input while controlling the cooler can disrupt App interaction and may result in accidental control requests.
- Frequency / recurrence: Owner-reported during Peltier soft-start. Exact repeatability and phone/device conditions remain unverified.

## Affected system and environment

- Component / feature: ESP32-C3 Firmware Peltier MOSFET PWM soft-start.
- Repository / branch: TenzoNkz/JEXFYZ-App / main.
- Historical intake baseline: Firmware V7.2 blob `842e2a3952739001b232a3d9e327c592ff9a6b5a`; task intake `d9ce9d74a7802cde9af4fed18ccab21ab9ccfe42`, recursive tree complete, 354 entries, `truncated=false`. Current implemented source: V7.3 blob `b891086129888ad79d7c510271dcca1c2c675187`; final repository SHA `256c1c83d0f19635b1f6e2ad79e0a4f96f264a77`, recursive tree 358 entries, `truncated=false`.
- App / Firmware / Android / OS / dependency versions: Active source `FW_VERSION="V7.2"`; ESP32-C3 Super Mini / Dev Module; documented target Arduino-ESP32 Core 3.3.7. Exact phone model/OS, supply model and installed BIN identity were not supplied.
- Exact affected paths: `firmware/sketches/JEXFYZ-V7.2/JEXFYZ-V7.2.ino`; `app/test/firmware_qc_contract_test.dart`; `.github/workflows/jexfyz-app-validation.yml`; firmware-specific repository tests.
- Related issue / task / decision IDs: Code Work Package `JE-FW-PELTIER-SOFTSTART-EMI-MITIGATION-001`; separate rail-transition contract `evidence/firmware/regressions/VOLTAGE_TRANSITION_MEMORY.md`.

## Reproduction and evidence

1. Owner reports ghost touch occurs during Peltier soft-start; this is USER-REPORTED temporal correlation, not independently reproduced.
2. Live source at the recorded blob sets Peltier PWM to 20 kHz / 8-bit and a 5,000 ms OFF-to-ON ramp.
3. The active `processPeltierSoftStart()` computes duty from total elapsed time and can increase the commanded duty by more than one count on a loop iteration after a delayed loop.
4. Firmware technical notes state that the sketch does not include a VBUS voltage/current sensor or Peltier current-feedback channel; output telemetry is controller-reported state, not measured current/voltage.
5. The existing rail-transition contract captures an interrupted soft-start, forces PWM to 0% during selector handoff, waits the existing 200 ms deadtime and 1,000 ms guard, then restarts only that interrupted ramp. Completed ramps stay at 100%; OFF, NTC/Hotside safety and OTA cancel deferred resume.
6. Evidence classification: USER-REPORTED / SOURCE-INSPECTED. No electrical waveform, physical touch reproduction, Firmware compile or device test is yet available.

## Diagnosis

- Root cause: HYPOTHESIS.
- Explanation: The present elapsed-time duty formula is a five-second linear average-duty ramp; if the cooperative loop is delayed it can catch up by several PWM counts in one update. A slower bounded duty-slew envelope may reduce the rate of average load-current change and associated low-frequency supply transient during soft-start. It cannot suppress the 20 kHz PWM edges themselves or guarantee elimination of common-mode/radiated EMI.
- Supporting evidence: Current source uses 20 kHz / 8-bit PWM, a 5-second ramp, and elapsed-time-derived duty. The reviewed sketch has no VBUS or Peltier current measurement. The owner reports a temporal correlation with phone ghost touch.
- Alternative causes not ruled out: Conducted differential/common-mode coupling through charger/power wiring; radiated coupling from MOSFET switching loop or Peltier cabling; ground bounce; phone/touch-controller susceptibility; charger common-mode leakage; USB cable routing; capture artifact or another EMI source.
- Unknowns / limitations: No measured VBUS ripple waveform/amplitude, current trace, probe setup/bandwidth, phone model, charging/no-charging A/B result, Peltier electrical spec, driver schematic, gate waveform or physical validation. Firmware-only work cannot prove or fully eliminate these paths.

## Resolution plan and authorization

- Matching CODE_WORK_PACKAGE: `JE-FW-PELTIER-SOFTSTART-EMI-MITIGATION-001`.
- Authorized implementation paths and operations: Bump active sketch to `FW_VERSION="V7.3"` and matching `firmware/sketches/JEXFYZ-V7.3/JEXFYZ-V7.3.ino`; replace the current V7.2 active .ino while preserving the one-active-sketch rule; update the Firmware source contract test, add a host-side deterministic test of the real duty-slew helper, add `firmware/**` to the read-only Source Validation push path filter, and update the exact Firmware source/transition reference documents named in the Code Work Package.
- Explicit exclusions / protected invariants: No App runtime changes, BLE/P1 protocol/security, OTA, bootloader, NVS schema, sensor cadence, pinout, PWM frequency/resolution, selector state machine, hardware/PCB, power supply, wiring, GPIO, flashing or device operation. No dependencies/toolchain upgrade or BIN repository mutation.
- Proposed minimum repair: Change the average-duty soft-start profile to a nominal approximately 12-second monotonic ramp with a maximum increase of one 8-bit duty count per 47 ms. If the main loop stalls, update at most one count when it resumes; do not accumulate missed intervals or jump duty to catch up. Use wrap-safe unsigned elapsed-time comparisons and update the last-step timestamp to the actual current time. Preserve immediate safety/off and all existing pause/resume logic.
- Acceptance criteria: Source uses 20 kHz / 8-bit PWM unchanged; target duty advances by no more than one count per eligible call and never decreases during ordinary ramp; interval gating is rollover-safe; delayed-loop simulation still produces a single-count step; duty saturates at 255; stop/explicit OFF/safety/OTA clear ramp timestamps and deferred resume; interrupted voltage transitions retain the existing fresh-ramp and guard contract; completed ramp remains continuous at 100%; source has exactly one active versioned .ino and matching filename/FW_VERSION; host C++ helper tests and App source-contract tests pass; Documentation Validation and Flutter Source Validation reach terminal SUCCESS on the same exact SHA.
- Retry / rollback / stop conditions: If implementation requires a sensor, power-stage, PWM frequency or OTA change, stop and return to Diskusi for a separately scoped decision. No arbitrary current, voltage or thermal thresholds may be invented.
- Rollback/containment: Revert only the V7.3 source/test changes if source or contract validation fails; preserve V7.2 in Git history. Do not flash an unvalidated sketch.
- Residual risk: This reduces average-duty slew only. It is not closed-loop current limiting, does not reduce the amplitude of each individual 20 kHz ON pulse, and cannot be claimed to resolve all forms of conducted/common-mode/radiated EMI or phone ghost touch without physical testing.

## Resolution evidence

- **Disposition:** FIX_APPLIED_NOT_VERIFIED. V7.3 source implementation and source/host/CI acceptance are complete; the owner-reported physical symptom has not been verified as resolved.
- **Final source:** `firmware/sketches/JEXFYZ-V7.3/JEXFYZ-V7.3.ino`, `FW_VERSION="V7.3"`, blob `b891086129888ad79d7c510271dcca1c2c675187`; exactly one active versioned `.ino` remains.
- **Implementation commits:** `5dbb5c29cccbd7d24f54ef562230e1d5db03b6c1` and final reference/source reconciliation `256c1c83d0f19635b1f6e2ad79e0a4f96f264a77`.
- **Source Validation:** run `47916004237` / job `146965941333`, terminal SUCCESS on exact SHA `256c1c83d0f19635b1f6e2ad79e0a4f96f264a77`; formatter 63 files / 0 changed, analyzer 158 info / 0 warnings / 0 errors, Flutter tests 368/368 PASS.
- **Documentation Validation:** run `47916003918` / job `146965942489`, terminal SUCCESS on the identical SHA; 124/124 repository Python tests PASS including actual extracted-helper host C++ coverage, and 149 tracked Markdown files passed link/fragment checks.
- **Implemented envelope:** Peltier PWM remains 20 kHz / 8-bit; nominal average-duty ramp 12,000 ms, maximum one duty count per 47 ms, wrap-safe elapsed-time gate, no catch-up after loop stall. No current/VBUS feedback or reduction of individual switching-edge amplitude is implemented.
- **Not performed / not verified:** Arduino-ESP32 Core 3.3.7 ArduinoDroid compilation, BIN-to-source identity, OTA, flashing, runtime operation, oscilloscope/current/VBUS measurement, controlled touch A/B, or cooler safety/thermal testing.
- **Final disposition:** FIX_APPLIED_NOT_VERIFIED. Physical ghost-touch/EMI reduction remains open pending owner evidence.
- **Date updated:** 2026-12-08.

## Occurrence and handoff history

- 2026-12-08: Owner clarified that the ghost touch correlates with Peltier soft-start switching and requested a Firmware-side fix. Diskusi inspected the active V7.2 source and preserved the limits above. Firmware Code Work Package is READY_FOR_EXECUTION_COMMAND; App icon work is deferred by owner priority.

## Resume without the original chat

- Search terms: ghost touch during Peltier soft-start; VBUS ripple; 20 kHz PWM; V7.3 12-second average-duty slew.
- Current exact problem status: FIX_APPLIED_NOT_VERIFIED. Source implementation and exact-SHA source/Docs validation are complete.
- Current source/evidence: `firmware/sketches/JEXFYZ-V7.3/JEXFYZ-V7.3.ino`, blob `b891086129888ad79d7c510271dcca1c2c675187`; final source SHA `256c1c83d0f19635b1f6e2ad79e0a4f96f264a77`; Source run `47916004237` / job `146965941333`; Docs run `47916003918` / job `146965942489`.
- Completed task: `JE-FW-PELTIER-SOFTSTART-EMI-MITIGATION-001`. Do not reopen it or create a duplicate for the same source/CI work.
- Owner-only next action: compile manually in ArduinoDroid using Arduino-ESP32 Core 3.3.7, record BIN/source identity, and perform controlled touch A/B plus VBUS/Peltier-current waveform measurements when suitable hardware/instrumentation is available.
- No Firmware compile, BIN generation, OTA, flash, serial/GPIO or physical operation is performed by Diskusi or Code Full without the distinct owner operation path.
- Do not claim ghost-touch/EMI resolution from source/host/Flutter CI alone.

## Code Full implementation and CI closeout — 2026-12-08

- **Disposition:** FIX APPLIED / SOURCE VALIDATION VERIFIED. The V7.3 Firmware implementation and related regression/reference repairs are committed. This does not prove that the owner-reported physical ghost-touch symptom is resolved.
- **Current source:** `firmware/sketches/JEXFYZ-V7.3/JEXFYZ-V7.3.ino`, `FW_VERSION="V7.3"`, source blob `b891086129888ad79d7c510271dcca1c2c675187`. Exactly one active versioned `.ino` is tracked.
- **Firmware profile:** PWM remains 20 kHz / 8-bit. The OFF→ON envelope is 12,000 ms nominal, with at most one duty count per 47 ms. The helper uses wrap-safe unsigned elapsed-time comparison; a delayed loop adds only one count and schedules the next step from its actual execution time. This limits average commanded-duty slew only and is not current/VBUS feedback.
- **Implementation commits:** `5dbb5c29cccbd7d24f54ef562230e1d5db03b6c1` corrected the stale Touch-test path/version, current tracked-file inventory and current OTA/BLE pointers. `256c1c83d0f19635b1f6e2ad79e0a4f96f264a77` reconciled the remaining Firmware source fingerprints to the final sketch blob.
- **Source Validation:** SUCCESS — run `47916004237`, job `146965941333`, exact SHA `256c1c83d0f19635b1f6e2ad79e0a4f96f264a77`; Flutter 3.47.2 / Dart 3.13.2; dependencies PASS; formatter 63 files / 0 changed; analyzer 158 info, 0 warnings, 0 errors; Flutter tests 368/368 PASS.
- **Documentation Validation:** SUCCESS — run `47916003918`, job `146965942489`, exact identical SHA; Python tests 124/124 PASS, including the actual extracted-helper host C++ test; 149 tracked Markdown files checked without broken local links or heading fragments.
- **Release boundary:** Push-triggered Debug Build App run `47916003836` was SKIPPED. No Android package/APK, signing, Build App trigger, Release or publication was run. `BUILD_APP_TASK = NONE`.
- **Residual risk:** The code does not measure Peltier current or VBUS, lower PWM frequency, suppress switching-edge amplitude or guarantee elimination of conducted/common-mode/radiated EMI. The root cause and physical mitigation remain unverified.
- **Owner-only acceptance:** Compile manually in ArduinoDroid with Arduino-ESP32 Core 3.3.7 and record BIN/source identity. When device and instrumentation are available, compare touch behavior and VBUS/Peltier current waveforms under controlled OFF→ON soft-start conditions. Code Full did not compile Arduino Firmware, generate BIN, perform OTA/flash, operate the device or conduct physical testing.
