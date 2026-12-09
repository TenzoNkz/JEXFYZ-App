# JE-PROBLEM-HOME-STATUS-ICON-SCALE-002 — Home status icon family appears too small and untidy

- Status: IN_PROGRESS.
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
- Exact affected paths: Home builder/tokens, Flutter tests, repository JEX Signal contract test, Dark/Light Home goldens, design notes and project task/memory files in the active Code Work Package.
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
- Unknowns: screenshot does not contain a device identifier or APK hash; actual OEM capture of the rebuilt package is required for final visual acceptance.

## Resolution plan and authorization

- Matching Code Work Package: `JE-APP-HOME-STATUS-ICON-SCALE-011`; linked signed Release follows only after exact-source unified validation succeeds.
- Authorized paths: exact allowlist in `brain/operations/CHAT_TRANSFER.md`; golden PNGs are updated only from actual Flutter test-rendered captures.
- Exclusions: no painter/animation-engine redesign; no Bluetooth/Settings header, labels, product image, Home composition or control-row change; no BLE/P1, telemetry, Firmware, OTA, App identity, permissions, dependencies, signing identity or workflow change; no physical operation.
- Proposed repair: centralize 45 dp column / 42 dp frame / 30 dp glyph dimensions; enlarge all seven metrics uniformly; retain 45 dp row and 6 dp label gap; add Dark/Light geometry and golden regressions.
- Acceptance: seven glyphs at 30 dp in 42 dp frames; centered/unclipped in both themes; rows stay 45 dp; no overflow; full unified validation and signed APK/source pair verified.
- Rollback: keep change bounded to Home metric geometry; stop for protected path or genuine validation/signing blocker, never weaken tests or change approved dimensions to manufacture a pass.

## Resolution evidence

- Fix commit / exact SHA: PENDING.
- Changed paths: PENDING.
- Tests and commands actually run: PENDING.
- CI workflow / run / job: PENDING.
- Build / artifact / device evidence: PENDING.
- Final disposition: OPEN.
- Verified by evidence: PENDING.
- Date verified: PENDING.

## Occurrence and handoff history

- 2026-12-09: first report. Source confirmed shared 26 dp / 38 dp dimensions; a family-wide correction was authorized.

## Resume without the original chat

- Search terms: Home status icons too small / untidy; seven left-column metric glyphs.
- Current status: IN_PROGRESS.
- Re-fetch: source/tests/goldens, owner screenshot, main, Validation Only and signed Release evidence.
- Task: `JE-APP-HOME-STATUS-ICON-SCALE-011` in `brain/operations/CHAT_TRANSFER.md`.
- Next action: capture updated Dark/Light Home goldens from Flutter CI, pass unified validation and verify signed Release assets.
- Owner input required: NONE.
