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

## Shared execution lanes

- All three Child conversations have full-repository read access.
- **Diskusi!** owns decisions, discussion, approved task packets and durable memory/checkpoint/status writes. It does not implement or run builds.
- **Eksekusi Code Full!** implements its exact task-scoped repository work package.
- **Eksekusi Build App!** remains Child-local and runs its own Flutter/Android QC and artifact task. It may make minimum evidence-led repairs only within exact task `WRITE_OBJECTIVE`/`WRITE_SCOPE`; `WRITE_SCOPE=NONE` is run-only and a non-empty scope has a task-declared retry cap (default 3).

The Parent Brain package is the single authorization for its enumerated multi-repository paths; do not request duplicate local approval. Task-scoped writes, product invariants and separate high-impact gates remain mandatory.

Read `AGENTS.md`, then the load manifest, Master Policy and active checkpoint before starting. The Debug APK workflow is non-publishing and separate from the existing production signing/release workflow. Product, OTA, Firmware and physical-safety limits remain binding.
