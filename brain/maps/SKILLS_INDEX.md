# JE X FYZ / JE Cooler — Skills & Capability Index

Last reconciled: 2026-11-29 (Asia/Jakarta). The operating authority remains [MASTER_PROMPT.md](../policy/MASTER_POLICY.md). This file is a discovery map, not a permission grant or live inventory of connected accounts.

## Skill locations and loading

- Canonical skill definitions: .agents/skills/<skill-name>/SKILL.md.
- Synchronized GitHub Copilot compatibility mirrors: .github/skills/<skill-name>/SKILL.md.
- Every canonical/mirror pair must be byte-identical. Edit the canonical copy first and verify the mirror.
- Load only the one to three most relevant skills for a task; complex cross-layer reviews may require more.
- ChatGPT must fetch and read repository skills explicitly. Do not assume private repository skills are automatically installed in the native ChatGPT skill registry.
- Skills provide workflow guidance only. They do not grant permissions, connect accounts, install SDKs, run CI or authorize protected operations.

## Project skill catalogue — 16 workflows

| Skill | Primary use | Canonical path |
|---|---|---|
| Repository forensics | Live repository boot, commit/diff analysis, dependency and reference mapping | .agents/skills/repository-forensics/SKILL.md |
| Code review | Correctness, regressions, safety, security and actionable patch review | .agents/skills/code-review/SKILL.md |
| Flutter App engineering | Flutter/Dart architecture, UI, state, navigation, localization and animation | .agents/skills/flutter-app-engineering/SKILL.md |
| Product design and visual quality | Product identity, design systems, accessibility and screenshot-based acceptance | .agents/skills/product-design-and-visual-quality/SKILL.md |
| Flutter quality and regression | Test design, widget/source-contract review, formatter, analyzer and suite strategy | .agents/skills/flutter-quality-and-regression/SKILL.md |
| BLE P1 protocol audit | GATT/session lifecycle, ACK versus telemetry, reconnect and race review | .agents/skills/ble-p1-protocol-audit/SKILL.md |
| ESP32-C3 Firmware safety | Cooperative timing, NTC, thermal safeguards, PWM and rail transitions | .agents/skills/esp32c3-firmware-safety/SKILL.md |
| OTA and release integrity | Protected OTA, guarded APK release, signing and artifact provenance | .agents/skills/ota-and-release-integrity/SKILL.md |
| GitHub Actions triage | Runner/job/log triage, concurrency, permissions and workflow security | .agents/skills/github-actions-triage/SKILL.md |
| Hardware power/thermal analysis | Power delivery, buck converters, Peltier, MOSFET PWM and thermal derating | .agents/skills/hardware-power-thermal-analysis/SKILL.md |
| Technical research and second opinion | Official documentation, datasheets, standards and Gemini handoff | .agents/skills/technical-research-and-second-opinion/SKILL.md |
| Documentation and memory governance | Markdown classification, source-of-truth, link and checkpoint/ledger hygiene | .agents/skills/documentation-memory-governance/SKILL.md |
| Flutter design polish | Flutter anti-AI-slop audit and targeted JE Cooler visual refinement | .agents/skills/flutter-design-polish/SKILL.md |
| Android emulator QA | Toolchain admission, emulator interaction, accessibility, screenshots and Logcat evidence | .agents/skills/android-emulator-qa/SKILL.md |
| Patrol native E2E | Conditional Android permission, notification, intent and lifecycle E2E workflow | .agents/skills/patrol-native-e2e/SKILL.md |
| Flutter golden QA | Deterministic widget golden strategy, baseline governance and image-diff review | .agents/skills/flutter-golden-qa/SKILL.md |

The four WP-AGENT-1 additions each have a matching .github/skills/ mirror; current mirror equality is checked from Git blob identities during repository validation.

## Codex plugin integrations

Pinned sources, exact CLI commands and limitations are in [CODEX_AGENT_TOOLING.md](../../docs/engineering/CODEX_AGENT_TOOLING.md). The pins are Ponytail 5.3.3, Elephant-Goldfish Model 0.1.1 and the official Dart/Flutter plugin 1.0.8. **Installation is not verified:** the current execution runtime has no Codex CLI, Flutter, Dart or ADB. Do not infer that repository documentation installed plugins in a Codex environment.

