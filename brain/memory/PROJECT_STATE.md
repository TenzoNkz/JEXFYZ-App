# JE X FYZ — Current Project State

Last reconciled: 2026-12-08 (Asia/Jakarta). Authority: JE Master Policy / DEC-BRAIN-024 / DEC-JE-025.

## Current execution

- **Active owner-approved workflow:** Diskusi! → Eksekusi Code Full! → Eksekusi Build App!, three separate conversations with independent owner-message counters.
- **Current process work package:** `JE-AUTONOMOUS-ONE-PROMPT-EXECUTION-001` — COMPLETED. Its DEC-JE-025 one-prompt rules remain the governing execution contract for the three separate JE lanes; this historical process package is not reopened.
- **Current execution package:** `JE-APP-HOME-VOLTAGE-PEER-RECERTIFY-004` is READY for Code Full. The Voltage peer-size source correction is already completed and validated; this package revalidates complete current `main` after the previous Build App preflight failed on post-validation metadata ancestry. It adds a repository regression for the App peer-raster test and requires same-SHA Docs + Source Validation before a fresh signed Build App handoff.
- **Current Code Full scope:** `tests/repository/test_je_app_workflow_contract.py` (one peer-raster contract test), `brain/operations/CHAT_TRANSFER.md` and `brain/operations/00_WORK_STATUS.md` only. No production App code or Flutter golden changes; final post-validation descendants are restricted to the two task/status files.
- **Previous Build App task:** `JE-APP-HOME-VOLTAGE-PEER-SCALE-003-RELEASE-001` is BLOCKED at preflight, issue #64 / run `48066582226`; no build/sign/publish occurred. Preserve as immutable history and never reuse issue #64. Earlier successful issue #63 task `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002-RELEASE-001` remains completed. New linked task `JE-APP-HOME-VOLTAGE-PEER-RECERTIFY-004-RELEASE-001` is created only after current-main same-SHA Docs + Source Validation.
- **Build App completion contract:** for a future newly linked DEC-BRAIN-024 task, one initial Build App command owns the guarded signed workflow, evidence-backed repairs inside the fixed `APP_REPAIR_DOMAIN_V2` (including the signed workflow itself), exact-SHA Source Validation and fresh owner-authored issue attempts until `jexfyz-latest` plus both downloaded assets pass integrity checks or a genuine external/owner/protected blocker remains. Do not use the completed historical task for this recurrence.
- **Protected App/security posture:** preserve App identity/version, signer/certificate identity and all release guards; BLE App identity authorization remains NOT IMPLEMENTED; OTA certificate verification/Secure Boot/eFuse/anti-rollback remain unresolved or unverified. Do not conflate Source Validation or Release with device/security acceptance.
- **Firmware V7.3:** sole active sketch is `firmware/sketches/JEXFYZ-V7.3/JEXFYZ-V7.3.ino`. PWM remains 20 kHz / 8-bit; the nominal 12-second ramp limits average commanded-duty slew to at most one count per 47 ms and does not measure current/VBUS. Physical touch A/B, waveform, ArduinoDroid compile and BIN identity remain owner-side and NOT VERIFIED.
- **Product validation limits:** whole-App Android/OEM/native Floating Monitor visual acceptance remains VISUAL NOT VERIFIED. Real BLE/cooler, electrical/thermal, Firmware and physical bench validation remain WAITING_OWNER / NOT TESTED.
- **Historical tasks:** Firmware V7.3 closeout, `JE-APP-HOME-ICON-QUALITY-001`, `JE-APP-HOME-ICON-QUALITY-RELEASE-001`, `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002`, `JE-APP-HOME-VOLTAGE-PEER-SCALE-003` and successful issue #63 Release remain immutable completed evidence. Issue #64 remains consumed blocked history; never reopen or reuse.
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


## Latest owner request — Voltage peer-size parity — 2026-12-08

- The owner screenshot reported that Voltage looked smaller than neighbouring Home metrics after the prior 0.80 contour Release; installed APK hash remains unknown.
- Controlled peer-raster testing proved the baseline contour measured 22×24 dp vs peer median 20.5×20 dp. Corrected Voltage measures 20×21 dp, ratio 0.9756×1.0500, in dark and light with the 26 dp glyph and 38 dp tile unchanged.
- Source Validation `48055876251/147441127042` and Documentation Validation `48055876266/147441126869` both passed on exact SHA `e12daecae48de7c61d6e11bde968dc35f7558457`; tree `5a924563002cd211651e6596c7126de2a33d0b5a`. Code WP completed; linked Build App task `JE-APP-HOME-VOLTAGE-PEER-SCALE-003-RELEASE-001` is READY.


## Latest owner request — finish Voltage peer-size fix delivery — 2026-12-08

- Source-side peer-size correction is complete and validated: Voltage 20×21 dp vs six-peer median 20.5×20 dp in both themes; 26 dp glyph / 38 dp tile unchanged; 374 Flutter tests passed on `e12daecae48de7c61d6e11bde968dc35f7558457`.
- No new APK has been built because Build App issue #64 failed preflight before build. The exact blocker was an unapproved post-validation metadata descendant `brain/memory/CHANGELOG.md`; no APK/sign/publish action occurred.
- Current Code WP `JE-APP-HOME-VOLTAGE-PEER-RECERTIFY-004` revalidates current main with a repository regression for the peer-raster contract, then creates a new linked Build App task. Issue #64 is immutable history.
