# JE X FYZ — Current Project State

Last reconciled: 2026-12-09 (Asia/Jakarta). Authority: JE Master Policy / DEC-JE-026; preserve DEC-BRAIN-024 signed-release authorization and APP_REPAIR_DOMAIN_V2 controls.

## Current owner workflow

- **Owner interaction:** one JE conversation. Discussion, implementation, validation, build, release and repair are internal stages, not separate chat lanes.
- **Current process refactor:** unify Flutter, repository/task-slot and Markdown checks into one Validation Only workflow; automatically start the existing guarded signed Release when a successful validation event contains an active task handoff. No owner issue or pasted SHA.
- **Current Voltage task:** `JE-APP-HOME-VOLTAGE-INNER-ENERGY-005` remains the internal package. The five-path Voltage source/test/golden changes are already present on main; Source Validation run `48130336975` / job `147704494302` passed on source SHA `23d269cabdec3318b3ddf49bc4669a3a232c8359`. The new unified validation gate must pass before the task is closed or a linked signed-release task is activated.
- **Build App internal task slot:** NONE until the current approved App task is accepted. After a task is deliberately linked in checkpoint/status, a successful unified Validation Only workflow automatically starts the signed pipeline. Do not create manual owner trigger issues.
- **Previous Voltage peer-size/recertification work:** source raster parity was validated at 20×21 dp against a 20.5×20 dp peer median; 374/374 Flutter tests and paired exact-SHA validations passed on source SHA `f457549fcd4285b61c7317d1f6aae324d7aef8a3`.
- **Latest signed App Release:** issue #65 / Build App run `48082947610` completed successfully. Existing `jexfyz-latest` Release ID `403010611` targets source SHA `1cc6bad74bc72f44734c874c0f62c67848adfd93`; one signed APK and matching source archive were downloaded and verified. Issue #64 / run `48066582226` remains immutable blocked history.
- **Visual evidence boundary:** connected Android/OEM Voltage animation and installed-package lineage remain NOT VERIFIED.
- **Firmware V7.3:** sole active sketch and existing timing/security contracts remain unchanged. ArduinoDroid compile, BIN identity, OTA, BLE hardware and physical acceptance remain OWNER-MANUAL / NOT VERIFIED.
- **Project boundary:** LOGOS S10 is a separate project and remains unaffected.

## Internal provenance and safety

Exact source/tree/Actions run/job identifiers remain necessary to verify source identity and release integrity, but the assistant and GitHub Actions resolve them automatically. The owner must not be asked to find or reconcile them.

Preserve App identity/version, signer/certificate, Android permissions, persisted data, localization, BLE/P1, protected OTA, Firmware safe-output/thermal/timing, approved assets and release gates. No secret/private signing material, device/serial/GPIO access, flashing, OTA execution, actuators, energized loads or physical tests are authorized by this process refactor.

CI does not prove ArduinoDroid compilation, Firmware BIN identity, Android/OEM visual acceptance, BLE/OTA hardware runtime or physical safety. Record each independently.
