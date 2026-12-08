# JE-PROBLEM-HOME-STATUS-ICONS-VOLTAGE-RENDERING-001 — Home status icon clarity and motion quality

- Status: READY_FOR_REPAIR.
- Category: UI-UX / APP.
- First reported: 2026-12-08 (Asia/Jakarta).
- Last updated: 2026-12-08 (Asia/Jakarta).
- Reporter / source: USER-REPORTED / SOURCE-INSPECTED.
- Severity / priority: MEDIUM.
- Confidence: MEDIUM.

## Owner-reported problem

The owner reports that the latest JE X FYZ App installed successfully, but the Home Voltage indicator icon has a small visual bug. The owner also asks for all icons to be reviewed and corrected wherever a shape, rendering artifact or animation is faulty or insufficiently smooth.

## Expected versus observed behavior

- Expected: The Voltage bolt is clean, sharp and visually singular at the compact Home size; other Home icons remain legible, balanced and smooth in all supported states and themes.
- Observed: The first owner screenshot showed a soft/doubled or over-highlighted blue Voltage bolt. A second owner screenshot makes a separate optical-size symptom explicit: the bolt silhouette appears unusually narrow/undersized within its compact status tile compared with the visual occupancy of neighboring glyphs. The `12V` readout, selected 12V control and “Voltage set to 12V” notification are consistent in that screenshot; no voltage-selection or telemetry defect is reported. No other individual icon defect is yet confirmed.
- User impact: Small but prominent visual-quality defect on the primary Home telemetry panel; inconsistent polish across the icon family would reduce perceived App quality.
- Frequency / recurrence: One owner-supplied screenshot; repeatability on other screen densities, themes and device models is not yet verified.

## Affected system and environment

- Component / feature: Home dashboard icon family and the shared animated status-indicator painter.
- Repository / branch: TenzoNkz/JEXFYZ-App / main.
- Relevant source SHA / tree SHA: 1e382be01dbbd7b928bf124b49bf13932b46481e / complete recursive tree, 352 entries, truncated=false.
- App / Firmware / Android / OS / dependency versions: The owner identifies the installed app as the latest release. Exact device model, Android version, display density and installed package hash are not provided in this report.
- Exact affected paths: `app/lib/jex_animated_icon.dart`; `app/lib/jex_animated_glyph.dart` (static Home action-glyph wrapper only if an issue is confirmed); `app/lib/dashboard_home_tab.dart` (icon sizing/composition only if needed); `app/test/jex_animated_icon_test.dart`; `app/test/goldens/home_status_icons_dark.png`; `app/test/goldens/home_status_icons_light.png`; and `tests/repository/test_je_app_workflow_contract.py` for the canonical completed-task/NONE-slot regression only.
- Related issue / task / decision IDs: New CODE_WORK_PACKAGE JE-APP-HOME-ICON-QUALITY-001; owner routing DEC-BRAIN-024.

## Reproduction and evidence

1. Open the installed App and view the Home status panel.
2. Inspect the compact Voltage icon beside the Voltage Indicator label.
3. Compare its edge clarity and motion to Battery, Hotside, Adaptive, Peltier, Fan and Fan Speed icons; inspect the Home Bluetooth and settings icons as well.
4. Screenshot supplied by the owner in the 2026-12-08 Diskusi request. Exact device/build identifiers are not visible or independently verified.
5. Source inspection at SHA 1e382be01dbbd7b928bf124b49bf13932b46481e: app/lib/dashboard_home_tab.dart renders Home metric glyphs at 26 logical pixels inside 38 logical-pixel bordered containers. The Voltage painter in app/lib/jex_animated_icon.dart layers a shifted shadow, translucent fill, white outer stroke, accent outline, clipped inner highlight/stroke, active glow and animated edge pulses.
6. Second owner screenshot supplied in Diskusi PROMPT 3/10 (2026-12-08): the Home tile shows Voltage Indicator `12V`, the 12V control selected, and a matching “Voltage set to 12V” notification. The blue bolt looks visibly too narrow/undersized inside its tile relative to sibling glyphs. The uploaded screenshot is owner evidence only; exact device model, Android version, display density, app package hash and runtime capture path remain unknown.
6. Evidence classification: USER-REPORTED / SOURCE-INSPECTED. No reproduction test or visual golden has yet been run for this report.

## Diagnosis

- Root cause: HYPOTHESIS.
- Explanation: At 26 logical pixels, overlapping Voltage path layers and broad glow/pulse strokes may blend into a soft or doubled edge. Separately, the bolt path's normalized bounds/aspect ratio, transparent insets, painter fit or transform may make its optical width too small within the 38 dp tile. Both are hypotheses consistent with the two screenshots; neither has been confirmed by rendering deterministic goldens against the live painter.
- Supporting evidence: The current painter draws the Voltage silhouette multiple times and uses blur masks during active rendering; the Home call site supplies a 26-pixel glyph size. The second screenshot visibly shows a low optical-width silhouette while the surrounding 38 dp container and 12V readout remain normal.
- Alternative causes ruled out: None conclusively. Device scaling, screenshot resampling, display density and runtime frame capture remain possible contributors.
- Unknowns / limitations: Other icon defects, frame pacing on physical devices, reduced-motion behavior on the owner's device, and light-theme appearance remain to be assessed.

