# JE X FYZ — Current Project State

Last reconciled: 2026-12-09 (Asia/Jakarta). Authority: JE Master Policy / DEC-JE-026; preserve DEC-BRAIN-024 signed-release authorization and APP_REPAIR_DOMAIN_V2 controls.

## Current owner workflow

- **Owner interaction:** one JE conversation. Discussion, implementation, validation, build, release and repair are internal stages, not separate chat lanes.
- **Current process refactor:** unify Flutter, repository/task-slot and Markdown checks into one Validation Only workflow; automatically start the existing guarded signed Release when a successful validation event contains an active task handoff. No owner issue or pasted SHA.
- **Historical task reference:** `JE-APP-HOME-VOLTAGE-INNER-ENERGY-005` preceded the current Home icon-size request; its source changes remain part of the released App history.
- **Current Home status-icon task:** `JE-APP-HOME-STATUS-ICON-SCALE-011` is IN_PROGRESS. Approved target: 30 dp glyph in a 42 dp frame, 45 dp icon column/row and unchanged 6 dp text gap. Exact source/test/memory allowlist and acceptance are in `brain/operations/CHAT_TRANSFER.md`.
- **Build App internal task slot:** NONE until the current approved App task is accepted. After a task is deliberately linked in checkpoint/status, a successful unified Validation Only workflow automatically starts the signed pipeline. Do not create manual owner trigger issues.
- **Previous Voltage peer-size/recertification work:** source raster parity was validated at 20×21 dp against a 20.5×20 dp peer median; 374/374 Flutter tests and paired exact-SHA validations passed on source SHA `f457549fcd4285b61c7317d1f6aae324d7aef8a3`.
- **Latest signed App Release:** `jexfyz-latest` Release ID `403010611` targets source commit `e087de12e8e714434ad5f9df5a1094fec632dc04`; Build App run `48320913242` completed and both APK/source ZIP were re-downloaded and digest-verified. This is the previous package while the new icon-size task is validated.
- **Visual evidence boundary:** Flutter Dark/Light goldens verify source rendering; installed Android/OEM acceptance of the new signed package remains NOT VERIFIED until a fresh device screenshot is reviewed.
- **Firmware V7.3:** sole active sketch and existing timing/security contracts remain unchanged. ArduinoDroid compile, BIN identity, OTA, BLE hardware and physical acceptance remain OWNER-MANUAL / NOT VERIFIED.
- **Project boundary:** LOGOS S10 is a separate project and remains unaffected.

## Internal provenance and safety

Exact source/tree/Actions run/job identifiers remain necessary to verify source identity and release integrity, but the assistant and GitHub Actions resolve them automatically. The owner must not be asked to find or reconcile them.

Preserve App identity/version, signer/certificate, Android permissions, persisted data, localization, BLE/P1, protected OTA, Firmware safe-output/thermal/timing, approved assets and release gates. No secret/private signing material, device/serial/GPIO access, flashing, OTA execution, actuators, energized loads or physical tests are authorized by this process refactor.

CI does not prove ArduinoDroid compilation, Firmware BIN identity, Android/OEM visual acceptance, BLE/OTA hardware runtime or physical safety. Record each independently.
