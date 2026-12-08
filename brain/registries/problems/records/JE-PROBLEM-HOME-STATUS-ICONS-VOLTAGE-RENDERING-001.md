# JE-PROBLEM-HOME-STATUS-ICONS-VOLTAGE-RENDERING-001 — Home status icon clarity and motion quality

- Status: READY_FOR_REPAIR.
- Category: UI-UX / APP.
- First reported: 2026-12-08 (Asia/Jakarta).
- Last updated: 2026-12-08 (Asia/Jakarta).
- Reporter / source: USER-REPORTED / SOURCE-INSPECTED.
- Severity / priority: MEDIUM.
- Confidence: MEDIUM.

## Owner-reported problem

The owner initially reported a small Home Voltage icon and later supplied follow-up screenshots. After a source-level bolt correction passed Flutter/Documentation validation and its signed Release was published, the owner supplied another screenshot and reports the Voltage glyph is still too small. Exact installed package identity is not visible; this record tracks the recurring glyph-size symptom, not a confirmed failure of the latest binary.

## Expected versus observed behavior

- Expected: The Voltage bolt is clean, sharp and visually singular at the compact Home size; other Home icons remain legible, balanced and smooth in all supported states and themes.
- Observed: The first owner screenshot showed a soft/doubled or over-highlighted blue Voltage bolt. A second owner screenshot showed a narrow/undersized blue bolt while the `12V` readout, selected control and notification were consistent. A third owner screenshot (current Diskusi handoff, 2026-12-08) now shows the bolt still visually small in red; the device notification says it is disconnected and the value is `--`. The third screenshot does not identify the installed APK hash/version. These are glyph-rendering observations, not evidence of a voltage-selection or telemetry defect. No other individual icon defect is confirmed.
- User impact: Small but prominent visual-quality defect on the primary Home telemetry panel; inconsistent polish across the icon family would reduce perceived App quality.
- Frequency / recurrence: Three owner-supplied screenshots across follow-up requests; the small optical silhouette persists in the latest report. Repeatability across screen densities, themes and device models is not yet verified.

## Affected system and environment

- Component / feature: Home dashboard icon family and the shared animated status-indicator painter.
- Repository / branch: TenzoNkz/JEXFYZ-App / main.
- Relevant source history: original intake `1e382be01dbbd7b928bf124b49bf13932b46481e`; prior validated icon correction `9c7bdf8ae6dc7838319b2d19952cc9e195c2edee`; signed Release source `f2700b186031313cdd156f2fb88030db14e54803`; current Diskusi intake main `d9b06d53f95ad5367f52d9ba8f369494dda02dca`. The installed APK identity for the latest screenshot is unknown.
- App / Firmware / Android / OS / dependency versions: A prior signed Release is verified in repository history, but the latest screenshot does not expose installed App version/package hash. Exact device model, Android version and display density remain unknown.
- Exact paths for the current recurrence: `app/lib/jex_animated_icon.dart`; `app/test/jex_animated_icon_test.dart`; `app/test/goldens/home_status_icons_dark.png`; `app/test/goldens/home_status_icons_light.png`; `brain/operations/CHAT_TRANSFER.md`; `brain/operations/00_WORK_STATUS.md`. The prior task's additional dashboard/static-glyph/repository-test paths remain historical and are not authorized in the new package.
- Related issue / task / decision IDs: prior completed CODE_WORK_PACKAGE `JE-APP-HOME-ICON-QUALITY-001`; current recurrence CODE_WORK_PACKAGE `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002`; prior completed signed Release task `JE-APP-HOME-ICON-QUALITY-RELEASE-001`; owner routing DEC-BRAIN-024 / DEC-JE-025.

## Reproduction and evidence

