# JE-PROBLEM-HOME-VOLTAGE-BOLT-SHAPE-MOTION-002 — Home Voltage bolt silhouette and internal energy motion

- Status: FIX_APPLIED_NOT_VERIFIED.
- Category: UI-UX / APP.
- First reported: 2026-12-08 (Asia/Jakarta).
- Last updated: 2026-12-09 (Asia/Jakarta).
- Reporter / source: USER-REPORTED / SOURCE-INSPECTED.
- Severity / priority: MEDIUM.
- Confidence: HIGH for the source/design mismatch; runtime motion failure remains UNVERIFIED.

## Owner-reported problem

The owner clarified that the recurring Voltage icon complaint is not about its size. The problem is the shape of the lightning bolt and the visual treatment of its animation. The owner approved a classic, clearly recognizable lightning-bolt silhouette with an electrical-energy flow animated inside the bolt body.

## Expected versus observed behavior

- Expected: A crisp, classic angular zig-zag lightning bolt with a single clear silhouette. When Home has a connected device and a known Voltage value, a restrained energy filament/pulse should travel visibly inside the bolt body and remain clipped to its interior. The movement should read as electricity flowing through the bolt, not as a highlight travelling around its outside edge.
- Observed: The current painter uses a custom six-vertex bolt path and animates two phase-offset pulses along the closed outer contour. The bolt face and inner core remain static. The latest owner screenshot shows the Voltage value as `--` and the notification `Perangkat terputus.`; therefore the shown frame is expected to be static under the current connection/known-value gate and does not prove a connected-state animation failure.
- User impact: The primary Home Voltage status indicator does not match the approved visual language and is perceived by the owner as having the wrong bolt shape/animation.
- Frequency / recurrence: The owner raised the same Voltage appearance concern after the peer-size correction and explicitly clarified the intended issue as shape/motion rather than size on 2026-12-08.

## Affected system and environment

- Component / feature: Home Voltage status icon, shared `JexAnimatedIcon` custom painter and its animation tests.
- Repository / branch: TenzoNkz/JEXFYZ-App / main.
- Relevant source SHA / tree SHA: current source lineage is published in `jexfyz-latest` after Build App issue #65 / run `48082947610`; build source SHA `1cc6bad74bc72f44734c874c0f62c67848adfd93`. Current task executor must resolve the live `main` automatically.
- App / Firmware / Android / OS / dependency versions: The owner screenshot does not identify the installed APK hash, device model, Android version or display density.
- Exact affected paths:
  - `app/lib/jex_animated_icon.dart`
  - `app/test/jex_animated_icon_test.dart`
  - `app/test/widget_test.dart`
  - `app/test/goldens/home_status_icons_dark.png`
  - `app/test/goldens/home_status_icons_light.png`
- Related issue / task / decision IDs: prior size/peer-raster record `JE-PROBLEM-HOME-STATUS-ICONS-VOLTAGE-RENDERING-001`; new Code Work Package `JE-APP-HOME-VOLTAGE-INNER-ENERGY-005`; DEC-BRAIN-024 / DEC-JE-025.

## Reproduction and evidence

1. Open Home and inspect the Voltage glyph at its existing compact status-icon position.
2. Inspect the latest owner screenshot: Voltage value is `--`; the notification says `Perangkat terputus.`; the red bolt is visible in its static disconnected pose.
3. Inspect source `app/lib/dashboard_home_tab.dart`: Home passes `JexAnimatedIconKind.voltage` and `continuousLoop: true`; the shared status row remains 26 dp inside a 38 dp tile.
4. Inspect `app/lib/jex_animated_icon.dart`: `jexIconAnimationPermitted` requires connection and active/known state; Voltage loop duration is 1000 ms; the painter calls `_drawVoltageEdgePulse` against the cached outer bolt contour while keeping the bolt face/core static.
5. The latest signed `jexfyz-latest` Release was published and its APK/source assets were verified through issue #65 / run `48082947610`. The screenshot itself contains no package hash, so installed-binary lineage is not independently established.
6. Evidence classification: USER-REPORTED / SOURCE-INSPECTED / VERIFIED CI for the previous signed Release. Connected-device animation behavior and owner-device/OEM visual acceptance remain NOT VERIFIED.

