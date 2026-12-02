# Third-Party Tooling Notices

This file records the upstream plugins and reference material used by the JE X FYZ agent-tooling integration. Plugin source remains in upstream repositories; project-owned skills are adaptations and are not represented as upstream-authored packages.

## Pinned Codex plugin sources — installation not verified

- **Ponytail 5.3.3** — Dietrich Gebert, MIT. Source: https://github.com/DietrichGebert/ponytail. Reviewed pinned commit: ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10. The plugin was not installed in this execution runtime because Codex CLI is unavailable.
- **Elephant-Goldfish Model 0.1.1** — Google GitHub organization, Apache-2.0. Source: https://github.com/google/elephant-goldfish-model. Reviewed pinned commit: 46933754e63c0424daa9c270d7e0734245d79560. Its manifest states that it is not an officially supported Google product. No plugin runtime is vendored or installed here.
- **Dart and Flutter Agent Plugins 1.0.8** — Flutter Authors / Google LLC, BSD-3-Clause. Source: https://github.com/flutter/agent-plugins. Reviewed pinned commit: ff6d472ee66dbed566c4500edee460c94fde0a02. The plugin was not installed in this execution runtime; Dart MCP availability was not verified.

## Adapted skill references

- **Unslop** — Created by Damir Sokolovsky (@heydamir), CC BY 4.0. Source: https://github.com/heydamir/unslop; reviewed commit 620163eedb3529d9cd23a3994ed8d287d06f760d. The project-owned flutter-design-polish skill adapts its audit-first design review principles for Flutter and JE Cooler. It does not copy the original web-oriented scripts, images or reference assets. The adaptation changes framework scope, authority, safety constraints, localization, screenshot evidence and acceptance rules. License: https://creativecommons.org/licenses/by/4.0/.
- **Chunky Tofu Studios Flutter Skills** — Chunky Tofu Studios, MIT. Source: https://github.com/ChunkyTofuStudios/flutter-skills; reviewed commit 5db2b8ca817b0163deac5c5a09adda80dc62652c. The project-owned flutter-design-polish and android-emulator-qa skills adapt selected Flutter design-review and Android emulator-QA workflow ideas. No upstream emulator scripts or visual assets are copied. Copyright notice: Copyright (c) 2026 Chunky Tofu Studios. License: https://github.com/ChunkyTofuStudios/flutter-skills/blob/5db2b8ca817b0163deac5c5a09adda80dc62652c/LICENSE.

## Evaluated frameworks — not installed or vendored by WP-AGENT-1

- **Patrol** — LeanCode, Flutter native E2E testing: https://github.com/leancodepl/patrol.
- **Alchemist** — Betterment, Flutter golden testing: https://github.com/Betterment/alchemist.
- **Dart Agent Skills** — Dart team: https://github.com/dart-lang/skills. Evaluated for overlap; not bulk-installed separately.

No upstream logo, screenshot, image, script, binary, package source or unrelated asset is copied into this repository by WP-AGENT-1.