1. Open the installed App and view the Home status panel.
2. Inspect the compact Voltage icon beside the Voltage Indicator label.
3. Compare its edge clarity and motion to Battery, Hotside, Adaptive, Peltier, Fan and Fan Speed icons; inspect the Home Bluetooth and settings icons as well.
4. Screenshot supplied by the owner in the 2026-12-08 Diskusi request. Exact device/build identifiers are not visible or independently verified.
5. Initial source inspection at SHA 1e382be01dbbd7b928bf124b49bf13932b46481e found Home metric glyphs at 26 logical pixels in 38 logical-pixel containers and a layered Voltage painter; that painter has since received a separate source-level correction.
6. Earlier owner screenshot: the Home tile showed Voltage Indicator `12V`, selected control and a matching notification; its blue bolt looked narrow/undersized. Exact device/build identifiers were not visible.
7. Current owner screenshot (2026-12-08): the Voltage bolt still looks small; the notification says disconnected and the displayed value is `--`. Installed App version/package hash is not visible, so binary lineage is not independently verified.
8. Current source inspection at the signed-release lineage: the normalized bolt path has x-bounds 0.18–0.82 (0.64 width) and y-bounds 0.07–0.925 (0.855 height). Home still supplies 26 dp inside the existing 38 dp tile.
9. Evidence classification: USER-REPORTED / SOURCE-INSPECTED. The prior deterministic goldens/source tests passed for the earlier correction; no focused rendered-occupancy test has yet been run for this recurrence.

## Diagnosis

- Root cause: HYPOTHESIS.
- Explanation: The earlier fix widened the normalized path from x=0.27–0.755 (0.485 width) to x=0.18–0.82 (0.64 width), while leaving the 26 dp glyph and 38 dp tile unchanged. The current source therefore provides only 16.64 dp of geometric width before stroke contribution. The third screenshot shows that this source-level result still does not satisfy the owner's visual expectation, but it does not identify the installed binary. The current leading hypothesis is insufficient effective optical width at compact scale; device/capture scaling or an older installed binary remain alternatives. The earlier doubled-edge hypothesis is retained as a separate symptom, not asserted as the cause of this recurrence.
- Supporting evidence: Source at the signed-release lineage has normalized path bounds x=0.18–0.82 (0.64 width), y=0.07–0.925 (0.855 height); Home supplies 26 dp inside 38 dp. The latest owner screenshot again shows a small glyph while the surrounding status tile remains at its normal size. The signed Release's presence does not prove that the exact Release binary produced the screenshot.
- Alternative causes ruled out: None conclusively. Device scaling, screenshot resampling, display density and runtime frame capture remain possible contributors.
- Unknowns / limitations: Other icon defects, frame pacing on physical devices, reduced-motion behavior on the owner's device, and light-theme appearance remain to be assessed.

## Resolution plan and authorization

- Previous matching CODE_WORK_PACKAGE: `JE-APP-HOME-ICON-QUALITY-001` — COMPLETED.
- Current matching CODE_WORK_PACKAGE: `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002` — READY_FOR_EXECUTION_COMMAND.
- Authorized paths for the current task: MODIFY `app/lib/jex_animated_icon.dart`; MODIFY `app/test/jex_animated_icon_test.dart`; MODIFY `app/test/goldens/home_status_icons_dark.png`; MODIFY `app/test/goldens/home_status_icons_light.png`; MODIFY `brain/operations/CHAT_TRANSFER.md`; MODIFY `brain/operations/00_WORK_STATUS.md`. `dashboard_home_tab.dart` is excluded because the 26 dp glyph and 38 dp tile are intentionally held constant.
- Explicit exclusions / protected invariants: Do not change BLE/GATT/P1/session/ACK logic, telemetry truth, device commands, persisted schemas, app identity/version, approved product artwork, Firebase, permissions, OTA, Firmware, signing, release workflows or hardware behavior. Do not add icon packages or dependencies.
- Proposed minimum repair for the recurrence: render the existing path at its exact compact Home size and measure actual visible pixels. If the current raster confirms under-occupancy, reshape the normalized bolt contour (target >=0.76 canvas width) or adjust only the Voltage painter's local fit. Preserve the 26 dp glyph, 38 dp tile, vertical balance, crisp single silhouette, accent colors, cached geometry and animation/state behavior. Do not enlarge the widget or distort the canvas.
- Acceptance criteria: Reviewable dark/light goldens cover all Home icons at their real compact size; widget tests cover active/inactive, connected/disconnected, known/unknown, small/normal size and reduced-motion states; no clipping, ghosted edges, unexpected opacity loss or animation phase jumps; existing behaviour and accessibility semantics remain intact.
- Retry / rollback / stop conditions: Preserve the complete pre-change source. Revert only the icon/test changes if golden or widget tests regress. Stop if a correction requires changes to protected App state, BLE/P1, OTA, Firmware, product assets or dependencies.

