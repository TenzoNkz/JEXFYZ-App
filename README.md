# JE X FYZ / JE Cooler

Flutter Android companion App and ESP32-C3 Firmware source for the JE X FYZ thermoelectric cooler.

> **Current interaction:** [00_WORK_STATUS.md](00_WORK_STATUS.md). Current product and release truth: [PROJECT_STATE.md](PROJECT_STATE.md).

## Three dedicated project subchats

Use each starter in `CHAT_TRANSFER_PROMPTS.md` to open its own independent JE X FYZ subchat. Do not switch between these workspaces inside one conversation. Each starter loads live files through [REPOSITORY_LOAD_MANIFEST.md](REPOSITORY_LOAD_MANIFEST.md); prompts do not duplicate mutable project facts or source text.

| Command | Use |
|---|---|
| Discuss, research and maintain ordinary files and non-App/non-Firmware code | `Diskusi!` |
| Implement approved Flutter App and/or Firmware `.ino` source from `CODE_WORK_PACKAGE` | `Eksekusi Code Full!` |
| Build/QC the App and perform explicitly allowlisted App-only repairs from `BUILD_APP_TASK` | `Eksekusi Build App!` |

Copy one command as a standalone message:

~~~text
Diskusi!
~~~

~~~text
Eksekusi Code Full!
~~~

~~~text
Eksekusi Build App!
~~~

Diskusi may change in-scope ordinary files but not App/Firmware implementation source or App-owned implementation/verification code. Code Full implements approved App and Firmware `.ino` source from CODE_WORK_PACKAGE. Only after successful exact-SHA Code Full closeout is BUILD_APP_TASK issued for App build/QC. Build App repairs only fixable App build/verification failures within its explicit repair allowlist. Firmware is manually compiled by the owner with ArduinoDroid; ChatGPT does not claim that operation.

## Shared Brain

This repository participates in the Tenzo Shared Brain. Read [BRAIN_MEMORY.md](BRAIN_MEMORY.md) for the pinned global revision, common bug/tool registries and adoption rules. The local repository remains authoritative for JE-specific App, Firmware, BLE/P1, OTA and product evidence.

The three dedicated subchats each have a matching starter in [CHAT_TRANSFER_PROMPTS.md](CHAT_TRANSFER_PROMPTS.md). Brain's two-mode Parent workflow does not apply to JE. Each executor reads only its corresponding `CODE_WORK_PACKAGE` or `BUILD_APP_TASK`; both slots are currently NONE.

## Start here

1. [MASTER_PROMPT.md](MASTER_PROMPT.md) — the single operating, authorization and safety authority.
2. [CHAT_TRANSFER.md](CHAT_TRANSFER.md) — the bounded active continuation checkpoint.
3. [HANDOVER.md](HANDOVER.md) — the immediate next action.
4. [MEMORY_INDEX.md](MEMORY_INDEX.md) — canonical document map and retention policy.
5. [REPOSITORY_UPGRADE_PLAN.md](REPOSITORY_UPGRADE_PLAN.md) — complete tracked-file inventory and review register.
6. [CHAT_TRANSFER_PROMPTS.md](CHAT_TRANSFER_PROMPTS.md) — three separate stable starters.\n7. [REPOSITORY_LOAD_MANIFEST.md](REPOSITORY_LOAD_MANIFEST.md) — canonical recursive folder map for loading each subchat's context.
7. [SKILLS_INDEX.md](SKILLS_INDEX.md) — project skill catalogue and capability boundaries.
9. [AGENTS.md](AGENTS.md) and [CHAT_RULES.md](CHAT_RULES.md) — compatibility entrypoints.

## Shared Brain

[Brain-Memory](BRAIN_MEMORY.md) is the global source for reusable engineering rules, shared bugs, tools/plugins, standards and cross-project findings. This repository remains authoritative for JE-specific App, Firmware, BLE/P1, OTA, product design and release evidence. Each durable cross-project finding is stored globally with a link to this local source of truth.

Private chat transcripts are not synchronized. Each JE subchat reloads the live Brain and JE repository, then uses its own matching task slot where applicable. Durable decisions and evidence are committed to the appropriate canonical owner file.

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

## Documentation validation scope

| Check | What it covers | What it does not prove |
|---|---|---|
| Repository checker tests | Behavior of the Markdown reference checker | App or Firmware behavior |
| Markdown link validation | Local file targets and heading fragments across tracked Markdown | Runtime rendering or visual acceptance |
| Hosted CI result | Terminal result for the exact commit SHA shown by GitHub Actions | Build, release, signing or hardware validation |

For the current run, inspect the exact commit and terminal job result rather than relying on a badge alone.

## Current status

See [PROJECT_STATE.md](PROJECT_STATE.md) for current App, package, validation and device-evidence state. See [FIRMWARE_NOTES.md](FIRMWARE_NOTES.md) and [OTA_PROTECTION.md](OTA_PROTECTION.md) for Firmware and OTA safety context.


## Conversation prompt budget

Each of the three project subchats is limited operationally to 10 user messages. The first message pasting its starter is 1/10; assistant replies display the counter. At 8/10 the assistant warns, at 9/10 it prepares a Transfer Prompt, and at 10/10 it closes and hands off. The three lane counters are independent; see MASTER_PROMPT.md for the full protocol.
