# Codex Agent Tooling & Anti-AI-Slop Integration

Last reviewed: 2026-11-29 (Asia/Jakarta). Status: owner-authorized WP-AGENT-1 plan; implementation is not yet complete.

## Authority and project boundary

- MASTER_PROMPT.md remains the sole operating and authorization authority. AGENTS.md is its concise agent entrypoint; this document is the Codex tooling map, not a replacement policy.
- Project identity, UI constraints and visual acceptance remain governed by PRODUCT_DESIGN_CONSTITUTION.md, DESIGN_NOTES.md and VISUAL_QUALITY_GATE.md.
- JE Cooler hardware/product work remains PAUSED — WAITING_FOR_HARDWARE. The owner authorized one narrow exception: WP-AGENT-1 for agent tooling and skills only.
- Installing a coding plugin does not grant permission to modify App runtime code, tests, dependencies, Firmware, BLE/P1, OTA, Firebase production, signing, APK/Release or devices.

## Codex plugins — pinned upstream sources

| Plugin | Upstream version | Pinned commit | License | Role |
|---|---:|---|---|---|
| Ponytail | 5.3.3 | ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10 | MIT | Minimal correct implementation, YAGNI, security-aware review and explicit skipped-check reporting |
| Elephant-Goldfish Model | 0.1.1 | 46933754e63c0424daa9c270d7e0734245d79560 | Apache-2.0 | Specification drafting, review with fresh context, implementation readiness and design/code drift review |
| Dart and Flutter (Flutter team) | 1.0.8 | ff6d472ee66dbed566c4500edee460c94fde0a02 | BSD-3-Clause | Official Flutter/Dart skills and Dart MCP server for Codex |

### Install in Codex CLI

Run the commands in the Codex environment that will work on this repository:

```bash
codex plugin marketplace add DietrichGebert/ponytail --ref ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10
codex plugin add ponytail@ponytail

codex plugin marketplace add google/elephant-goldfish-model --ref 46933754e63c0424daa9c270d7e0734245d79560
codex plugin add egm@egm

codex plugin marketplace add flutter/agent-plugins --ref ff6d472ee66dbed566c4500edee460c94fde0a02
codex plugin add dart-flutter@dart-flutter

codex plugin list --json
```

These are environment-level Codex installations; they do not add third-party plugin source code to this repository. Current Codex CLI documentation supports marketplace sources pinned with --ref. If the Codex CLI is unavailable, do not substitute an unpinned install: record BLOCKED / NOT RUN and leave the commands above as the exact owner-run setup.

### Plugin-specific verification

- **Ponytail:** after installation, inspect its two lifecycle hooks in Codex /hooks. Trust only hooks supplied by the pinned Ponytail package after confirming their source/path. Start a new Codex thread. Use Ponytail's review and audit skills for meaningful code changes; do not let “smallest diff” remove security, validation, error handling, accessibility, test coverage or hardware calibration.
- **EGM:** set the artifact directory to .dev/docs. Use brainstorm/draft/review for non-trivial features, architecture or cross-layer changes. A Goldfish review is independent only when Codex actually provides a fresh subagent context. If no fresh-context delegation is available, stop and label the independent review unavailable; never self-review and call it independent. Approved design specifications belong in docs/designs/; scratch drafts remain under ignored .dev/.
- **Dart and Flutter:** verify the plugin is listed and its Dart MCP server is available. The plugin installs skills and MCP; it does not replace project-specific rules. Do not accept generic responsive-layout or architecture recommendations without checking JE Cooler-specific contracts.

EGM is an open-source project hosted under the Google GitHub organization; its own plugin manifest states it is **not an officially supported Google product**.



## Adaptation source pins

| Reference | Upstream commit | Adapted source |
|---|---|---|
| Unslop | 620163eedb3529d9cd23a3994ed8d287d06f760d | skills/unslop/SKILL.md |
| ChunkyTofu Flutter Skills | 5db2b8ca817b0163deac5c5a09adda80dc62652c | skills/design-polish/SKILL.md and skills/android-emulator/SKILL.md |

## Project-owned skills

Canonical definitions live in .agents/skills/<name>/SKILL.md. GitHub Copilot mirrors live in .github/skills/<name>/SKILL.md; each pair must be byte-identical.

| Skill | Use |
|---|---|
| flutter-design-polish | Flutter anti-AI-slop audit and targeted design refinement; combines Unslop's audit-first principle with Flutter emulator-based design-polish practices, subordinated to JE Cooler design contracts |
| android-emulator-qa | Reproducible Android emulator inspection, accessibility-tree interaction, screenshot and log evidence |
| patrol-native-e2e | Conditional native Android E2E workflow for OS permissions, notification interactions and app lifecycle |
| flutter-golden-qa | Deterministic widget-level visual regression with built-in Flutter golden matchers or Alchemist when justified |

Load only the relevant skill for the task. These skills are instructions, not installed SDKs and not proof that an emulator, Patrol, Alchemist or local Flutter toolchain is available.

## JE Cooler-specific anti-slop and compatibility rules

1. Reuse the approved JE X FYZ identity and current Home reference. The intended character is **Quiet Luxury / Precision Instrument**, not a new theme or generic design template.
2. Preserve the 360-dp master canvas and approved DPI compensation formula on the surfaces where the design contract requires them. Preserve the 350-dp/420-dp behavior; do not replace it with generic phone/tablet breakpoints.
3. Reuse current ThemeData, shared widgets, semantic color roles, typography, icon family and assets. No new fonts, icon packages, design-system packages, random radii, one-off colors, glows, gradients, glass or ornamental cards without a documented product need and approval.
4. Do not create fake telemetry, placeholder device status, decorative activity, or UI states that conflict with Firmware/BLE truth. Command intent, P1 ACK and telemetry-confirmed physical output are separate states.
5. Preserve English/Indonesian localization, Light/Dark themes, accessibility semantics and established tap targets. Do not shrink legacy compact Connection targets.
6. Visual acceptance requires actual rendered App screenshots for the relevant source SHA and conditions. A generated mockup, widget test, build or source review is not an Android visual pass.
7. Any proposal that affects BLE/P1, persisted schemas, native Floating Monitor, Firmware, OTA, hardware or safety must stop and return to Diskusi for its own scope and authorization.

## Frameworks evaluated but not activated as dependencies

- **Patrol:** relevant for native Android permission and notification journeys. The project-owned skill documents the workflow, but no Patrol package/CLI is installed by WP-AGENT-1. Add it only in a later bounded dependency/test WP after checking the actual target toolchain and defining specific test cases.
- **Alchemist:** useful for stable widget golden matrices. The project-owned skill documents when it is justified, but no Alchemist dependency or golden baseline is added by WP-AGENT-1. Prefer built-in Flutter golden matchers when adequate.
- **Dart community skills:** do not bulk-install the separate dart-lang/skills catalogue; the official Dart/Flutter plugin and existing JE quality skills already cover the relevant unit-test, analyzer and package-conflict workflows. Add a distinct skill only for a demonstrated gap.
- **Original Unslop:** do not install a web-oriented copy as-is. Its audit-first design philosophy is adapted into flutter-design-polish with Flutter/JE Cooler constraints and attribution.

## WP-AGENT-1 implementation boundary

Only the paths listed in the active CHAT_TRANSFER.md checkpoint may change. No App runtime source, existing test, pubspec/pubspec.lock, Android Gradle, Firmware, BIN, BLE/P1, OTA, Firebase, Build App/Validation workflow, signing, release or device behavior is part of this integration. Existing Documentation Validation is the applicable repository gate.
