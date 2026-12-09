# JE-PROBLEM-HOME-STATUS-ICON-SCALE-002 — Home status icon family appears too small and untidy

- Status: FIX_APPLIED_NOT_DEVICE_VERIFIED.
- Category: UI-UX / APP.
- First reported: 2026-12-09 (Asia/Jakarta).
- Last updated: 2026-12-09 (Asia/Jakarta).
- Reporter / source: USER-REPORTED / SOURCE-INSPECTED.
- Severity / priority: MEDIUM.
- Confidence: HIGH.

## Owner-reported problem

The owner supplied a Home screenshot and requested: “Perbaiki Ikonnya kurang besar, kurang rapi!” The complaint applies to the seven status icons in the left Home metric column, not only the Voltage bolt.

## Expected versus observed behavior

- Expected: seven Home metric glyphs are larger, visually balanced and consistently aligned inside their accent frames.
- Observed: glyphs use a 26 dp painter viewport inside a 38 dp frame, while the containing row is 45 dp. Their different natural occupancies make the family appear small and uneven at phone scale.
- User impact: indicators are harder to scan and look underweighted relative to labels and product artwork.
- Frequency: owner-reported in the latest supplied Home screenshot.

## Affected system and environment

- Component: Flutter App / Home / seven status metrics.
- Repository / branch: `TenzoNkz/JEXFYZ-App` / `main`.
- Pre-repair source SHA / tree: `37afd60deaf4bbba90beebce67bc366dc866fb13` / `fef151e0a910e9789d2fa3bbc855a580ed2ddc58`.
- Latest signed App version: `1.0.0+3`; screenshot package lineage is not independently embedded in the capture.
- Exact affected paths: `app/lib/dashboard_home_tab.dart`, `app/lib/jex_design_tokens.dart`, `app/test/jex_animated_icon_test.dart`, `app/test/jex_design_tokens_test.dart`, `app/test/widget_test.dart`, `tests/repository/test_je_app_workflow_contract.py`, `app/test/goldens/home_status_icons_dark.png`, `app/test/goldens/home_status_icons_light.png`, `docs/design/DESIGN_NOTES.md` and project task/memory records.
- Related task: `JE-APP-HOME-STATUS-ICON-SCALE-011`.

## Reproduction and evidence

1. Open Home and inspect the seven metric indicators in the left column.
2. The supplied screenshot uses the dark palette, device disconnected, readings `--`.
3. No assertion error; this is a visual-fit complaint.
4. Evidence: owner screenshot and source inspection before repair.
5. Evidence classification: USER-REPORTED / SOURCE-INSPECTED.

## Diagnosis

- Root cause: CONFIRMED.
- Explanation: the shared Home builder hard-codes a 26 dp `JexAnimatedIcon` viewport and 38 dp tile inside a 41 dp wrapper, leaving the family optically small within a fixed 45 dp row. The family already uses custom vector geometry; the mismatch is shared sizing/alignment, not a need to replace glyphs.
- Alternative causes ruled out: no telemetry/state fault is reported; disconnected state correctly displays unavailable values and pauses telemetry-driven animation. No evidence requires changing painter silhouettes or motion logic.
- Remaining visual boundary: no owner-device screenshot was supplied and no physical installation was performed. Android/OEM optical acceptance remains NOT VERIFIED; source rendering and signed artifact delivery are verified.

## Resolution plan and authorization

- Matching Code Work Package: `JE-APP-HOME-STATUS-ICON-SCALE-011`; linked signed Release follows only after exact-source unified validation succeeds.
- Authorized paths: exact allowlist in `brain/operations/CHAT_TRANSFER.md`; golden PNGs are updated only from actual Flutter test-rendered captures.
- Exclusions: no painter/animation-engine redesign; no Bluetooth/Settings header, labels, product image, Home composition or control-row change; no BLE/P1, telemetry, Firmware, OTA, App identity, permissions, dependencies, signing identity or workflow change; no physical operation.
- Proposed repair: centralize 45 dp column / 42 dp frame / 30 dp glyph dimensions; enlarge all seven metrics uniformly; retain 45 dp row and 6 dp label gap; add Dark/Light geometry and golden regressions.
- Acceptance: seven glyphs at 30 dp in 42 dp frames; centered/unclipped in both themes; rows stay 45 dp; no overflow; full unified validation and signed APK/source pair verified.
- Rollback: keep change bounded to Home metric geometry; stop for protected path or genuine validation/signing blocker, never weaken tests or change approved dimensions to manufacture a pass.

## Resolution evidence

- Fix implementation commit / exact validated App source SHA: `870367bb9299aca0774433490df70a9519576b8d` (tree `b9814d1d9ce1312bbfb1f246b8a6f6541099c6d0`).
- Exact App source commit used by signed APK: `49453d180c075e3c4005e088361ac6f18af69054` (tree `6d4f287e389e5155c31108071106756335ea00c3`), a metadata-only descendant; only task/checkpoint and work-status metadata differ, with no App code changed after validation.
- Product paths changed: Home metric builder/tokens; widget/design-token/raster/golden tests; repository JEX Signal contract; actual Flutter-rendered Dark/Light Home PNG goldens; design notes.
- Source Validation: run/job `48333636349/148408578974`, SUCCESS; Flutter 3.47.2 / Dart 3.13.2; full Flutter tests, 131 repository Python tests, task-slot checks and 152 Markdown checks SUCCESS.
- Signed Build App: run `48335092405`; preflight/build/publisher `148413801372/148413973272/148419703910`, all SUCCESS. GitHub Release `jexfyz-latest`, ID `403010611`.
- APK: 56,295,515 bytes, SHA-256 `d214716fdc9b452cfd5d22697e786be5309541bd0f557ae56d0f2f1f2cab8b65`; source ZIP: 3,432,908 bytes, SHA-256 `6bb4bade24eb202b1d39587a8f44cb525bc0343b6780c43d21484bb6ae82b9c0`; both publisher downloads verified.
- Signer: CN=JE X FYZ, RSA 4096; certificate SHA-256 `dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0`; V1/V2/V3 TRUE.
- Final disposition: FIX APPLIED / SOURCE + SIGNED RELEASE VERIFIED; OWNER-DEVICE VISUAL PENDING.
- Verified by evidence: automated source validation, rendered Dark/Light goldens, signed Build App pipeline, publisher re-download verification and Release asset hashes.
- Date verified: 2026-12-09 (Asia/Jakarta).

## Occurrence and handoff history

- 2026-12-09: first report. Source confirmed shared 26 dp / 38 dp dimensions; a family-wide correction was authorized.

## Resume without the original chat

- Search terms: Home status icons too small / untidy; seven left-column metric glyphs.
- Current status: FIX_APPLIED_NOT_DEVICE_VERIFIED; APK available from `jexfyz-latest`, Android/OEM capture remains pending.
- Re-fetch: source/tests/goldens, owner screenshot, main, Validation Only and signed Release evidence.
- Task: `JE-APP-HOME-STATUS-ICON-SCALE-011` in `brain/operations/CHAT_TRANSFER.md`.
- Next action: owner installs the published APK and reviews a fresh Home screenshot for optical fit.
- Owner input required: NONE.
