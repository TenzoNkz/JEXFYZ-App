# JE X FYZ — Current Project State

Last reconciled: 2026-12-09 (Asia/Jakarta). Authority: JE Master Policy / DEC-JE-026; preserve DEC-BRAIN-024 signed-release authorization and APP_REPAIR_DOMAIN_V2 controls.

## Current owner workflow

- **Owner interaction:** three independent JE ChatGPT conversations under DEC-BRAIN-026/027 — `Diskusi!`, `Eksekusi Code Full!` and `Eksekusi Build App!`. Each has its own counter and role budget under DEC-BRAIN-032: Diskusi 10 owner messages; Code Full and Build App 5 with 4/5 WARNING and 5/5 LIMIT REACHED. The former DEC-JE-026 one-conversation route is historical and grants no current routing. Discussion, implementation, validation, build, release and repair remain distinct stages inside their own lanes.
- **Current process refactor:** unify Flutter, repository/task-slot and Markdown checks into one Validation Only workflow; automatically start the existing guarded signed Release when a successful validation event contains an active task handoff. No owner issue or pasted SHA.
- **Historical task reference:** `JE-APP-HOME-VOLTAGE-INNER-ENERGY-005` preceded the current Home icon-size request; its source changes remain part of the released App history.
- **Completed Home status-icon task:** `JE-APP-HOME-STATUS-ICON-SCALE-011` — all seven glyphs 30 dp in 42 dp frames; 45 dp icon column/row and 6 dp label gap preserved. Unified validation run/job `48333636349/148408578974` SUCCESS; signed Build App run `48335092405` and publisher SUCCESS.
- **Build App internal task slot:** NONE — `JE-APP-HOME-STATUS-ICON-SCALE-011-RELEASE-001` completed; signed GitHub Release and both assets verified. No Build App task remains active.
- **Previous Voltage peer-size/recertification work:** source raster parity was validated at 20×21 dp against a 20.5×20 dp peer median; 374/374 Flutter tests and paired exact-SHA validations passed on source SHA `f457549fcd4285b61c7317d1f6aae324d7aef8a3`.
- **Latest signed App Release:** `jexfyz-latest` Release ID `403010611` targets App source commit `49453d180c075e3c4005e088361ac6f18af69054`; Build App run `48335092405` completed. APK SHA-256 `d214716fdc9b452cfd5d22697e786be5309541bd0f557ae56d0f2f1f2cab8b65`; source ZIP SHA-256 `6bb4bade24eb202b1d39587a8f44cb525bc0343b6780c43d21484bb6ae82b9c0`; both assets re-downloaded and verified. Build commit is a metadata-only descendant of validated App source `870367bb9299aca0774433490df70a9519576b8d`; no App code changed after validation.
- **Visual evidence boundary:** Flutter Dark/Light goldens and signed package/source verification pass. Installed Android/OEM optical acceptance remains NOT VERIFIED pending a fresh owner-device screenshot.
- **Firmware V7.3:** sole active sketch and existing timing/security contracts remain unchanged. ArduinoDroid compile, BIN identity, OTA, BLE hardware and physical acceptance remain OWNER-MANUAL / NOT VERIFIED.
- **Project boundary:** LOGOS S10 is a separate project and remains unaffected.

## Internal provenance and safety

Exact source/tree/Actions run/job identifiers remain necessary to verify source identity and release integrity, but the assistant and GitHub Actions resolve them automatically. The owner must not be asked to find or reconcile them.

Preserve App identity/version, signer/certificate, Android permissions, persisted data, localization, BLE/P1, protected OTA, Firmware safe-output/thermal/timing, approved assets and release gates. No secret/private signing material, device/serial/GPIO access, flashing, OTA execution, actuators, energized loads or physical tests are authorized by this process refactor.

CI does not prove ArduinoDroid compilation, Firmware BIN identity, Android/OEM visual acceptance, BLE/OTA hardware runtime or physical safety. Record each independently.


## Parent Brain governance adoption — DEC-BRAIN-026 / DEC-BRAIN-027 — 2026-12-11

- Adopted Parent Master Prompt Standard revision b5aa9cf2408fe07f9c8557e818c8761a66bf2b2b.
- JE owner interaction is three independent Child conversations: Diskusi!, Eksekusi Code Full!, Eksekusi Build App!; the former DEC-JE-026 one-workspace route is superseded.
- Each conversation internally compiles ordinary owner requests into role-aware Master Prompts and remains bound to its own task slot, counter, exact allowlist and safety controls.
- Current legacy task slots are unchanged: Code Full COMPLETED (JE-APP-HOME-STATUS-ICON-SCALE-011); Build App NONE. This adoption does not modify Flutter App/Firmware source or trigger a build/release.
