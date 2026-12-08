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
- Frequency / recurrence: Four owner-supplied screenshots across follow-up requests; the peer-size discrepancy persists after the 0.80-contour signed Release. Repeatability across other densities, themes and device models is not yet verified.

## Affected system and environment

- Component / feature: Home dashboard icon family and the shared animated status-indicator painter.
- Repository / branch: TenzoNkz/JEXFYZ-App / main.
- Relevant source history: original intake `1e382be01dbbd7b928bf124b49bf13932b46481e`; first validated icon correction `9c7bdf8ae6dc7838319b2d19952cc9e195c2edee`; peer-width source correction `ec40074b0a092b84dbd17ff56810a40e5fd84523`; completed peer-independent raster test source `6bc6b76129ee1255d9ca56e43e804797b4c0b17a`; latest signed Release source `9f4966a3917f3e0fb246b0db9d2b24505dfa906c` (issue #63 / run `48043565418`); current Diskusi intake main `c7cc5b20b4ccea34cb753a1ca2baea82d38aeb63`. The installed APK hash for the fourth screenshot is unknown.
- App / Firmware / Android / OS / dependency versions: A prior signed Release is verified in repository history, but the latest screenshot does not expose installed App version/package hash. Exact device model, Android version and display density remain unknown.
- Exact paths for the current peer-scale recurrence: `app/lib/jex_animated_icon.dart`; `app/test/jex_animated_icon_test.dart`; `app/test/goldens/home_status_icons_dark.png`; `app/test/goldens/home_status_icons_light.png`; `brain/operations/CHAT_TRANSFER.md`; `brain/operations/00_WORK_STATUS.md`; `brain/registries/problems/records/JE-PROBLEM-HOME-STATUS-ICONS-VOLTAGE-RENDERING-001.md`; `brain/registries/problems/README.md`; `brain/memory/PROJECT_STATE.md`; `brain/memory/HANDOVER.md`; `brain/memory/CHANGELOG.md`.
- Related issue / task / decision IDs: completed Code WP `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002`; completed signed task `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002-RELEASE-001` / issue #63; current recurrence Code WP `JE-APP-HOME-VOLTAGE-PEER-SCALE-003`; owner routing DEC-BRAIN-024 / DEC-JE-025.

## Reproduction and evidence

1. Open the installed App and view the Home status panel.
2. Inspect the compact Voltage icon beside the Voltage Indicator label.
3. Compare its edge clarity and motion to Battery, Hotside, Adaptive, Peltier, Fan and Fan Speed icons; inspect the Home Bluetooth and settings icons as well.
4. Screenshot supplied by the owner in the 2026-12-08 Diskusi request. Exact device/build identifiers are not visible or independently verified.
5. Initial source inspection at SHA 1e382be01dbbd7b928bf124b49bf13932b46481e found Home metric glyphs at 26 logical pixels in 38 logical-pixel containers and a layered Voltage painter; that painter has since received a separate source-level correction.
6. Earlier owner screenshot: the Home tile showed Voltage Indicator `12V`, selected control and a matching notification; its blue bolt looked narrow/undersized. Exact device/build identifiers were not visible.
7. Current owner screenshot (2026-12-08): the Voltage bolt still looks small; the notification says disconnected and the displayed value is `--`. Installed App version/package hash is not visible, so binary lineage is not independently verified.
8. Current source in signed Release SHA `9f4966a3917f3e0fb246b0db9d2b24505dfa906c` has normalized bolt bounds x=0.10–0.90 (0.80 width) and y=0.07–0.925 (0.855 height), with Home still rendering at 26 dp inside a 38 dp tile.
9. The completed test `Voltage bolt raster meets compact optical occupancy without clipping` measures Voltage alone and accepts horizontal occupancy >=0.76; it does not calculate or compare other Home metric bounds.
10. Approximate screenshot foreground bounds, excluding tile-frame edges: Voltage 37×39 px; Adaptive 45×47 px; Peltier 45×50 px; Fan 46×42 px. These are screenshot estimates, not dp measurements; the new test will compare Flutter rasters at controlled DPR.
11. Evidence classification: USER-REPORTED / SOURCE-INSPECTED. Prior same-SHA Source/Docs validation and signed Release are verified; peer-relative size acceptance has not yet been run.

## Diagnosis

- Root cause: HYPOTHESIS.
- Explanation: the 0.80 contour correction is present in the latest signed Release and its isolated raster test passes because it only requires >=0.76 horizontal occupancy. That acceptance criterion does not compare Voltage to peer icons. The latest screenshot and approximate pixel bounds show the bolt remains smaller relative to central peers. The confirmed process/test gap is missing peer-relative visual acceptance; the precise contour/paint adjustment remains for Code Full to determine from deterministic same-raster comparison.
- Supporting evidence: signed Release source uses a normalized 0.80-wide contour and keeps 26 dp / 38 dp layout. The isolated comparator scans the rendered Voltage surface for alpha bounds and asserts only >=0.76 width, centring, no clipping and a vertical range; it never captures peer bounds. The latest screenshot shows Voltage narrower than Adaptive/Peltier/Fan even though all four share the same nominal size.
- Alternative causes ruled out: None conclusively. Device scaling, screenshot resampling, display density and runtime frame capture remain possible contributors.
- Unknowns / limitations: Other icon defects, frame pacing on physical devices, reduced-motion behavior on the owner's device, and light-theme appearance remain to be assessed.

## Resolution plan and authorization

- Previous matching CODE_WORK_PACKAGE: `JE-APP-HOME-ICON-QUALITY-001` — COMPLETED.
- Previous matching CODE_WORK_PACKAGE: `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002` — COMPLETED.
- Previous linked Build App task: `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002-RELEASE-001` — COMPLETED (issue #63).
- Current matching CODE_WORK_PACKAGE: `JE-APP-HOME-VOLTAGE-PEER-SCALE-003` — READY_FOR_EXECUTION_COMMAND.
- Authorized paths for the current task: MODIFY `app/lib/jex_animated_icon.dart`; MODIFY `app/test/jex_animated_icon_test.dart`; MODIFY `app/test/goldens/home_status_icons_dark.png`; MODIFY `app/test/goldens/home_status_icons_light.png`; MODIFY `brain/operations/CHAT_TRANSFER.md`; MODIFY `brain/operations/00_WORK_STATUS.md`. `dashboard_home_tab.dart` is excluded because the 26 dp glyph and 38 dp tile are intentionally held constant.
- Explicit exclusions / protected invariants: Do not change BLE/GATT/P1/session/ACK logic, telemetry truth, device commands, persisted schemas, app identity/version, approved product artwork, Firebase, permissions, OTA, Firmware, signing, release workflows or hardware behavior. Do not add icon packages or dependencies.
- Proposed minimum repair: render all Home metrics at the same 26 dp size, 38 dp tile, DPR and theme surface, then compare foreground pixel bounds. Use the median width/height of the six non-Voltage metrics as family reference; separately report Adaptive/Peltier/Fan. Adjust only Voltage contour/paint geometry until its width and height each fall within 95%–105% of peer median. Preserve the bolt silhouette, accents, cached geometry and animation/state; do not enlarge widget or tile.
- Acceptance criteria: dark/light peer-raster comparison proves Voltage rendered width and height each match 95%–105% of the six-peer median at 26 dp / 38 dp; centroid stays within 0.5 dp of tile centre; no clipping; goldens show parity against Adaptive/Peltier/Fan. Preserve 5V/9V/12V accents, unknown/disconnected behavior, cached geometry, motion/reduced-motion handling, controller disposal and accessibility.
- Retry / rollback / stop conditions: Preserve the complete pre-change source. Revert only the icon/test changes if golden or widget tests regress. Stop if a correction requires changes to protected App state, BLE/P1, OTA, Firmware, product assets or dependencies.

## Resolution evidence

- Prior source-level correction: commit/source SHA `9c7bdf8ae6dc7838319b2d19952cc9e195c2edee`; Documentation Validation run/job `47990645653 / 147221811081` and Flutter Source Validation run/job `47990645596 / 147221810726` both SUCCESS on that exact SHA; 372/372 Flutter tests PASS. The later signed Release source `f2700b186031313cdd156f2fb88030db14e54803` was published by issue #62 / run `48015147061` with APK/source ZIP integrity checks passed.
- Current recurrence repair commit / exact SHA: NOT YET APPLIED.
- Current Diskusi changed paths: task/problem/status/memory documentation only; no App source, App-owned tests or goldens changed.
- Current peer-relative raster tests and recurrence Source/Documentation Validation: NOT RUN; awaiting `JE-APP-HOME-VOLTAGE-PEER-SCALE-003` in Code Full.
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
- Current exact problem status: READY_FOR_REPAIR under `JE-APP-HOME-VOLTAGE-PEER-SCALE-003`. The prior acceptance gap (isolated absolute threshold, no peer comparison) is confirmed; the precise contour/paint adjustment remains for Code Full.
- Files and evidence to re-fetch: app/lib/jex_animated_icon.dart; app/lib/jex_animated_glyph.dart; app/lib/dashboard_home_tab.dart; app/test/widget_test.dart; the new icon-specific golden/widget tests.
- Task packet to consume: `brain/operations/CHAT_TRANSFER.md` — `JE-APP-HOME-VOLTAGE-PEER-SCALE-003`.
- One precise next action: run `Eksekusi Code Full!` once for `JE-APP-HOME-VOLTAGE-PEER-SCALE-003`; first prove the current 0.80 contour fails peer-relative raster parity, then correct Voltage until rendered width/height are 95%–105% of the six-peer median and reach same-SHA Documentation + Flutter Source Validation SUCCESS. Only then create a new linked Build App task.
- Owner input required: NONE for the scoped implementation.


### Latest recurrence — owner screenshot after prior source fix — 2026-12-08

- The owner reports that the Voltage glyph remains too small and supplied another Home screenshot. The device shows `Perangkat terputus` and the displayed Voltage value is `--`; do not infer a live voltage state from the red glyph.
- Earlier source-level fix and signed Release are proven at repository/CI level, but the screenshot does not reveal the installed package hash. Record this as a repeated visual miss, not proof that the current `jexfyz-latest` binary is installed.
- Current package `JE-APP-HOME-VOLTAGE-PEER-SCALE-003` keeps the 26 dp glyph and 38 dp tile constant and requires peer-relative rendered width/height within 95%–105% of the median of the other six Home metric icons, centred and unclipped, with dark/light goldens.
- Diskusi made no App implementation or test/golden change. The next lane is Code Full; a new Build App task is created only after exact-SHA Docs + Source Validation pass.


### Fourth owner occurrence — peer-size parity — 2026-12-08

- Owner supplied a screenshot with phone status-bar time 18:12 and explicitly requested that the Voltage bolt be the same size as the other icons.
- The prior signed Release includes a 0.80-wide Voltage contour. Its completed raster test only checked Voltage alone against a >=0.76 horizontal threshold; this does not establish parity with peers.
- Approximate screenshot foreground bounds: Voltage 37×39 px; Adaptive 45×47 px; Peltier 45×50 px; Fan 46×42 px. These are screenshot estimates; controlled peer-raster comparison is the new acceptance authority.
- Active task: `JE-APP-HOME-VOLTAGE-PEER-SCALE-003`. Target: actual Voltage bounds within 95%–105% of median width and height of the other six Home metric glyphs at 26 dp / 38 dp, with dark/light coverage and no clipping.
- Diskusi did not modify App source/tests/goldens or trigger a build. Previous Code and Build App tasks remain immutable completed evidence.