## Diagnosis

- Root cause: CONFIRMED_SOURCE_DESIGN_MISMATCH; CONNECTED_RUNTIME_FAILURE_NOT_ESTABLISHED.
- Explanation: the current implementation deliberately renders travelling pulses along the outer closed bolt contour while leaving the inner face/core static. That is not the internal energy-flow design the owner has now approved. The current disconnected screenshot cannot establish an animation fault because the source correctly stops the phase loop when the device is disconnected or Voltage is unknown.
- Supporting evidence: `_drawVoltageEdgePulse()` extracts pulse segments from the cached outer `PathMetric`; the Voltage painter invokes it only while active. The Home call site already enables the 1000 ms loop and passes confirmed connection/value state. The 26 dp glyph / 38 dp tile contract and existing peer-raster comparison are already implemented.
- Alternative causes ruled out: Size is explicitly not the current complaint. No Voltage telemetry, selector or command defect is reported.
- Unknowns / limitations: The exact installed APK behind the owner screenshot is unknown. No connected-state screen recording or Android/OEM capture of the animation has been supplied.

## Implementation and validation recheck — 2026-12-09 (Diskusi)

- Current repository: `TenzoNkz/JEXFYZ-App` / `main`; exact source SHA `23d269cabdec3318b3ddf49bc4669a3a232c8359`; recursive tree `20d071e6c033f3487a44ce97d37c9dc01aacdeb5`; 363 entries, `truncated=false`.
- Implementation is now present in the five authorized paths. Painter blob `31039861ced1fecff650c434e9cd237e1fd2b9d3` uses a stable classic bolt plus a separate open internal filament and cached energy metric; the pulse is clipped inside the bolt and no longer follows its outer contour.
- Focused painter test blob `0c2eb471a0d44544d15c7cad8adec15ce1cdaf10` contains deterministic interior-pulse phase samples, checks that samples stay within the bolt, and checks continuity at the phase boundary. It retains Home dark/light goldens, compact peer-raster, color and reduced-motion gate coverage.
- Widget test blob `4a356ee31ed4fcd031058948ec0802105baf5b54` now checks the internal-energy painter contract instead of the retired outer-edge helpers. The read-only Home caller remains blob `9e7af0bebd00e99d94850e3ef6deed244316ebff`.
- Source Validation: **VERIFIED CI SUCCESS** — run `48130336975`, job `147704494302`, exact SHA `23d269cabdec3318b3ddf49bc4669a3a232c8359`; locked dependencies, read-only formatter, analyzer and full Flutter test steps all succeeded.
- Documentation Validation: **NOT VERIFIED on this exact SHA**. The latest visible Documentation Validation run `48124141821` failed on older SHA `1632f8d2dd27e1dec5c411c4a27ffbb9a3d95abc`; it cannot close this implementation.
- The internal-energy source correction is applied, but the full Code Work Package remains open until Documentation Validation and Source Validation both have terminal SUCCESS on the same final SHA. Connected-state Android/OEM animation and installed binary lineage remain NOT VERIFIED.
- Diskusi did not change or execute App source/tests/goldens and did not run validation. Next action belongs to Eksekusi Code Full!: exact-scope diff review and Documentation Validation on the current SHA, correcting only evidenced in-scope failures and revalidating both gates if the source SHA changes.

## Resolution plan and authorization

- Matching CODE_WORK_PACKAGE: `JE-APP-HOME-VOLTAGE-INNER-ENERGY-005` — READY_FOR_EXECUTION_COMMAND.
- Authorized implementation paths and operations: MODIFY only the five exact App source/test/golden paths listed above. No directory wildcard or implied path permission.
- Explicit exclusions / protected invariants:
  - Do not change Home layout, the 26 dp glyph size, 38 dp tile, peer-size policy or surrounding metric icons.
  - Preserve 5V red, 9V green and 12V blue semantic colors, unknown/disconnected presentation, existing 1000 ms loop policy and active/connected/known-value gate.
  - Preserve MediaQuery and platform reduced-motion behavior, disconnect stop/reset, controller disposal and safe geometry-cache lifecycle.
  - Do not alter BLE/GATT/P1, commands, telemetry ownership, Firmware, OTA, persisted data, App identity/version, Android permissions, dependencies, approved assets, signing or Release workflows.
