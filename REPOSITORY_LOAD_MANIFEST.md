# Repository Load Manifest — JE X FYZ

This is the canonical dynamic path map for loading current JE source and records. Transfer prompts point here rather than copying project details, source excerpts or mutable task state.

## Mandatory load for every subchat
- Fetch live main HEAD and the full recursive Git tree. Require truncated=false.
- Read complete current versions of: 00_WORK_STATUS.md, BRAIN_MEMORY.md, MASTER_PROMPT.md, CHAT_RULES.md, CHAT_TRANSFER.md (active checkpoint only), MEMORY_INDEX.md, PROJECT_STATE.md, HANDOVER.md, README.md, AGENTS.md and SKILLS_INDEX.md.
- Read all active root-level Markdown records relevant to the task. Follow links to canonical subject documents; do not assume a summary replaces the source.
- Load relevant canonical skills recursively from .agents/skills/**. Load the corresponding .github/skills/** mirror when validating mirror parity or working in a Copilot context. Load applicable workflow files from .github/workflows/**.
- Load complete current source folders recursively when they own or call the active task. Do not load archive/** by default; use it only for explicit historical/forensic questions.

## Diskusi! — research and ordinary-file maintenance
- Load active root-level policy, status, handover, design, App, Firmware, BLE/P1, OTA, tooling and repository-governance Markdown files relevant to the discussion.
- For App planning/source review, inspect lib/**, assets/**, android/** and the relevant test/** paths read-only.
- For Firmware planning/source review, inspect firmware/** and the relevant test/** paths read-only.
- For repository-wide notes, workflow, tooling, inventory or documentation work, load the relevant root Markdown files, scripts/**, .github/workflows/** and the corresponding skills.
- Diskusi may modify any in-scope ordinary repository file or non-App/non-Firmware code, but never App or Firmware implementation source.

## Eksekusi Code Full! — Code/Firmware implementation
- Load firmware/** recursively, including source, headers, board/build contracts and Firmware-specific test/contracts.
- Load scripts/**, relevant non-App test/** paths, repository tool/config files and any source callers or shared interfaces connected to the task.
- Load only the Flutter/App interface files needed to preserve compatibility; App implementation source and App-specific tests/configuration remain outside this lane.
- Load the applicable ESP32-C3 safety, BLE/P1, thermal, OTA and code-review skills from .agents/skills/**.

## Eksekusi Build App! — Flutter App implementation
- Load lib/**, assets/**, android/**, pubspec.yaml, pubspec.lock, analysis_options.yaml and all relevant App test/** paths recursively.
- Load relevant design/product contracts, BLE/P1 and OTA references, App build/QC workflow files and the applicable Flutter engineering/design/QA skills.
- Load Firmware interface/protocol documents and source only to verify an App-facing contract; Firmware implementation remains outside this lane.
- Load complete callers, tests, fixtures and configuration for every changed App behavior.

## Shared rules
- The path patterns above are recursive folder scopes, not frozen file lists. New or changed source files under a mapped folder are included automatically.
- When a folder is renamed, moved or added outside current scopes, update this manifest and the repository navigation; do not rewrite the transfer prompts with copied technical content.
- The active task allowlist controls what may be changed. Loading a folder does not authorize editing it.
- Before writing, re-fetch live main and every target blob SHA. After writing, inspect the full diff, verify the tree and read back exact content.