Unslop is adapted into the Flutter-specific project skill rather than installed as a web-oriented workflow. Patrol and Alchemist remain conditional and no package has been added.

## Canonical product-design references

| Reference | Authority / purpose |
|---|---|
| [PRODUCT_DESIGN_CONSTITUTION.md](../../docs/design/PRODUCT_DESIGN_CONSTITUTION.md) | Cross-screen intent, JE Cooler identity, anti-AI-slop principles and design-system governance |
| [VISUAL_QUALITY_GATE.md](../../docs/validation/VISUAL_QUALITY_GATE.md) | Review sequence, viewport/state matrix, screenshot evidence and acceptance outcomes |
| [DESIGN_NOTES.md](../../docs/design/DESIGN_NOTES.md) | Owner-approved screen-specific visual contracts |

For non-trivial UI changes, combine the product-design skill with Flutter engineering and the relevant test skill. Do not duplicate the full design rules in individual skills.

## Capability matrix — project-chat tool families

| Capability | Use | Boundary |
|---|---|---|
| GitHub repository tools | Inspect trees, files, blobs, commits, branches, issues, PRs and reviews; create authorized commits | Access depends on the live connected token and repository permissions; re-check before writes |
| GitHub Actions | Inspect workflow runs, jobs, steps, logs and artifacts | Reruns/builds are side effects and require the correct workspace authorization |
| Web and Context7 research | Verify current official documentation, APIs, standards and vendor datasheets | Prefer primary sources; cite evidence and check version/platform applicability |
| Python and container tools | Static audits, parsing, calculations, data analysis and file generation | Inspect actual installed commands before claiming local toolchain validation |
| Image and visual tools | Inspect supplied images and generate/edit requested visual assets | Generated images are not editable source assets or Android rendering evidence |
| Product discovery | Search current purchasable products and listings | General web discovery is not account access to a specific marketplace |
| Plugins and app integrations | Discover relevant external integrations | Connection and permission grants require the owner's action |
| Automations | Set up explicitly authorized reminders and monitoring | Requires user approval; it does not silently execute repository work |
| Gemini second opinion | Prepare a self-contained prompt and review the returned answer | No direct Gemini or repository access is assumed |

## Tool and account availability

Tool availability, account connections, repository permissions and installed binaries are environment-specific and may change. Inspect the live tool catalogue, connection state and execution environment at the time of use; this static document must not be treated as proof that a connector or SDK is currently available.

## High-rigor work pattern

Use the risk-adaptive engineering and evidence loop in MASTER_PROMPT.md, Section 11. Do not fork it here.

## Skill maintenance policy

- Add a skill only for a distinct, repeatable workflow; do not add generic persona prompts or duplicate the Master Prompt.
- Keep descriptions concise and trigger-oriented. Store product invariants in their canonical subject notes.
- Keep .agents/skills/ and .github/skills/ mirrors byte-identical and verify exact file content after updates.
- Update MASTER_PROMPT.md, README.md and MEMORY_INDEX.md when the skill catalogue or loading conventions materially change.

## Parent Child-lane and Flutter framework adoption — 2026-11-30

- Adopted Parent policy: `ee115ead17d82d928a803ee32ff543fdce00ab13` (see `BRAIN_MEMORY.md`).
- `Eksekusi Code Full!` owns ESP32-C3 Firmware and explicitly assigned repository Code/tooling through `CODE_WORK_PACKAGE`; `Eksekusi Build App!` owns Flutter App source/tests/assets/Android configuration/dependencies and authorized build/QC through `BUILD_APP_TASK`.
- The three standalone starter first lines are exactly `Diskusi!`, `Eksekusi Code Full!` and `Eksekusi Build App!`; no `@Thinking` prefix. The legacy task names `CODE_EXECUTION_TASK` and `APP_EXECUTION_TASK` are retired.
- Flutter is the required default for Android/mobile companion Apps. JE already uses Flutter. Existing Flutter-specific skills remain JE-local and preserve BLE/P1, UI, localization, persisted-schema, OTA and release contracts; do not transfer them as product-specific instructions to another Child.
- Parent updates do not install Codex plugins or any Flutter test/QA tool. Existing NOT INSTALLED / NOT RUN states remain in force.