- Proposed minimum repair: replace only the Voltage custom silhouette/paint treatment with a crisp classic angular lightning bolt; move the animated electrical energy cue into the bolt's interior, clipped to the bolt fill. Keep the outer silhouette visually still during the energy flow. Avoid doubled outlines, broad blur/glow, stacked ripples and an animated perimeter tracer.
- Acceptance criteria:
  1. Dark/light Home icon-family goldens show a clean, instantly recognizable classic bolt with sharp zig-zag geometry and no doubled/blurred silhouette.
  2. At the unchanged 26 dp glyph / 38 dp tile geometry, the internal energy cue is visibly inside the bolt body, clipped at every sampled phase; no travelling pulse is drawn around the outer contour.
  3. Deterministic tests demonstrate that the internal pulse advances through the bolt body, remains continuous at phase wrap, and does not escape or alter the outer silhouette.
  4. Connected + known Voltage animates; disconnected or unknown Voltage shows the stable static bolt. Preserve 5V/9V/12V colors and both reduced-motion gates.
  5. Existing Home peer-raster, no-clipping, color/state, lifecycle and other-icon regressions remain passing. Do not change unrelated icon silhouettes or Home layout.
  6. Formatter, analyzer, complete Flutter tests, Documentation Validation and Flutter Source Validation reach terminal SUCCESS on the same final implementation SHA.
- Retry / rollback / stop conditions: keep every change inside the five authorized paths. Revert only the Voltage-specific source/test/golden patch if it regresses acceptance. Stop and report a precise blocker if a safe internal energy path cannot be implemented without changing an excluded state owner, protocol, asset, dependency or build/security contract.
- Cross-repository findings: NOT APPLICABLE — current finding is JE-specific product presentation; no shared Brain policy change is indicated.

## Resolution evidence

- Fix commit / exact SHA: NOT YET APPLIED.
- Changed paths: NONE in Diskusi; task authoring only.
- Tests and commands actually run for this new task: NONE.
- CI workflow / run / job / terminal conclusions: NONE for this new task. Previous signed Release verification is historical evidence only.
- Build / artifact / device evidence: previous signed `jexfyz-latest` APK/source assets are verified; new shape/motion code has not been built or installed.
- Final disposition: OPEN / READY_FOR_REPAIR.
- Verified by evidence: source-level design mismatch and owner-approved target direction.
- Date verified: 2026-12-08.

## Occurrence and handoff history

- 2026-12-08: Owner supplied a Home screenshot and said the Voltage icon/animation still looked wrong. The assistant initially misread the complaint as size and discussed peer-raster corrections.
- 2026-12-08: Owner clarified: “yang saya maksud bukan ukurannya, tapi bentuknya!” This record separates shape/motion from the already completed peer-size work.
- 2026-12-08: Owner approved the direction: classic lightning-bolt silhouette with internal electrical energy flow. This supersedes the 2026-12-02 Voltage motion presentation decision that retained only outer-contour pulses; it does not supersede the connection, reduced-motion or lifecycle gates.
- 2026-12-08: Diskusi prepared `JE-APP-HOME-VOLTAGE-INNER-ENERGY-005`; no App source, App-owned tests/goldens, Build App trigger, APK, signing, Release, device or physical operation was performed.

## Resume without the original chat

- Search terms / recognizable symptom: Voltage lightning bolt shape looks wrong; energy animation should flow inside the bolt, not around its perimeter.
- Current exact problem status: READY_FOR_REPAIR under `JE-APP-HOME-VOLTAGE-INNER-ENERGY-005`.
- Files and evidence to re-fetch: the five exact paths in the task; prior size record `JE-PROBLEM-HOME-STATUS-ICONS-VOLTAGE-RENDERING-001`; source gate and painter implementation.
- Task packet to consume: `brain/operations/CHAT_TRANSFER.md` — `JE-APP-HOME-VOLTAGE-INNER-ENERGY-005`.
- One precise next action: send the canonical Eksekusi Code Full! starter once; implement the classic bolt/internal-energy treatment, add deterministic painter/widget/golden regressions, and close with same-SHA Documentation + Flutter Source Validation.
- Owner input required: NONE — the owner has approved the design direction.
