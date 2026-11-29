# JE X FYZ / JE Cooler

Flutter Android companion App and ESP32-C3 Firmware source for the JE X FYZ thermoelectric cooler.

> **Current interaction:** [00_WORK_STATUS.md](00_WORK_STATUS.md). Current product and release truth: [PROJECT_STATE.md](PROJECT_STATE.md).

## Shared Brain

This repository participates in the Tenzo Shared Brain. Read [BRAIN_MEMORY.md](BRAIN_MEMORY.md) for the pinned global revision, common bug/tool registries and adoption rules. The local repository remains authoritative for JE-specific App, Firmware, BLE/P1, OTA and product evidence.

The owner uses one continuing project conversation with exactly two modes: `Diskusi!` and `Eksekusi!`. See [CHAT_TRANSFER_PROMPTS.md](CHAT_TRANSFER_PROMPTS.md) for the single copy-ready starter.

## Start here

1. [MASTER_PROMPT.md](MASTER_PROMPT.md) — the single operating, authorization and safety authority.
2. [CHAT_TRANSFER.md](CHAT_TRANSFER.md) — the bounded active continuation checkpoint.
3. [HANDOVER.md](HANDOVER.md) — the immediate next action.
4. [MEMORY_INDEX.md](MEMORY_INDEX.md) — canonical document map and retention policy.
5. [REPOSITORY_UPGRADE_PLAN.md](REPOSITORY_UPGRADE_PLAN.md) — complete tracked-file inventory and review register.
6. [CHAT_TRANSFER_PROMPTS.md](CHAT_TRANSFER_PROMPTS.md) — the three dedicated workspace starter prompts.
7. [SKILLS_INDEX.md](SKILLS_INDEX.md) — project skill catalogue and capability boundaries.
8. [AGENTS.md](AGENTS.md) and [CHAT_RULES.md](CHAT_RULES.md) — compatibility entrypoints.

## Shared project brain

The full repository on `main` is the one persistent project memory shared by Diskusi, Eksekusi Code and Eksekusi Build App. Chat transcripts do not synchronize. All three chats load the same core records—`00_WORK_STATUS.md`, `MASTER_PROMPT.md`, the bounded checkpoint in `CHAT_TRANSFER.md`, `MEMORY_INDEX.md`, `PROJECT_STATE.md` and `HANDOVER.md`—then read relevant subject references. Every durable decision, task, result and blocker must be saved in its canonical file and verified before handoff. See [MEMORY_INDEX.md](MEMORY_INDEX.md) for file ownership and retention rules.

## Fast chat-load path

Follow the exact load and status lifecycle in [MASTER_PROMPT.md](MASTER_PROMPT.md). The active checkpoint is limited to the two markers in CHAT_TRANSFER.md; archived history is not routine chat context.

## Operating modes

The three dedicated workspaces are Diskusi, Eksekusi Code and Eksekusi Build App. Diskusi selects and records one bounded task in the active CHAT_TRANSFER.md checkpoint. The owner then sends only the matching short execution command; no task name or long prompt is repeated. Code consumes one task marked `READY_FOR_EXECUTION_COMMAND`; Build App consumes one separate task marked `READY_FOR_BUILD_COMMAND`. If no unique ready task exists, the execution chat stops and returns to Diskusi. Permissions remain defined by MASTER_PROMPT.md and the copy-ready starters in CHAT_TRANSFER_PROMPTS.md.

## Language policy

ChatGPT-facing conversation uses standard Bahasa Indonesia. Explanatory repository text uses English. The complete language contract is in MASTER_PROMPT.md.

## Reusable engineering skills

Sixteen project-owned workflows are catalogued in [SKILLS_INDEX.md](SKILLS_INDEX.md). Each canonical `.agents/skills/` definition has a byte-identical GitHub Copilot compatibility mirror under `.github/skills/`. The four Flutter-focused workflows cover design polish, Android emulator QA, conditional Patrol native E2E and deterministic golden QA.

## Codex agent tooling

See [CODEX_AGENT_TOOLING.md](CODEX_AGENT_TOOLING.md) for pinned Codex plugins, Flutter anti-AI-slop workflows, emulator QA, conditional Patrol/golden testing and toolchain verification. Third-party sources and licenses are recorded in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Product design and visual quality

- [PRODUCT_DESIGN_CONSTITUTION.md](PRODUCT_DESIGN_CONSTITUTION.md) — product identity and cross-screen design governance.
- [VISUAL_QUALITY_GATE.md](VISUAL_QUALITY_GATE.md) — screenshot-based review and acceptance.
- [DESIGN_NOTES.md](DESIGN_NOTES.md) — owner-approved screen-specific design contracts.

## Gemini second opinion

Gemini is an optional manual second opinion. The owner supplies a self-contained prompt and returns its response; the repository workflow does not assume direct Gemini access.

## Repository boundaries

The App and Firmware source repository is TenzoNkz/JEXFYZ-App. Preserve project boundaries, BLE/P1 ownership, safe-output rules, version identity and protected OTA contracts defined by MASTER_PROMPT.md and canonical subject references.

## Current status

See [PROJECT_STATE.md](PROJECT_STATE.md) for current App, package, validation and device-evidence state. See [FIRMWARE_NOTES.md](FIRMWARE_NOTES.md) and [OTA_PROTECTION.md](OTA_PROTECTION.md) for Firmware and OTA safety context.
