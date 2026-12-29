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

JE uses three separate owner-facing conversations: Diskusi!, Eksekusi Code Full! and Eksekusi Build App!. Each has its own starter, role boundary and independent role-specific counter under DEC-BRAIN-032: `Diskusi!` 10 owner messages, `Eksekusi Code Full!` and `Eksekusi Build App!` 5.

- Diskusi plans and prepares complete READY tasks; it does not implement App/Firmware source or App-owned tests.
- Code Full implements exactly one READY CODE_WORK_PACKAGE, tests and autonomously repairs in-scope source failures.
- Build App consumes the linked READY BUILD_APP_TASK for Flutter/Android validation, Debug APK/QC and artifact verification; repairs require exact task scope and evidence.
- Every ordinary request is compiled internally against the active role and the canonical Parent Master Prompt Standard: https://github.com/TenzoNkz/Brain-Memory/blob/b5aa9cf2408fe07f9c8557e818c8761a66bf2b2b/brain/operations/MASTER_PROMPT_STANDARD.md. The prompt compiler adds no authority and does not silently switch conversations.
- Brain-Memory Parent has two chats (`Diskusi!`, `Eksekusi!`); this JE Child retains three local chats (`Diskusi!`, `Eksekusi Code Full!`, `Eksekusi Build App!`). Parent packages remain the single authorization for exact enumerated cross-repository paths. JE product, BLE/P1, OTA, Firmware, security, signing, Release and physical-safety controls remain binding.

Read AGENTS.md, then the live load manifest, Master Policy and active checkpoint before starting.


## Historical DEC-JE-026 execution contract — superseded for future owner routing

DEC-JE-026 previously described one owner-facing conversation and the Perbaiki! starter. That language remains immutable context for the completed one-conversation delivery automation. It is not the current ChatGPT workspace topology after Parent DEC-BRAIN-026 / DEC-BRAIN-027 adoption.

The historical signed-delivery guarantees remain: APP_REPAIR_DOMAIN_V2 is a frozen, fail-closed repair domain; the owner never creates manual issues or copies SHA identifiers; fixable App-delivery failures are not handed back to another chat. These release, source-validation, signer, ancestry, asset-integrity, and security gates remain effective even though the current owner routing is now three independent Child workspaces.

The owner does not need to create manual GitHub issues or paste SHA/tree/blob/run/job IDs. The assistant resolves Git and Actions provenance internally. Routine, evidenced failures inside an active task's exact scope are not handed back to Diskusi; protected release/security and physical blockers remain separate.
