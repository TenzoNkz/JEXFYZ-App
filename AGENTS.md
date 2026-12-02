# JE X FYZ — Agent Entry

Load the complete recursive tree from live `main`. Read `brain/maps/REPOSITORY_LOAD_MANIFEST.md`, then `brain/policy/MASTER_POLICY.md`, `brain/policy/OPERATING_MODEL.md`, `brain/policy/CHAT_RULES.md`, `brain/operations/00_WORK_STATUS.md`, `brain/operations/CHAT_TRANSFER.md`, `brain/operations/CHAT_TRANSFER_PROMPTS.md`, `brain/memory/MEMORY_INDEX.md`, `brain/memory/PROJECT_STATE.md`, `brain/memory/HANDOVER.md`, `brain/integration/PARENT_BRAIN.md` and `brain/maps/SKILLS_INDEX.md`.

## Three dedicated conversations

- Diskusi! — repository-wide discussion and maintenance, except `app/**` and `firmware/**`.
- Eksekusi Code Full! — full repository read/write for the approved `CODE_WORK_PACKAGE`, including App, Firmware, tests, configs, workflows, scripts and docs.
- Eksekusi Build App! — repository read-only; run dependency, formatter check, analyzer, test, Android build/QC and artifact/checksum commands only. Never modify, format-in-place or commit files. Return defects to Code Full.

The task sequence is `CODE_WORK_PACKAGE` → Code Full closeout at exact SHA → dependent `BUILD_APP_TASK` → Build App read-only verification. Preserve JE product, BLE/P1, OTA, release, firmware and physical-safety invariants. Never claim device, flashing or manual firmware compile without owner evidence.
