---
name: flutter-golden-qa
description: Evaluate or implement deterministic Flutter golden tests for stable JE X FYZ widgets and visual states, using Flutter's built-in golden matchers or Alchemist only when justified.
---

# Flutter Golden QA — JE X FYZ

## Objective
Detect unintended visual regressions in stable, deterministic widgets. Golden tests complement (but never replace) actual Android screenshot review and VISUAL_QUALITY_GATE.md.

## Admission gate
1. Identify the exact widget/state and the visual defect or regression risk that warrants a baseline.
2. Check whether Flutter's built-in matchesGoldenFile is sufficient before considering Alchemist.
3. If Alchemist is proposed, verify its current release, license, Flutter/Dart compatibility, test runner behavior, golden-update process and CI support.
4. Do not add Alchemist or change pubspec/pubspec.lock without a separate approved dependency scope.
5. Do not generate or update goldens simply to make CI green. Each changed baseline requires visual inspection and a reason.

## Golden design
- Prefer focused component/state goldens over whole-App pixel snapshots.
- Pin viewport size, text scale, locale, theme and relevant state.
- Use deterministic fixtures. Mask or control clocks, telemetry, animations, random IDs and platform-dependent content.
- Cover meaningful combinations rather than an unbounded Cartesian matrix.
- Include accessibility-relevant text scaling and localization where the widget contract warrants them.
- Keep golden files named by widget and state, and record the renderer/toolchain used to produce them.
- Review the diff as an image. A golden file change is not automatically an approval.

## JE Cooler visual constraints
- Use existing 360-dp/DPI design contracts and approved state fixtures; do not substitute generic responsive layouts.
- Do not snapshot invented live telemetry or fake device activity as a product truth.
- Preserve EN/ID, Light/Dark, disconnected/unknown and accessibility behavior as appropriate.
- Keep the full App visual acceptance matrix in VISUAL_QUALITY_GATE.md; goldens cover only selected deterministic widgets.
- A golden match does not establish Android/OEM rendering, native Canvas/WindowManager behavior or hardware acceptance.

## Reporting
Record package/renderer versions, test command, source SHA, target widget/state, baseline change rationale, exact pass/fail result and any untested visual surfaces. If no deterministic baseline or renderer is available, report GOLDEN NOT CONFIGURED / NOT RUN.
