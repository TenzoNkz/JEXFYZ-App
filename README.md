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

## One owner-facing workflow — DEC-JE-026

JE uses one project conversation for discussion, implementation, validation, signed build/release and follow-up. The owner makes one request; the assistant handles task scope and internal records, source/tests, workflow diagnosis, automated validation and delivery.

The single Validation Only workflow runs Flutter, repository/task-slot and Markdown checks together. A successful validation event automatically starts the existing guarded signed Release only when the active task handoff is deliberately recorded. No separate executor chat, owner-created issue or copied SHA is required. Git/Actions provenance remains an internal integrity control.

The existing release guards, signing identity, source archive parity, BLE/P1, OTA, Firmware, security and physical-safety limits remain binding. CI does not prove hardware or OEM behavior.


The Parent Brain package is the single authorization for its enumerated multi-repository paths; do not request duplicate local approval. Task-scoped writes, product invariants and separate high-impact gates remain mandatory.

Read `AGENTS.md`, then the load manifest, Master Policy and active checkpoint before starting. The Debug APK workflow is non-publishing and separate from the existing production signing/release workflow. Product, OTA, Firmware and physical-safety limits remain binding.
