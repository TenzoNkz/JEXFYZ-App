# JE-PROBLEM-HOME-STATUS-ICONS-VOLTAGE-RENDERING-001 — Home status icon clarity and motion quality

- Status: FIX_APPLIED_NOT_VERIFIED.
- Category: UI-UX / APP.
- First reported: 2026-12-08 (Asia/Jakarta).
- Last updated: 2026-12-08 (Asia/Jakarta).
- Reporter / source: USER-REPORTED / SOURCE-INSPECTED.
- Severity / priority: MEDIUM.
- Confidence: MEDIUM.

## Owner-reported problem

The owner initially reported a small Home Voltage icon and requested peer-size parity. The source correction passes the controlled Flutter peer-raster test and same-SHA Source/Documentation Validation. The linked signed Build App task was subsequently completed by owner issue #65 / run `48082947610`; `jexfyz-latest` now targets build source SHA `1cc6bad74bc72f44734c874c0f62c67848adfd93`, with the APK and matching source archive downloaded and verified. The owner's latest screenshot does not identify its installed package hash, so device-level peer-size acceptance remains unverified. The newly clarified shape/animation complaint is tracked separately in `JE-PROBLEM-HOME-VOLTAGE-BOLT-SHAPE-MOTION-002`.

## Expected versus observed behavior

- Expected: The Voltage bolt is clean, sharp and visually singular at the compact Home size; other Home icons remain legible, balanced and smooth in all supported states and themes.
- Observed: The first owner screenshot showed a soft/doubled or over-highlighted blue Voltage bolt. A second owner screenshot showed a narrow/undersized blue bolt while the `12V` readout, selected control and notification were consistent. A third owner screenshot (current Diskusi handoff, 2026-12-08) now shows the bolt still visually small in red; the device notification says it is disconnected and the value is `--`. The fourth screenshot (phone status-bar time 18:12) also does not identify the installed APK hash/version. These are glyph-rendering observations, not evidence of a voltage-selection or telemetry defect. No other individual icon defect is confirmed.
- User impact: Small but prominent visual-quality defect on the primary Home telemetry panel; inconsistent polish across the icon family would reduce perceived App quality.
- Frequency / recurrence: Four owner-supplied screenshots across follow-up requests; controlled Flutter peer-raster comparison now quantifies the rendered bounds, while installed-device confirmation remains outstanding. Repeatability across other densities, themes and device models is not yet verified.

## Affected system and environment

- Component / feature: Home dashboard icon family and the shared animated status-indicator painter.
- Repository / branch: TenzoNkz/JEXFYZ-App / main.
- Relevant source history: Voltage peer-size implementation commit `6087a5633e541d2bf5166b85e440b566a5ae36cf`; final peer-raster test/goldens commit `08427b0c530bbb158d7cac16bcb8682c5b3f09b4`; Code Full SHA `e12daecae48de7c61d6e11bde968dc35f7558457` / tree `5a924563002cd211651e6596c7126de2a33d0b5a`; Source Validation `48055876251/147441127042`; Docs Validation `48055876266/147441126869`; blocked Build App task `JE-APP-HOME-VOLTAGE-PEER-SCALE-003-RELEASE-001`, issue #64, run `48066582226`; current Diskusi intake main `af28678adf5673bd7bedd66a5cc5ed13d109a6f2`. Latest signed Release #63 remains on earlier source SHA `9f4966a3917f3e0fb246b0db9d2b24505dfa906c`.
- App / Firmware / Android / OS / dependency versions: A prior signed Release is verified in repository history, but the latest screenshot does not expose installed App version/package hash. Exact device model, Android version and display density remain unknown.
- Exact paths for the current peer-scale recurrence: `app/lib/jex_animated_icon.dart`; `app/test/jex_animated_icon_test.dart`; `app/test/goldens/home_status_icons_dark.png`; `app/test/goldens/home_status_icons_light.png`; `brain/operations/CHAT_TRANSFER.md`; `brain/operations/00_WORK_STATUS.md`; `brain/registries/problems/records/JE-PROBLEM-HOME-STATUS-ICONS-VOLTAGE-RENDERING-001.md`; `brain/registries/problems/README.md`; `brain/memory/PROJECT_STATE.md`; `brain/memory/HANDOVER.md`; `brain/memory/CHANGELOG.md`.
- Related issue / task / decision IDs: completed source Code WP `JE-APP-HOME-VOLTAGE-PEER-SCALE-003`; blocked signed task `JE-APP-HOME-VOLTAGE-PEER-SCALE-003-RELEASE-001` / issue #64; current revalidation Code WP `JE-APP-HOME-VOLTAGE-PEER-RECERTIFY-004`; new Build App task after revalidation: `JE-APP-HOME-VOLTAGE-PEER-RECERTIFY-004-RELEASE-001`; DEC-BRAIN-024 / DEC-JE-025.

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

