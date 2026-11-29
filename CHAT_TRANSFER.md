<!-- ACTIVE_CHECKPOINT_START -->

## Active checkpoint — WP-AGENT-1 READY — CODEX AGENT TOOLING & ANTI-AI-SLOP — 2026-11-29

### Owner-authorized scoped exception

- The owner explicitly authorized applying the selected agent repositories and Flutter anti-AI-slop skills to JE X FYZ, and instructed Diskusi to prepare the work through Code readiness.
- This authorizes exactly one bounded Code WP: WP-AGENT-1, limited to Codex plugins, project-owned Agent Skills, attribution and associated documentation/index updates.
- Hardware/product work remains **PAUSED — WAITING_FOR_HARDWARE**. This exception does not resume physical testing, BLE/P1, Firmware/BIN, thermal/electrical work, OTA, Firebase production, Build App, signing, APK/Release, flashing or device operations.
- After WP-AGENT-1 completes, the hardware hold remains. Any further work requires a separate Diskusi decision and fresh owner command.

### Shared workspace and baseline

- Diskusi remains the planning/decision authority. The repository on main is the shared project memory; chat transcripts are not shared.
- Eksekusi Code consumes exactly one package marked READY_FOR_EXECUTION_COMMAND after the owner sends @Thinking Eksekusi Code! No WP ID or extra explanation is required.
- This checkpoint contains exactly one ready Code WP: WP-AGENT-1. BUILD_APP_TASK remains NONE.
- Canonical repository: TenzoNkz/JEXFYZ-App, branch main.
- Verified pre-handoff baseline: HEAD/tree 406a824bc4f0f394a85d14b4b1f7135126994070; recursive tree 189 entries (142 blobs, 47 tree nodes), truncated=false.
- Existing App rework WP0–WP10 and WP-REPO-1 are complete. Latest recorded package remains Build App #174 on immutable source c1408fff0fae10bf6b98237c4485c2c5fb77c368.
- The repository already has 12 canonical skills and 12 Copilot mirrors. PRODUCT_DESIGN_CONSTITUTION.md and VISUAL_QUALITY_GATE.md already govern anti-AI-slop and visual evidence; additions must extend, not duplicate or weaken those rules.
- Physical cooler BLE, commands, telemetry, Firmware interaction, thermal/electrical behavior and OTA remain DEFERRED / NOT TESTED.

### Code work package — WP-AGENT-1 — Codex Agent Tooling & Anti-AI-Slop Integration

**Status: READY_FOR_EXECUTION_COMMAND.**

**Objective:** add pinned engineering plugins to the Codex environment and four project-owned Flutter skills with exact Copilot mirrors, attribution and documentation. No App runtime or dependency changes.

**Allowed repository paths:**
- CODEX_AGENT_TOOLING.md — pinned Codex plugin sources, install/verification, tool boundaries and framework decisions.
- THIRD_PARTY_NOTICES.md — source, author, license and adaptation attribution.
- .agents/skills/flutter-design-polish/SKILL.md and .github/skills/flutter-design-polish/SKILL.md — Flutter anti-AI-slop design audit and polish.
- .agents/skills/android-emulator-qa/SKILL.md and .github/skills/android-emulator-qa/SKILL.md — emulator interaction, accessibility, screenshot and log evidence.
- .agents/skills/patrol-native-e2e/SKILL.md and .github/skills/patrol-native-e2e/SKILL.md — conditional Patrol/native Android E2E workflow; no package installation.
- .agents/skills/flutter-golden-qa/SKILL.md and .github/skills/flutter-golden-qa/SKILL.md — deterministic golden test workflow; no Alchemist package or baseline generation.
- SKILLS_INDEX.md, AGENTS.md, README.md, MEMORY_INDEX.md, .gitignore, PROJECT_STATE.md, HANDOVER.md, 00_WORK_STATUS.md, CHAT_TRANSFER.md and CHANGELOG.md — update only for this integration and its verified handoff.

