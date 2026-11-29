# JE X FYZ / JE Cooler — Skills & Capability Index

Last reconciled: 2026-11-29 (Asia/Jakarta). The operating authority remains [MASTER_PROMPT.md](MASTER_PROMPT.md). This file is a discovery map, not a permission grant or live inventory of connected accounts.

## Skill locations and loading

- Canonical skill definitions: `.agents/skills/<skill-name>/SKILL.md`.
- Synchronized GitHub Copilot compatibility mirrors: `.github/skills/<skill-name>/SKILL.md`.
- Keep each canonical/mirror pair byte-identical; edit the canonical copy first and verify the mirror after any skill update.
- Load only the one to three most relevant skills for a task. Complex cross-layer reviews may require more.
- ChatGPT must fetch and read repository skills explicitly; do not assume private repository skill folders are automatically installed in the native ChatGPT skill registry.
- Skills provide workflow guidance only. They do not grant permissions, connect accounts, install SDKs, run CI or authorize protected operations.

## Project skill catalogue

| Skill | Primary use | Canonical path |
|---|---|---|
| Repository forensics | Live repository boot, commit/diff analysis, dependency and reference mapping | `.agents/skills/repository-forensics/SKILL.md` |
| Code review | Correctness, regressions, safety, security and actionable patch review | `.agents/skills/code-review/SKILL.md` |
| Flutter App engineering | Flutter/Dart architecture, UI, state, navigation, localization and animation | `.agents/skills/flutter-app-engineering/SKILL.md` |
| Product design and visual quality | Product identity, design systems, accessibility and screenshot-based acceptance | `.agents/skills/product-design-and-visual-quality/SKILL.md` |
| Flutter quality and regression | Test design, widget/source-contract review, formatter, analyzer and suite strategy | `.agents/skills/flutter-quality-and-regression/SKILL.md` |
| BLE P1 protocol audit | GATT/session lifecycle, ACK versus telemetry, reconnect and race review | `.agents/skills/ble-p1-protocol-audit/SKILL.md` |
| ESP32-C3 Firmware safety | Cooperative timing, NTC, thermal safeguards, PWM and rail transitions | `.agents/skills/esp32c3-firmware-safety/SKILL.md` |
| OTA and release integrity | Protected OTA, guarded APK release, signing and artifact provenance | `.agents/skills/ota-and-release-integrity/SKILL.md` |
| GitHub Actions triage | Runner/job/log triage, concurrency, permissions and workflow security | `.agents/skills/github-actions-triage/SKILL.md` |
| Hardware power/thermal analysis | Power delivery, buck converters, Peltier, MOSFET PWM and thermal derating | `.agents/skills/hardware-power-thermal-analysis/SKILL.md` |
| Technical research and second opinion | Official documentation, datasheets, standards and Gemini handoff | `.agents/skills/technical-research-and-second-opinion/SKILL.md` |
| Documentation and memory governance | Markdown classification, source-of-truth, link and checkpoint/ledger hygiene | `.agents/skills/documentation-memory-governance/SKILL.md` |

## WP-AGENT-1 approved skill additions — pending Code

These four skills are approved and fully specified in the active checkpoint, but their canonical files and Copilot mirrors are not yet present. Only Eksekusi Code may create them under WP-AGENT-1.

| Skill | Primary use | Planned canonical path |
|---|---|---|
| Flutter design polish | Flutter-specific anti-AI-slop audit and targeted visual refinement | `.agents/skills/flutter-design-polish/SKILL.md` |
| Android emulator QA | Real emulator inspection, accessibility-tree interaction, screenshot and log evidence | `.agents/skills/android-emulator-qa/SKILL.md` |
| Patrol native E2E | Conditional Android-native permission, notification and lifecycle E2E testing | `.agents/skills/patrol-native-e2e/SKILL.md` |
| Flutter golden QA | Deterministic widget-level visual regression and golden-baseline governance | `.agents/skills/flutter-golden-qa/SKILL.md` |

## Codex plugin integrations

Pinned Codex plugin sources and environment setup are defined in [CODEX_AGENT_TOOLING.md](CODEX_AGENT_TOOLING.md): Ponytail 5.3.3, Elephant-Goldfish Model 0.1.1, and the official Dart/Flutter plugin 1.0.8. These are environment-level plugins; they do not grant project permissions. Unslop is adapted into the Flutter-specific project skill rather than installed as a web-oriented skill. Patrol and Alchemist workflows are documented but their packages are not installed.

## Canonical product-design references

| Reference | Authority / purpose |
|---|---|
| [PRODUCT_DESIGN_CONSTITUTION.md](PRODUCT_DESIGN_CONSTITUTION.md) | Cross-screen intent, JE Cooler identity, anti-AI-slop principles and design-system governance |
| [VISUAL_QUALITY_GATE.md](VISUAL_QUALITY_GATE.md) | Review sequence, viewport/state matrix, screenshot evidence and acceptance outcomes |
| [DESIGN_NOTES.md](DESIGN_NOTES.md) | Owner-approved screen-specific visual contracts |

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

Use the risk-adaptive engineering and evidence loop in [MASTER_PROMPT.md](MASTER_PROMPT.md), Section 11. Do not fork it here.

## Skill maintenance policy

- Add a skill only for a distinct, repeatable workflow; do not add generic persona prompts or duplicate the Master Prompt.
- Keep descriptions concise and trigger-oriented. Store product invariants in their canonical subject notes.
- Keep `.agents/skills/` and `.github/skills/` mirrors byte-identical and verify exact file content after updates.
- Update MASTER_PROMPT.md, README.md and MEMORY_INDEX.md when the skill catalogue or loading conventions materially change.
