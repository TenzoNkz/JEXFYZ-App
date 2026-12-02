# Codex Agent Tooling & Anti-AI-Slop Integration

Last reviewed: 2026-11-29 (Asia/Jakarta). WP-AGENT-1 repository content is implemented; environment-level plugin installation is BLOCKED / NOT RUN in the current execution runtime.

## Authority and project boundary

- MASTER_PROMPT.md remains the sole operating and authorization authority. AGENTS.md is its concise entrypoint; this document records Codex plugin pins, setup/verification and deferred framework decisions.
- Product identity and screen-specific visual contracts remain governed by PRODUCT_DESIGN_CONSTITUTION.md, DESIGN_NOTES.md and VISUAL_QUALITY_GATE.md.
- JE Cooler hardware/product work remains PAUSED — WAITING_FOR_HARDWARE. WP-AGENT-1 was one narrow exception for repository skill and agent-tooling documentation only.
- Plugins and skills are instructions/tools, not permission grants. Their installation does not authorize App runtime, test/dependency, Firmware, BLE/P1, OTA, Firebase production, signing, APK/Release, flashing or device work.

## Codex plugins — verified pinned upstream sources

The following names, versions, marketplace identifiers, manifest metadata and commit identities were checked against the upstream repositories at the listed immutable commits.

| Plugin | Manifest name | Version | Upstream commit | License | Capability |
|---|---|---:|---|---|---|
| Ponytail | ponytail | 5.3.3 | ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10 | MIT | Minimal-correct implementation guidance, YAGNI and review |
| Elephant-Goldfish Model | egm | 0.1.1 | 46933754e63c0424daa9c270d7e0734245d79560 | Apache-2.0 | Specification drafting and independent design review when a real isolated executor/subagent is available |
| Dart and Flutter | dart-flutter | 1.0.8 | ff6d472ee66dbed566c4500edee460c94fde0a02 | BSD-3-Clause | Flutter/Dart skills and Dart MCP server |

### Exact Codex CLI installation

Run these commands only in the target Codex CLI environment. Current Codex CLI plugin documentation supports pinning a marketplace source with --ref; the plugin identifiers below match each pinned .agents/plugins/marketplace.json and .codex-plugin/plugin.json.

    codex plugin marketplace add DietrichGebert/ponytail --ref ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10
    codex plugin add ponytail@ponytail

    codex plugin marketplace add google/elephant-goldfish-model --ref 46933754e63c0424daa9c270d7e0734245d79560
    codex plugin add egm@egm

    codex plugin marketplace add flutter/agent-plugins --ref ff6d472ee66dbed566c4500edee460c94fde0a02
    codex plugin add dart-flutter@dart-flutter

    codex plugin list --json

**Execution evidence:** codex, flutter, dart and adb are not installed in this runtime. The GitHub container cannot resolve github.com for a local checkout. No plugin was installed, no Codex plugin list was captured and no Dart MCP connection was verified. This is BLOCKED / NOT RUN, not an install failure or success. Do not replace the pinned refs with main, floating releases or a manual copy.

### Ponytail hook review — pinned source only

The pinned hooks/claude-codex-hooks.json declares three Codex hook events: SessionStart, SubagentStart and UserPromptSubmit. The first two provide session/subagent context; the prompt hook tracks mode commands. Static inspection of the referenced entrypoints found:

- ponytail-activate.js reads the session trigger, writes the mode flag under Codex PLUGIN_DATA, emits the active rules as additional context, and may launch ponytail-map.js through Node with a 3-second timeout (unless PONYTAIL_MAP=0).
- ponytail-subagent.js reads the mode flag and injects the rules into subagent context; optional agent-type matching is guarded by a bounded VM execution and timeout.
- ponytail-mode-tracker.js parses /ponytail mode prompts and updates/removes the state flag.