## Resolution evidence

- Prior source-level correction: commit/source SHA `9c7bdf8ae6dc7838319b2d19952cc9e195c2edee`; Documentation Validation run/job `47990645653 / 147221811081` and Flutter Source Validation run/job `47990645596 / 147221810726` both SUCCESS on that exact SHA; 372/372 Flutter tests PASS. The later signed Release source `f2700b186031313cdd156f2fb88030db14e54803` was published by issue #62 / run `48015147061` with APK/source ZIP integrity checks passed.
- Current recurrence repair commit / exact SHA: NOT YET APPLIED.
- Current Diskusi changed paths: task/problem/status/memory documentation only; no App source, App-owned tests or goldens changed.
- Current recurrence tests and CI: NOT RUN; awaiting `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002` in Code Full.
- Installed APK/package hash for the latest screenshot: UNKNOWN; visual source-to-device lineage is not established.
- Final disposition: OPEN — recurrent owner-reported visual-size defect after prior source fix and signed Release.
- Date verified: NOT VERIFIED.

## Occurrence and handoff history

- 2026-12-08: Owner supplied a screenshot showing a soft/over-highlighted Voltage bolt and requested an audit of all Home icons. Diskusi inspected the live painter and Home call site. The layered-paint explanation remains a hypothesis pending a reproducible visual test.
- 2026-12-08: Owner temporarily prioritized Firmware-side Peltier soft-start mitigation; the icon package was deferred without implementation.
- 2026-12-08 (Diskusi PROMPT 2/10): Owner raised the missing icon handoff again. The existing package was reactivated as READY_FOR_EXECUTION_COMMAND for Code Full; no implementation is yet claimed.
- 2026-12-08 (Diskusi PROMPT 3/10): Owner supplied a second Home screenshot clarifying that the blue Voltage bolt also appears too narrow/undersized within its compact tile. This is appended as a second visual symptom under the same problem/task; the 12V value/selected control/notification appear consistent. Optical path bounds/aspect ratio and painter fit are added as hypotheses, not root-cause conclusions.

## Resume without the original chat

- Search terms / recognizable symptom: Voltage bolt looks blurred/doubled at compact Home size; Home status icons not smooth.
- Current exact problem status: READY_FOR_REPAIR under `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002`. Root cause remains HYPOTHESIS; Code Full must measure actual compact rendered occupancy and confirm the cause before altering painter geometry.
- Files and evidence to re-fetch: app/lib/jex_animated_icon.dart; app/lib/jex_animated_glyph.dart; app/lib/dashboard_home_tab.dart; app/test/widget_test.dart; the new icon-specific golden/widget tests.
- Task packet to consume: brain/operations/CHAT_TRANSFER.md — JE-APP-HOME-ICON-QUALITY-001.
- One precise next action: Eksekusi Code Full! consumes `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002` from `brain/operations/CHAT_TRANSFER.md`, proves the >=0.76 compact horizontal occupancy with deterministic rendered-pixel coverage, and reaches same-SHA Documentation + Flutter Source Validation SUCCESS. After closeout it creates a new linked BUILD_APP_TASK; the completed prior Release task is not reused.
- Owner input required: NONE for the scoped implementation.


### Latest recurrence — owner screenshot after prior source fix — 2026-12-08

- The owner reports that the Voltage glyph remains too small and supplied another Home screenshot. The device shows `Perangkat terputus` and the displayed Voltage value is `--`; do not infer a live voltage state from the red glyph.
- Earlier source-level fix and signed Release are proven at repository/CI level, but the screenshot does not reveal the installed package hash. Record this as a repeated visual miss, not proof that the current `jexfyz-latest` binary is installed.
- Current package `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002` holds the 26 dp glyph and 38 dp tile constant and requires actual rendered silhouette occupancy >=0.76, centered, un-clipped, with dark/light golden updates and 5V/9V/12V colors retained.
- Diskusi made no App implementation or test/golden change. The next lane is Code Full; a new Build App task is created only after exact-SHA Docs + Source Validation pass.
