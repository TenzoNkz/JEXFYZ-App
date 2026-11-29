---
name: flutter-design-polish
description: Audit, refine, and review JE X FYZ Flutter UI/UX for product-specific visual craft and anti-AI-slop quality. Use for visual polish, design critique, hierarchy, typography, spacing, colors, surfaces, icons, motion, or screen consistency.
---

# Flutter Design Polish — JE X FYZ

## Objective
Improve the real JE Cooler interface without replacing its identity. Produce a screen-specific design audit first, then make only the smallest approved visual correction. This workflow is a Flutter-focused adaptation of Unslop and ChunkyTofu design-polish practices; project design references always take precedence.

## Mandatory baseline
Before any non-trivial visual work, read:
- PRODUCT_DESIGN_CONSTITUTION.md
- VISUAL_QUALITY_GATE.md
- Relevant approved sections of DESIGN_NOTES.md
- .agents/skills/flutter-app-engineering/SKILL.md
- .agents/skills/product-design-and-visual-quality/SKILL.md

Inspect the live screen source, shared widgets, ThemeData, assets, localization and current screenshots. Treat the existing JE Cooler Home as the primary identity reference, but respect each screen's approved composition.

## Workflow
1. **Define the defect.** Describe the user-visible problem and its evidence. Separate objective issues (overflow, poor hierarchy, clipping, contrast, inconsistent spacing) from personal taste.
2. **Audit before editing.** List findings with exact screen/widget location and severity P0–P3. Check cards/surfaces, typography, colors, icons, text, hierarchy, spacing, motion, accessibility and state truth.
3. **Set the direction.** Use the approved “Quiet Luxury / Precision Instrument” character: precise, legible, calm, coherent, trustworthy and purposeful. Derive actual values from current project tokens and references; do not invent a new brand.
4. **Choose the smallest useful treatment.** If the screen is already sound, report NO MATERIAL SLOP and suggest at most a few measurable refinements. Do not change a good screen merely to make it different.
5. **Polish in coherent passes.** Fix geometry and spacing first; then hierarchy and typography; then semantic color and surfaces; then icons/copy; then imagery and motion. Finish each pass across the affected screen before starting another.
6. **Inspect the rendered result.** Use the real Flutter App/emulator where available. Compare screenshots under matched source SHA, viewport, density, locale, theme, text scale and state. Inspect clipping, baseline alignment, wrapping, optical icon balance, semantics and touch targets.
7. **Report separately.** Record source SHA, changed surfaces, exact observations, screenshot conditions, test evidence, unresolved findings and one visual outcome from VISUAL_QUALITY_GATE.md.

## JE Cooler anti-slop rules
Reject or revise:
- Generic Material/dashboard templates that ignore the approved JE Cooler identity.
- Repeated/nested cards, pills, badges, borders or separators without a distinct semantic purpose.
- Arbitrary gradient, glow, glass, blur, shadow, radius, type scale, spacing or color choices.
- Mixed icon families, decorative emoji, meaningless badges, all-caps micro-labels or verbose generic AI copy.
- Fake telemetry, simulated activity, stale values presented as live, or UI states that contradict BLE/Firmware truth.
- Decorative animation that does not communicate a real state or interaction.
- A broad redesign when the request is a narrow bug, alignment, sizing or wording correction.
- Reduced readability, accessibility semantics or touch targets to achieve visual density.

A technique is not prohibited solely because it is a gradient, card or animation. Keep it only when its product purpose, current design consistency and user benefit are demonstrated.

## Protected product contracts
- Preserve the approved JE X FYZ brand, assets, Home composition and screen-specific decisions.
- Preserve the 360-dp master canvas and the established DPI compensation formula wherever the design contract applies. Do not replace them with generic breakpoints or add another scale transform.
- Preserve existing 350-dp/420-dp behavior, safe areas, inherited Light/Dark themes and English/Indonesian localization.
- Do not shrink legacy 40–42 dp compact Connection targets; new/materially changed controls should target at least 48 × 48 dp unless a project-specific approved contract says otherwise.
- Firmware telemetry is authoritative. Command intent, protocol ACK and telemetry-confirmed physical state remain distinct. Unknown/disconnected values stay unknown.
- No visual edit may alter BLE/P1 ownership, safety gates, Firmware, OTA, persisted schemas or native overlay behavior outside its own explicitly authorized scope.

## Hard stops
- Do not add a font, icon pack, design-system package, animation library or other dependency for visual polish without a demonstrated need and dependency approval.
- Do not invent new design tokens or modify shared ThemeData for a single-screen preference. Inspect consumers and existing tokens first.
- Do not generate a mockup or image and present it as actual Android rendering evidence.
- If the owner-approved reference and current source conflict, record the conflict; do not silently choose an aesthetic direction.
- In Diskusi, remain read-only. Implementation belongs only to the exact Code WP authorized in CHAT_TRANSFER.md.

## Acceptance labels
Use the visual outcomes exactly as defined in VISUAL_QUALITY_GATE.md: VISUAL PASS, VISUAL PASS WITH ACCEPTED LIMITS, VISUAL REJECT, or VISUAL NOT VERIFIED. A passing widget test/build is not visual acceptance.