The reviewed entrypoints use local Node/file/process operations; the codebase map invokes git ls-files and scans source text with regexes. This is a limited static review of the hook configuration and those entrypoints, not a full security audit of every plugin file and not runtime verification. Before relying on the hooks in a real Codex environment, inspect the installed hook paths and effective configuration, confirm the trust prompt/permissions, and verify exactly what is executed. Do not assume hooks were enabled by this repository commit.

### EGM limitations

The pinned EGM manifest declares requires_local_executor: true; its documented independent review relies on isolated subagents. No local executor or fresh subagent context was available in this run. No independent EGM review was performed or claimed. If it is available later, use .dev/docs for drafts; only owner-approved specifications may be promoted under docs/designs/.

### Dart/Flutter MCP

The pinned Flutter plugin manifest declares the dart-mcp-server command as dart mcp-server with AGENT_PLUGIN=codex. Verify both the plugin list and the actual MCP server handshake in the target Codex environment. A plugin-list entry alone is not proof that Dart exists or that MCP started.

## Project-owned Flutter skills

Canonical skill definitions are under .agents/skills/<name>/SKILL.md. GitHub Copilot compatibility mirrors are under .github/skills/<name>/SKILL.md; each pair must remain byte-identical.

| Skill | Role |
|---|---|
| flutter-design-polish | Flutter anti-AI-slop audit and targeted JE Cooler visual refinement governed by product contracts |
| android-emulator-qa | Toolchain admission, emulator interaction, accessibility, screenshots and redacted log evidence |
| patrol-native-e2e | Conditional native Android permission, notification, intent and lifecycle E2E workflow |
| flutter-golden-qa | Deterministic widget golden strategy, baseline governance and image-diff review |

## JE Cooler design and safety guardrails

1. Preserve the owner's Quiet Luxury / Precision Instrument direction as a quality lens, not a new theme or template.
2. Preserve the approved Home reference, identity, assets, semantic theme roles and the designated 360-dp master canvas/DPI formula. Check 350-dp and 420-dp behavior where applicable; these are not universal responsive breakpoints.
3. Reuse current ThemeData, shared widgets, typography, icon family and assets. No new font, icon, component, design-system or animation dependency; no random colors/radii, glow, glass or ornamental cards without a separate approved need.
4. Preserve truthful device information: authoritative telemetry, unknown/disconnected state and command intent vs P1 ACK vs telemetry-confirmed physical output. Never fabricate readings, metrics or activity.
5. Preserve EN/ID, Light/Dark, accessibility semantics, meaningful contrast and touch targets. Do not shrink established 40–42-dp compact Connection controls; new/materially changed controls aim for 48 × 48 dp.
6. Visual acceptance requires actual rendered App screenshots at the relevant source SHA/configuration. A generated mockup, widget test, golden or build is not Android screenshot evidence.
7. Stop and return to Diskusi if a task crosses BLE/P1, persistence schema, native Floating Monitor rendering/lifecycle, Firmware safety, OTA, authentication, production backend, signing or physical-device boundaries.

## Frameworks evaluated — not installed

- **Patrol:** useful for real Android permission and notification journeys. Its workflow is documented in patrol-native-e2e; no package, CLI or Android configuration was added. Any adoption requires a separate WP and verified Flutter/Android compatibility.
- **Alchemist:** considered for golden matrices, but Flutter's built-in golden matchers remain the default. No package or baseline was added. Any adoption requires a separate compatibility/value decision.
- **Dart community skills:** not bulk-installed. The official pinned Dart/Flutter Codex plugin and existing JE quality skills cover current needs; create a separate skill only for a demonstrated gap.
- **Unslop:** original web-oriented scripts/assets were not copied. Its audit-first design principles were adapted into flutter-design-polish with JE Cooler-specific rules.

## WP-AGENT-1 execution boundary

This integration changes reusable agent instructions and related documentation only. It does not change App runtime source, existing tests, pubspec.yaml, pubspec.lock, Gradle, Android native code, workflows, Firmware, BIN, BLE/P1, OTA, Firebase production, credentials, signing, APK/Release or device behavior. The existing read-only Documentation Validation workflow is the applicable repository CI gate.
