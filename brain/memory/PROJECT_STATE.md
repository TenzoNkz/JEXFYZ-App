# JE X FYZ — Current Project State

Last reconciled: 2026-12-08 (Asia/Jakarta). Authority: JE Master Policy / DEC-BRAIN-024 / DEC-JE-025.

## Current execution

- **Active owner-approved workflow:** Diskusi! → Eksekusi Code Full! → Eksekusi Build App!, three separate conversations with independent owner-message counters.
- **Current process work package:** `JE-AUTONOMOUS-ONE-PROMPT-EXECUTION-001` — COMPLETED. Its DEC-JE-025 one-prompt rules remain the governing execution contract for the three separate JE lanes; this historical process package is not reopened.
- **Current execution package:** `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002` is READY for Code Full. It addresses the recurring undersized Home Voltage bolt with a measured rendered-pixel occupancy target while preserving the 26 dp glyph and 38 dp tile. DEC-JE-025 one-prompt execution applies; Code Full must continue all exact-scope fixes and same-SHA validation until success or a concrete blocker.
- **Current Code Full scope:** only `app/lib/jex_animated_icon.dart`, `app/test/jex_animated_icon_test.dart`, the dark/light Home icon goldens, and the two operational checkpoint/status files are authorized for this recurrence. The active packet in `brain/operations/CHAT_TRANSFER.md` is authoritative for the exact path list and acceptance criteria.
- **Previous Build App task:** `JE-APP-HOME-ICON-QUALITY-RELEASE-001` is COMPLETED; its verified Release and assets remain immutable history. The active `BUILD_APP_TASK` slot is `NONE`. Code Full must create a new linked Build App task only after this new package passes exact-SHA Docs + Source Validation; do not reopen the completed task.
- **Build App completion contract:** for a future newly linked DEC-BRAIN-024 task, one initial Build App command owns the guarded signed workflow, evidence-backed repairs inside the fixed `APP_REPAIR_DOMAIN_V2` (including the signed workflow itself), exact-SHA Source Validation and fresh owner-authored issue attempts until `jexfyz-latest` plus both downloaded assets pass integrity checks or a genuine external/owner/protected blocker remains. Do not use the completed historical task for this recurrence.
- **Protected App/security posture:** preserve App identity/version, signer/certificate identity and all release guards; BLE App identity authorization remains NOT IMPLEMENTED; OTA certificate verification/Secure Boot/eFuse/anti-rollback remain unresolved or unverified. Do not conflate Source Validation or Release with device/security acceptance.
- **Firmware V7.3:** sole active sketch is `firmware/sketches/JEXFYZ-V7.3/JEXFYZ-V7.3.ino`. PWM remains 20 kHz / 8-bit; the nominal 12-second ramp limits average commanded-duty slew to at most one count per 47 ms and does not measure current/VBUS. Physical touch A/B, waveform, ArduinoDroid compile and BIN identity remain owner-side and NOT VERIFIED.
- **Product validation limits:** whole-App Android/OEM/native Floating Monitor visual acceptance remains VISUAL NOT VERIFIED. Real BLE/cooler, electrical/thermal, Firmware and physical bench validation remain WAITING_OWNER / NOT TESTED.
- **Historical tasks:** Firmware V7.3 source/CI closeout, `JE-APP-HOME-ICON-QUALITY-001` source closeout and `JE-APP-HOME-ICON-QUALITY-RELEASE-001` signed Release remain immutable completed evidence. Issues #52–#62 remain consumed; never reopen or reuse them.
- **Project boundary:** LOGOS S10 is a separate project and remains unaffected by JE work.

## Product and safety disposition

- Preserve JE Cooler identity, approved assets, Android permissions/exported components, existing data/preferences/SQLite schemas, localization, BLE/P1, one session owner, telemetry truth, notification IDs/channels, Floating Monitor contracts and Firmware safe-output/thermal/timing behavior.
- BLE bonding plus `SYNC_READY` does not establish official App identity; trusted enrollment/backend and Firmware-pinned challenge/signature controls remain a separate cross-layer security task.
- OTA remains protected/frozen. No Firmware, OTA, hardware, device, serial, GPIO, flashing, energized loads or physical operations are included in this policy package.
- No Build App issue, Android packaging, signing, Release publication, Firebase production credential change, dependency/lockfile/toolchain update or product/security behavior change is authorized by this process package.


## Latest owner request — recurring Home Voltage glyph scale — 2026-12-08

- The latest owner screenshot still shows an undersized Voltage bolt. The device is disconnected and the displayed value is `--`; voltage telemetry/selection is not the reported defect.
- The prior path correction raised normalized horizontal width to 0.64 and passed 372 Flutter tests plus same-SHA Docs/Source validation; the signed Release and both downloaded assets were verified. The new screenshot indicates that visual acceptance was not achieved, while the installed package hash remains unknown.
- Current Code Work Package `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002` targets >=0.76 compact rendered horizontal occupancy at unchanged 26 dp / 38 dp. Build App slot remains NONE pending the new Code Full closeout.