- Root cause: CONFIRMED_PEER_SIZE_MISMATCH_AND_PRIOR_TEST_COVERAGE_GAP.
- Explanation: the prior 0.80 contour and isolated >=0.76 test did not enforce peer parity. Actual Flutter raster comparison proved the baseline Voltage silhouette measured 22×24 dp against a six-peer median of 20.5×20 dp (dark/light), so the prior shape exceeded the peer median, especially vertically, despite the owner screenshot appearing small. The new contour was therefore balanced on both axes rather than blindly enlarged. With the corrected contour, Voltage measures 20×21 dp in both themes, ratios 0.9756×1.0500 to the six-peer median, centred within 0.5 dp and unclipped. The source-level raster criteria now pass; the installed package/version behind the owner screenshot is still unknown.
- Supporting evidence: baseline peer test on the original 0.80 contour measured Voltage 22×24 dp vs peer median 20.5×20 dp, failing the 95–105% width/height contract. After contour adjustment, the measured values are Battery 23×16, Hotside 10×25, Adaptive 18×18, Peltier 20×26, Fan 22×22 and Fan Speed 21×13 dp; Voltage 20×21 dp. Dark/light results are identical. Individual diagnostic ratios are Adaptive 1.1111×1.1667, Peltier 1.0000×0.8077, and Fan 0.9091×0.9545. The specified family-median acceptance is met; icons retain their individual silhouettes.
- Alternative causes ruled out: None conclusively. Device scaling, screenshot resampling, display density and runtime frame capture remain possible contributors.
- Unknowns / limitations: Other icon defects, frame pacing on physical devices, reduced-motion behavior on the owner's device, and light-theme appearance remain to be assessed.

## Resolution plan and authorization

