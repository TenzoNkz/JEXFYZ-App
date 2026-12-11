# JE X FYZ

JE X FYZ is the Flutter companion application and ESP32-C3 firmware repository.

## Canonical repository map

- `app/` — complete Flutter project (`pubspec.yaml`, `lib/`, `test/`, `assets/`, `android/`).
- `firmware/sketches/JEXFYZ-V7.2/` — canonical Arduino sketch location.
- `brain/` — policy, operating model, status, handover and durable project memory.
- `docs/` — product, architecture, design, interface, safety and validation specifications.
- `evidence/` — source-SHA-linked reports and regression evidence.
- `hardware/` — verified component and interface records.
- `.agents/skills/` — canonical skills; matching `.github/skills/` files are byte-identical mirrors.
- `scripts/` and `tests/` — repository validation and maintainer tooling.

## Three Child execution workspaces — DEC-BRAIN-026 / DEC-BRAIN-027

JE uses three separate owner-facing conversations: Diskusi!, Eksekusi Code Full! and Eksekusi Build App!. Each has its own starter, role boundary and independent 10-owner-message counter.

- Diskusi plans and prepares complete READY tasks; it does not implement App/Firmware source or App-owned tests.
- Code Full implements exactly one READY CODE_WORK_PACKAGE, tests and autonomously repairs in-scope source failures.
- Build App consumes the linked READY BUILD_APP_TASK for Flutter/Android validation, Debug APK/QC and artifact verification; repairs require exact task scope and evidence.
- Every ordinary request is compiled internally against the active role and the canonical Parent Master Prompt Standard: https://github.com/TenzoNkz/Brain-Memory/blob/b5aa9cf2408fe07f9c8557e818c8761a66bf2b2b/brain/operations/MASTER_PROMPT_STANDARD.md. The prompt compiler adds no authority and does not silently switch conversations.
- Parent Brain packages remain the single authorization for exact enumerated cross-repository paths. JE product, BLE/P1, OTA, Firmware, security, signing, Release and physical-safety controls remain binding.

Read AGENTS.md, then the live load manifest, Master Policy and active checkpoint before starting.
