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

## Role boundaries

- Diskusi! may modify repository files except `app/**` and `firmware/**`.
- Eksekusi Code Full! has full repository read/write for the approved task.
- Eksekusi Build App! is strictly repository read-only and performs checks/build/QC only. All file changes return to Code Full; no repair allowlist exists.

Read `AGENTS.md`, then `brain/maps/REPOSITORY_LOAD_MANIFEST.md`, `brain/policy/MASTER_POLICY.md` and `brain/operations/CHAT_TRANSFER.md` before starting work. Product, OTA, firmware and physical-safety limits remain binding.
