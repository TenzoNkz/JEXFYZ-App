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

## Eksekusi Code Full! — App/Firmware implementation
- Load lib/**, relevant App-owned test/** paths, assets/** and App-facing configuration connected to CODE_WORK_PACKAGE.
- Load firmware/** recursively, including the single .ino sketch, board/build contract and Firmware-specific test/contracts. The primary sketch and file basename must match.
- Load scripts/**, repository tool/config files, callers, shared interfaces and all product/safety contracts connected to the package.
- Load applicable Flutter engineering, ESP32-C3, BLE/P1, thermal, OTA and code-review skills from .agents/skills/**.
- Implement only the exact CODE_WORK_PACKAGE allowlist. Firmware output remains one .ino file for owner-manual ArduinoDroid compilation.

## Eksekusi Build App! — Flutter App build and bounded repair
- Load the complete Flutter project from lib/**, assets/**, android/**, pubspec.yaml, pubspec.lock, analysis_options.yaml and all relevant App test/** paths recursively.
- Load the active BUILD_APP_TASK, its exact source SHA, permitted App repair paths, artifact acceptance, App build/QC workflow files and relevant design/product/BLE/P1/OTA contracts.
- Load formatter/analyzer/test/build tools and Flutter engineering/design/QA skills needed for the requested checks.
- Load Firmware interface/protocol records read-only only when necessary for an App-facing contract. Firmware source and Firmware implementation remain outside this lane.
- Build App may edit only the App paths explicitly listed as repair-allowed in BUILD_APP_TASK; it does not implement new features or change Firmware.

## Shared rules
- The path patterns above are recursive folder scopes, not frozen file lists. New or changed source files under a mapped folder are included automatically.
- When a folder is renamed, moved or added outside current scopes, update this manifest and the repository navigation; do not rewrite the transfer prompts with copied technical content.
- The active task allowlist controls what may be changed. Loading a folder does not authorize editing it.
- Before writing, re-fetch live main and every target blob SHA. After writing, inspect the full diff, verify the tree and read back exact content.
