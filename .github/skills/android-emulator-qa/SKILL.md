---
name: android-emulator-qa
description: Inspect and QA the JE X FYZ Flutter Android App on an Android emulator using real screenshots, accessibility hierarchy, adb interaction, logs, and reproducible device configuration.
---

# Android Emulator QA — JE X FYZ

## Objective
Provide reproducible evidence of actual Android App rendering and interaction. This skill does not replace Flutter unit/widget tests, hosted CI, physical-device testing or hardware acceptance.

## Preflight
1. Confirm the exact repository root, current source SHA and active authorized work package.
2. Check whether Flutter, Dart, adb, Android SDK and emulator binaries actually exist. Inspect connected devices and available AVDs before attempting to boot anything.
3. Record tool versions, AVD/device identity, Android API level, resolution, density and foreground package.
4. If a required tool or emulator is absent, report BLOCKED / NOT RUN. Do not claim emulator validation.
5. Do not install SDKs, change the Android toolchain, create AVDs or alter project configuration without an explicitly scoped task.

## QA workflow
1. Launch only the authorized debug/test target; do not use the guarded release workflow.
2. Confirm the expected application package is foregrounded and inspect logs for startup, rendering and platform errors.
3. Capture actual screenshots and record source SHA, screen/state, resolution, density, locale, theme, text scale and Android version.
4. Inspect the accessibility hierarchy before coordinate-based interaction. Prefer labeled nodes and stable semantics; record when a control is not exposed accessibly.
5. Exercise only the authorized navigation and UI flows. Capture screenshots after meaningful state transitions, not only the initial frame.
6. Check overflow, clipping, keyboard/inset handling, text wrapping, system bars, touch targets, focus/semantics and Light/Dark or EN/ID differences as applicable.
7. Compare against PRODUCT_DESIGN_CONSTITUTION.md, DESIGN_NOTES.md and VISUAL_QUALITY_GATE.md. Keep visual disposition separate from test/build/device status.
8. Stop the emulator and test process cleanly when the task requires it; preserve relevant logs and screenshot paths as evidence.

## JE Cooler restrictions
- The 360-dp canvas and approved DPI compensation are intentional project contracts on designated screens. Do not replace them with generic emulator breakpoints.
- Emulator screenshots prove only the tested emulator/source/configuration. They do not prove OEM/device-wide behavior.
- An emulator cannot verify physical Peltier, MOSFET, fan, sensor, thermal, power-rail or cooler behavior.
- Do not attempt real cooler BLE control, OTA, Firmware flashing, Firebase production, signing or Release operations through this skill.
- Never infer physical state from a mocked service, emulator event or command ACK.

## Evidence record
Record command/tool used, exact SHA, emulator/device configuration, screen/state, screenshot path, logs, interaction result, checks not run, limitations and the applicable visual outcome. Use DEVICE VERIFIED only for an actual physical Android device; emulator evidence must be labeled EMULATOR VERIFIED or SCREENSHOT REVIEWED, not DEVICE VERIFIED.