**Pinned Codex plugin sources:**
1. Ponytail 5.3.3 — DietrichGebert/ponytail, commit ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10, MIT.
2. Elephant-Goldfish Model 0.1.1 — google/elephant-goldfish-model, commit 46933754e63c0424daa9c270d7e0734245d79560, Apache-2.0.
3. Dart and Flutter 1.0.8 — flutter/agent-plugins, commit ff6d472ee66dbed566c4500edee460c94fde0a02, BSD-3-Clause.

Use the exact pinned install commands in CODEX_AGENT_TOOLING.md. If Codex CLI is unavailable, record plugin installation as BLOCKED / NOT RUN and do not substitute floating main installs. Inspect Ponytail hooks before trusting them. EGM review is independent only if an actual fresh subagent context is available.

**Acceptance criteria:**
1. Exactly four new canonical skill files and four Copilot mirrors exist; each canonical/mirror pair is byte-identical. Validate frontmatter and descriptions.
2. SKILLS_INDEX reports 16 skills (12 existing + 4 new); README, AGENTS and MEMORY_INDEX references/counts agree.
3. flutter-design-polish follows the existing JE Cooler Constitution, Home reference, Quiet Luxury / Precision Instrument direction, 360-dp/DPI contract, 350/420-dp behavior, localization, telemetry truth and real-screenshot gate. Do not apply generic Unslop rules over project contracts.
4. android-emulator-qa verifies that the actual Flutter/Android/ADB/emulator toolchain exists and records reproducible screenshot evidence. Never claim unobserved emulator or device results.
5. Patrol and Alchemist remain conditional workflows. No pubspec.yaml, pubspec.lock, Gradle, Android config, test source, emulator setup, Patrol install, Alchemist install or golden baseline change.
6. Codex plugins use the exact pinned upstream commits. Verify installed plugin list and Dart MCP capability if CLI/environment is available; otherwise state exact blocker without claiming install success.
7. EGM drafts use .dev/docs and .dev/ is ignored. Approved specifications alone may be committed under docs/designs/. Do not claim fresh-context review without a fresh subagent.
8. Attribution includes Unslop (Damir Sokolovsky, CC BY 4.0), ChunkyTofu Flutter Skills (MIT), Ponytail (MIT), EGM (Apache-2.0), and Flutter Agent Plugins (BSD-3-Clause). Do not copy upstream images, binaries or unrelated scripts.
9. Run the existing Markdown checker and its unit tests; verify the full live Markdown scan and Documentation Validation GitHub Action on the exact final commit SHA. The 19/19 tests and 54-file scan are historical evidence only; re-verify current counts after new documents. Record unavailable checks as BLOCKED / NOT RUN.
10. Review the full diff, paths, links and license notices; verify recursive tree truncated=false; commit/read back all allowed paths and update the checkpoint/state.
11. Stop after this WP. Do not create a Build App task or a subsequent Code WP.

**Exclusions and invariants:**
- No App production source, existing test source, dependency manifests/lockfiles, Android Gradle/native runtime, app version identity or package/release configuration.
- No new UI features, visual redesign execution or product behavior change; this WP adds reusable agent instructions only.
- No Firmware source/BIN, BLE/P1 protocol/session/identity/commands, telemetry semantics, NTC/thermal/power/Peltier safety, OTA, Firebase production, secrets, signing, APK, Build App, Validation Only workflow modification, Release/tag, flashing, physical device operation or real cooler connection.
- MASTER_PROMPT.md, PRODUCT_DESIGN_CONSTITUTION.md, VISUAL_QUALITY_GATE.md and current safety contracts remain authoritative. Stop and report if an external skill conflicts.

### Queue state

- CODE_WP: WP-AGENT-1 — READY_FOR_EXECUTION_COMMAND.
- BUILD_APP_TASK: NONE — NO BUILD REQUEST READY.
- Overall hardware/product workstream remains PAUSED — WAITING_FOR_HARDWARE; the only active exception is this one Agent Tooling WP.

<!-- ACTIVE_CHECKPOINT_END -->

