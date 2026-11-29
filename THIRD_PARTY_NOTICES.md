# Third-Party Tooling Notices

This file records the upstream tools and source material used by the JE X FYZ agent-tooling integration. External plugins remain installed from their upstream repositories; the project does not claim ownership or official endorsement.

## Installed Codex plugin sources

- **Ponytail** — Dietrich Gebert, MIT. Source: https://github.com/DietrichGebert/ponytail. The plugin is installed from the pinned upstream commit recorded in CODEX_AGENT_TOOLING.md; no Ponytail plugin source is vendored here.
- **Elephant-Goldfish Model** — Google GitHub organization, Apache-2.0. Source: https://github.com/google/elephant-goldfish-model. The project is not an officially supported Google product, as stated by its plugin manifest. No plugin runtime is vendored here.
- **Dart and Flutter Agent Plugins** — The Flutter Authors, BSD-3-Clause. Source: https://github.com/flutter/agent-plugins. The official plugin is installed from the pinned upstream commit recorded in CODEX_AGENT_TOOLING.md; no upstream runtime is vendored here.

## Adapted skill references

- **Unslop** — Created by Damir Sokolovsky (@heydamir), CC BY 4.0. Source: https://github.com/heydamir/unslop (reviewed commit 620163eedb3529d9cd23a3994ed8d287d06f760d). The project-owned flutter-design-polish skill adapts the audit-first, product-specific design review workflow for Flutter and JE Cooler. It does not copy the original web-oriented scripts, images or reference assets. Changes: framework scope, wording, design authority, safety constraints, screenshot evidence and acceptance rules are specific to JE X FYZ. License: https://creativecommons.org/licenses/by/4.0/.
- **Chunky Tofu Studios Flutter Skills** — Chunky Tofu Studios, MIT. Source: https://github.com/ChunkyTofuStudios/flutter-skills (reviewed commit 5db2b8ca817b0163deac5c5a09adda80dc62652c). The project-owned flutter-design-polish and android-emulator-qa skills adapt selected Flutter design-review and emulator-QA workflow ideas. No upstream emulator scripts or visual assets are copied. Copyright notice: Copyright (c) 2026 Chunky Tofu Studios. License: https://github.com/ChunkyTofuStudios/flutter-skills/blob/main/LICENSE.

## Evaluated frameworks (not vendored or installed by WP-AGENT-1)

- **Patrol** — LeanCode, Flutter native E2E testing: https://github.com/leancodepl/patrol.
- **Alchemist** — Betterment, Flutter golden testing: https://github.com/Betterment/alchemist.
- **Dart Agent Skills** — Dart team: https://github.com/dart-lang/skills. Evaluated for overlap; not bulk-installed separately.

No upstream logo, screenshot, image, script, binary, or package source is copied into this repository by the proposed scope.
