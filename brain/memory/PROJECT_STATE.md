# JE X FYZ — Current Project State

Last reconciled: 2026-12-08 (Asia/Jakarta). Authority: JE Master Policy / DEC-BRAIN-024 / DEC-JE-025.

## Current execution

- **Active owner-approved workflow:** Diskusi! → Eksekusi Code Full! → Eksekusi Build App!, three separate conversations with independent owner-message counters.
- **Current process work package:** `JE-AUTONOMOUS-ONE-PROMPT-EXECUTION-001` implements DEC-JE-025. Each executor completes its entire authorized lane from one initial command, repairs failures inside the already granted scope, and continues required verification until acceptance or a concrete blocker. Code Full's exact-SHA source/documentation closeout and Build App's signed-release handoff remain distinct.
- **Current Code Full scope:** repository policy, Operating Model, Chat Rules, canonical starters, task templates, Build App notes, repository-owned contract tests and durable status/memory records. The active packet in `brain/operations/CHAT_TRANSFER.md` and `00_WORK_STATUS.md` is authoritative for live status, exact source SHA, tree and validation provenance.
- **Existing Build App task:** `JE-APP-HOME-ICON-QUALITY-RELEASE-001` remains the single linked signed-release task. Its live `READY_FOR_BUILD_COMMAND` state, `APP_REPAIR_DOMAIN_V2` activation, source/tree/run/job provenance and `REPAIR_BASE_SHA` are owned by the active packet. Do not create a duplicate task or trigger an issue from Code Full.
- **Build App completion contract:** one initial Build App command owns the existing guarded signed workflow, all evidence-backed repairs inside active V2 (including the signed workflow itself), exact-SHA Source Validation and fresh owner-authored issue attempts until `jexfyz-latest` plus both downloaded assets pass integrity checks or a genuine external/owner/protected blocker remains. No blind retries; finite historical task scopes and `WRITE_SCOPE=NONE` remain unchanged.
- **Protected App/security posture:** preserve App identity/version, signer/certificate identity and all release guards; BLE App identity authorization remains NOT IMPLEMENTED; OTA certificate verification/Secure Boot/eFuse/anti-rollback remain unresolved or unverified. Do not conflate Source Validation or Release with device/security acceptance.
- **Firmware V7.3:** sole active sketch is `firmware/sketches/JEXFYZ-V7.3/JEXFYZ-V7.3.ino`. PWM remains 20 kHz / 8-bit; the nominal 12-second ramp limits average commanded-duty slew to at most one count per 47 ms and does not measure current/VBUS. Physical touch A/B, waveform, ArduinoDroid compile and BIN identity remain owner-side and NOT VERIFIED.
- **Product validation limits:** whole-App Android/OEM/native Floating Monitor visual acceptance remains VISUAL NOT VERIFIED. Real BLE/cooler, electrical/thermal, Firmware and physical bench validation remain WAITING_OWNER / NOT TESTED.
- **Historical tasks:** Firmware V7.3 source/CI closeout and the prior signed Release remain historical completed evidence. Issues #52/#53/#54 and consumed later Build App issues remain immutable; never reopen or reuse them.
- **Project boundary:** LOGOS S10 is a separate project and remains unaffected by JE work.

## Product and safety disposition

- Preserve JE Cooler identity, approved assets, Android permissions/exported components, existing data/preferences/SQLite schemas, localization, BLE/P1, one session owner, telemetry truth, notification IDs/channels, Floating Monitor contracts and Firmware safe-output/thermal/timing behavior.
- BLE bonding plus `SYNC_READY` does not establish official App identity; trusted enrollment/backend and Firmware-pinned challenge/signature controls remain a separate cross-layer security task.
- OTA remains protected/frozen. No Firmware, OTA, hardware, device, serial, GPIO, flashing, energized loads or physical operations are included in this policy package.
- No Build App issue, Android packaging, signing, Release publication, Firebase production credential change, dependency/lockfile/toolchain update or product/security behavior change is authorized by this process package.