## Resolution plan and authorization

- Matching CODE_WORK_PACKAGE: JE-APP-HOME-ICON-QUALITY-001.
- Authorized implementation paths and operations: MODIFY app/lib/jex_animated_icon.dart; MODIFY app/lib/jex_animated_glyph.dart only for a confirmed issue in the static Home action-glyph wrapper; ADD app/test/jex_animated_icon_test.dart; ADD app/test/goldens/home_status_icons_dark.png; ADD app/test/goldens/home_status_icons_light.png.
- Explicit exclusions / protected invariants: Do not change BLE/GATT/P1/session/ACK logic, telemetry truth, device commands, persisted schemas, app identity/version, approved product artwork, Firebase, permissions, OTA, Firmware, signing, release workflows or hardware behavior. Do not add icon packages or dependencies.
- Proposed minimum repair: Reproduce both the edge artifact and undersized optical silhouette with deterministic compact-size goldens. If confirmed, correct the smallest responsible painter/path bounds, insets or stroke/glow layering so the bolt is crisp and proportionate at 26 dp; do not compensate with arbitrary widget enlargement or non-uniform distortion. Audit all Home status glyphs and the Bluetooth/settings action glyphs for clipping, unbalanced stroke/glow, inconsistent scale, state confusion and choppy motion; correct only verified issues while preserving the established JE icon language and semantic accent colours.
- Acceptance criteria: Reviewable dark/light goldens cover all Home icons at their real compact size; widget tests cover active/inactive, connected/disconnected, known/unknown, small/normal size and reduced-motion states; no clipping, ghosted edges, unexpected opacity loss or animation phase jumps; existing behaviour and accessibility semantics remain intact.
- Retry / rollback / stop conditions: Preserve the complete pre-change source. Revert only the icon/test changes if golden or widget tests regress. Stop if a correction requires changes to protected App state, BLE/P1, OTA, Firmware, product assets or dependencies.

## Resolution evidence

- Fix commit / exact SHA: NOT YET APPLIED.
- Changed paths: NONE.
- Tests and commands actually run: NONE for this new request.
- CI workflow / run / job / terminal conclusions: NOT RUN.
- Build / artifact / device evidence, if applicable: The previous signed release exists, but it does not include this new icon refinement. No new build has been triggered.
- Final disposition: OPEN.
- Verified by evidence: Pending Code Full implementation and exact-SHA Source + Documentation Validation.
- Date verified: NOT VERIFIED.

## Occurrence and handoff history

- 2026-12-08: Owner supplied a screenshot showing a soft/over-highlighted Voltage bolt and requested an audit of all Home icons. Diskusi inspected the live painter and Home call site. The layered-paint explanation remains a hypothesis pending a reproducible visual test.
- 2026-12-08: Owner temporarily prioritized Firmware-side Peltier soft-start mitigation; the icon package was deferred without implementation.
- 2026-12-08 (Diskusi PROMPT 2/10): Owner raised the missing icon handoff again. The existing package was reactivated as READY_FOR_EXECUTION_COMMAND for Code Full; no implementation is yet claimed.
- 2026-12-08 (Diskusi PROMPT 3/10): Owner supplied a second Home screenshot clarifying that the blue Voltage bolt also appears too narrow/undersized within its compact tile. This is appended as a second visual symptom under the same problem/task; the 12V value/selected control/notification appear consistent. Optical path bounds/aspect ratio and painter fit are added as hypotheses, not root-cause conclusions.

## Resume without the original chat

- Search terms / recognizable symptom: Voltage bolt looks blurred/doubled at compact Home size; Home status icons not smooth.
- Current exact problem status: READY_FOR_REPAIR under `JE-APP-HOME-ICON-QUALITY-001`, reactivated by the owner on 2026-12-08. Root cause remains HYPOTHESIS; Code Full must reproduce via deterministic dark/light golden tests before altering painter geometry.
- Files and evidence to re-fetch: app/lib/jex_animated_icon.dart; app/lib/jex_animated_glyph.dart; app/lib/dashboard_home_tab.dart; app/test/widget_test.dart; the new icon-specific golden/widget tests.
- Task packet to consume: brain/operations/CHAT_TRANSFER.md — JE-APP-HOME-ICON-QUALITY-001.
- One precise next action: Eksekusi Code Full! consumes the READY package in `brain/operations/CHAT_TRANSFER.md`, implements only the exact path/operation allowlist, and reaches same-SHA Documentation + Flutter Source Validation SUCCESS. After closeout it creates the linked BUILD_APP_TASK; this problem does not enter Build App directly.
- Owner input required: NONE for the scoped implementation.