- Previous matching CODE_WORK_PACKAGE: `JE-APP-HOME-ICON-QUALITY-001` — COMPLETED.
- Previous matching CODE_WORK_PACKAGE: `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002` — COMPLETED.
- Previous linked Build App task: `JE-APP-HOME-VOLTAGE-GLYPH-SCALE-002-RELEASE-001` — COMPLETED (issue #63).
- Completed source Code WP: `JE-APP-HOME-VOLTAGE-PEER-SCALE-003` — exact-SHA Source + Docs SUCCESS; peer-raster parity is already proven.
- Blocked Build App task: `JE-APP-HOME-VOLTAGE-PEER-SCALE-003-RELEASE-001` — issue #64 / run `48066582226` failed at preflight before build; immutable history.
- Current matching CODE_WORK_PACKAGE: `JE-APP-HOME-VOLTAGE-PEER-RECERTIFY-004` — READY_FOR_EXECUTION_COMMAND; revalidate current main and prepare a clean signed-release handoff.
- Exact authorized paths: MODIFY `app/lib/jex_animated_icon.dart`; `app/test/jex_animated_icon_test.dart`; `app/test/goldens/home_status_icons_dark.png`; `app/test/goldens/home_status_icons_light.png`; `brain/operations/CHAT_TRANSFER.md`; `brain/operations/00_WORK_STATUS.md`; `brain/registries/problems/records/JE-PROBLEM-HOME-STATUS-ICONS-VOLTAGE-RENDERING-001.md`; `brain/registries/problems/README.md`; `brain/memory/PROJECT_STATE.md`; `brain/memory/HANDOVER.md`; `brain/memory/CHANGELOG.md`. `dashboard_home_tab.dart` is excluded because the 26 dp glyph and 38 dp tile are intentionally held constant.
- Explicit exclusions / protected invariants: Do not change BLE/GATT/P1/session/ACK logic, telemetry truth, device commands, persisted schemas, app identity/version, approved product artwork, Firebase, permissions, OTA, Firmware, signing, release workflows or hardware behavior. Do not add icon packages or dependencies.
- Proposed minimum repair: render all Home metrics at the same 26 dp size, 38 dp tile, DPR and theme surface, then compare foreground pixel bounds. Use the median width/height of the six non-Voltage metrics as family reference; separately report Adaptive/Peltier/Fan. Adjust only Voltage contour/paint geometry until its width and height each fall within 95%–105% of peer median. Preserve the bolt silhouette, accents, cached geometry and animation/state; do not enlarge widget or tile.
- Acceptance criteria: dark/light peer-raster comparison proves Voltage rendered width and height each match 95%–105% of the six-peer median at 26 dp / 38 dp; centroid stays within 0.5 dp of tile centre; no clipping; goldens show parity against Adaptive/Peltier/Fan. Preserve 5V/9V/12V accents, unknown/disconnected behavior, cached geometry, motion/reduced-motion handling, controller disposal and accessibility.
- Retry / rollback / stop conditions: Preserve the complete pre-change source. Revert only the icon/test changes if golden or widget tests regress. Stop if a correction requires changes to protected App state, BLE/P1, OTA, Firmware, product assets or dependencies.

## Resolution evidence

- Baseline proof: the new peer-relative raster test failed against the original 0.80 contour, measuring Voltage 22×24 dp against the six-peer median 20.5×20 dp. The failure confirms the previous isolated >=0.76 test did not prove peer parity.
- Corrected vector contour: normalized x bounds 0.12–0.88 and y bounds 0.12855–0.8676; production widget remains 26 dp inside the existing 38 dp tile. Geometry is adjusted around its centre; no layout, tile or neighbouring glyph change.
- Corrected dark/light raster result: Voltage 20×21 dp; six-peer median 20.5×20 dp; ratios 0.9756×1.0500. Centroid is (13.0,12.5) dp within the allowed 0.5 dp; all Voltage extents remain inside the 26 dp boundary. The actual peer bounds and Adaptive/Peltier/Fan detail ratios are recorded in CI log markers `HOME_PEER_RASTER`, `HOME_PEER_RASTER_SUMMARY` and `HOME_PEER_RASTER_DETAIL`.
- Dark and light Home icon-family golden PNGs were regenerated from actual Flutter-rendered Home fixtures. Both are 104×381 px; original peer icons and action icons remain included.
- Final validated source SHA: `e12daecae48de7c61d6e11bde968dc35f7558457`; recursive tree `5a924563002cd211651e6596c7126de2a33d0b5a` (362 entries, `truncated=false`).
- Flutter Source Validation: SUCCESS — run `48055876251`, job `147441127042`, exact SHA `e12daecae48de7c61d6e11bde968dc35f7558457`; dependency resolution, formatter 64 Dart files / 0 changed, analyzer and 374/374 Flutter tests passed.
- Documentation Validation: SUCCESS — run `48055876266`, job `147441126869`, identical exact SHA `e12daecae48de7c61d6e11bde968dc35f7558457`; 129/129 repository Python tests and 149 Markdown link/heading checks passed.
- Raster regression asserts a 38×38 dp tile and 26×26 dp capture surface for all seven metrics; dark/light comparison, Voltage centroid and no-clipping tests pass.
- Linked Build App task: `JE-APP-HOME-VOLTAGE-PEER-SCALE-003-RELEASE-001` — READY_FOR_BUILD_COMMAND; owner-authored trigger issue not created.
- Installed APK/package hash for the latest owner screenshot: UNKNOWN. The source raster criteria are met, but owner-device/OEM visual parity and installed-binary lineage are not yet verified.
- Final disposition: FIX_APPLIED_NOT_VERIFIED until the new signed Build App output is installed and owner-device visual acceptance is confirmed.
- Date verified: source-level geometry measured in hosted Flutter tests on 2026-12-08; physical/device acceptance NOT VERIFIED.

## Occurrence and handoff history

- 2026-12-08: Owner supplied a screenshot showing a soft/over-highlighted Voltage bolt and requested an audit of all Home icons. Diskusi inspected the live painter and Home call site. The layered-paint explanation remains a hypothesis pending a reproducible visual test.
- 2026-12-08: Owner temporarily prioritized Firmware-side Peltier soft-start mitigation; the icon package was deferred without implementation.
- 2026-12-08 (Diskusi PROMPT 2/10): Owner raised the missing icon handoff again. The existing package was reactivated as READY_FOR_EXECUTION_COMMAND for Code Full; no implementation is yet claimed.
- 2026-12-08 (Diskusi PROMPT 3/10): Owner supplied a second Home screenshot clarifying that the blue Voltage bolt also appears too narrow/undersized within its compact tile. This is appended as a second visual symptom under the same problem/task; the 12V value/selected control/notification appear consistent. Optical path bounds/aspect ratio and painter fit are added as hypotheses, not root-cause conclusions.

## Resume without the original chat

- Search terms / recognizable symptom: Voltage bolt looks blurred/doubled at compact Home size; Home status icons not smooth.
- Current exact problem status: FIX_APPLIED_NOT_VERIFIED. Source-level correction and peer-raster acceptance pass; the new signed APK is not available because previous Build App preflight failed before build/publish. Installed-device visual acceptance remains unverified.
- Files and evidence to re-fetch: app/lib/jex_animated_icon.dart; app/lib/jex_animated_glyph.dart; app/lib/dashboard_home_tab.dart; app/test/widget_test.dart; the new icon-specific golden/widget tests.
- Task packet to consume: `brain/operations/CHAT_TRANSFER.md` — `JE-APP-HOME-VOLTAGE-PEER-SCALE-003`.
- One precise next action: run `Eksekusi Code Full!` once for `JE-APP-HOME-VOLTAGE-PEER-RECERTIFY-004`; protect the existing peer-raster test with a repository regression, run Docs + Source Validation on the same current-main SHA, then create a fresh linked Build App task. Do not reuse issue #64.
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
- Active task: `JE-APP-HOME-VOLTAGE-PEER-SCALE-003`. Corrected peer-raster measurements are within the 95%–105% median width/height target, centred and unclipped; exact-SHA closeout and device visual confirmation remain outstanding.
- Diskusi did not modify App source/tests/goldens or trigger a build. Previous Code and Build App tasks remain immutable completed evidence.


### Code Full closeout — peer-raster correction — 2026-12-08 — PROMPT 5/10

- Baseline peer-raster proof: prior 0.80 contour measured 22×24 dp vs six-peer medians 20.5×20 dp, outside the 95–105% target. The isolated width threshold did not prove family parity.
- Corrected Voltage rendered 20×21 dp (dark/light), ratios 0.9756×1.0500; centre (13.0,12.5) dp and unclipped within its 26 dp surface. The surrounding tile remains 38 dp.
- Source `e12daecae48de7c61d6e11bde968dc35f7558457`, tree `5a924563002cd211651e6596c7126de2a33d0b5a`; Source Validation `48055876251/147441127042` SUCCESS and Documentation Validation `48055876266/147441126869` SUCCESS on identical SHA. Flutter 374/374 tests; repository Python 129/129; 149 Markdown files checked clean.
- Dark/light 104×381 px Home goldens were generated from actual Flutter render output. Physical screenshot installed-APK identity is unknown; device/OEM visual acceptance is NOT VERIFIED.
- New linked Build App task `JE-APP-HOME-VOLTAGE-PEER-SCALE-003-RELEASE-001` is READY; previous signed task / issue #63 remains completed history. No fresh trigger issue, APK, signing or Release occurred in Code Full.


### Release handoff recovery — owner request PROMPT 6/10 — 2026-12-08

- Source-level peer-size correction is complete: Voltage 20×21 dp vs six-peer median 20.5×20 dp, ratio 0.9756×1.0500 in dark/light; 26 dp glyph and 38 dp tile unchanged. Code Full SHA `e12daecae48de7c61d6e11bde968dc35f7558457` passed 374/374 Flutter tests and same-SHA Docs/Source validation.
- The correction has not reached a new APK. Build task `JE-APP-HOME-VOLTAGE-PEER-SCALE-003-RELEASE-001` issue #64 failed preflight on an unapproved post-validation `brain/memory/CHANGELOG.md` descendant; no Android build/sign/publish ran. Current `jexfyz-latest` is the earlier #63 release.
- Current revalidation Code WP `JE-APP-HOME-VOLTAGE-PEER-RECERTIFY-004` adds a repository-level regression guarding the existing App six-peer raster test, then reruns Docs + Source Validation on current main. It does not alter the passing Voltage painter or goldens.
- After fresh exact-SHA validation, Code Full creates `JE-APP-HOME-VOLTAGE-PEER-RECERTIFY-004-RELEASE-001`; the separate Build App lane uses a fresh issue and verifies signed APK/source ZIP. Issue #64 is consumed and must not be reused.


### Latest status reconciliation — signed Release completed — 2026-12-08

- The earlier statement that issue #64 failed before build and no new APK existed was accurate at the time, but is superseded by the separate re-certification task: owner issue #65 / run `48082947610` completed preflight, build and publish successfully.
- Existing Release `jexfyz-latest` / Release ID `403010611` now targets source SHA `1cc6bad74bc72f44734c874c0f62c67848adfd93`; exactly one APK and one matching source archive were verified. Issue #64 remains blocked immutable history; issue #65 is completed immutable history.
- This record remains `FIX_APPLIED_NOT_VERIFIED` only for owner-device peer-size acceptance because the latest screenshot does not expose its installed package hash. The current shape/internal-energy concern is a distinct issue in `JE-PROBLEM-HOME-VOLTAGE-BOLT-SHAPE-MOTION-002`.
