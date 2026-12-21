## Current Parent policy adoption — 2026-11-30

- Adopted Brain-Memory Parent policy revision `ee115ead17d82d928a803ee32ff543fdce00ab13` for the current Child executor lanes and mobile-App framework.
- The three separate Child starters are `Diskusi!`, `Eksekusi Code Full!` and `Eksekusi Build App!`; each starter's first non-empty line is exactly its bare command token. No `@Thinking` prefix or duplicate dispatch header is permitted.
- `CODE_WORK_PACKAGE` is the sole Firmware/repository-Code lane for Eksekusi Code Full!. `BUILD_APP_TASK` is the sole Flutter App implementation/test/Android build-QC lane for Eksekusi Build App!. The old `CODE_EXECUTION_TASK` and `APP_EXECUTION_TASK` identifiers are retired and must not be reintroduced as active aliases.
- Flutter is the required default for Android/mobile companion Apps, with only explicit owner-approved, project-documented exceptions. JE already uses Flutter; all JE BLE/P1, localization, product, persisted-schema, OTA, release and physical-device contracts remain local.
- Current task state remains `CODE_WORK_PACKAGE = NONE`; `BUILD_APP_TASK = NONE`. Hardware/product hold remains PAUSED — WAITING_FOR_HARDWARE. This policy adoption does not create a new Code/App task.

---

## Owner decision — one shared repository brain for all three workspaces — 2026-11-29

- The owner requires all durable JE Cooler project memory to be saved in the complete canonical repository, not left only in one private chat transcript or assistant recollection.
- Diskusi, Eksekusi Code and Eksekusi Build App remain distinct execution roles but use the same persistent repository memory on `main`. Chat transcripts are not shared; the active checkpoint and canonical subject/ledger files are the handoff.
- The required common load is `00_WORK_STATUS.md`, `MASTER_PROMPT.md`, the bounded active `CHAT_TRANSFER.md` checkpoint, `MEMORY_INDEX.md`, `PROJECT_STATE.md` and `HANDOVER.md`, then task-specific subject references and live evidence.
- `MASTER_PROMPT.md`, `MEMORY_INDEX.md`, `CHAT_TRANSFER_PROMPTS.md`, `CHAT_TRANSFER.md`, `PROJECT_STATE.md`, `HANDOVER.md`, `README.md`, `AGENTS.md` and the documentation-governance skill/mirror were aligned to this model. Prompt 1's erroneous `WORKSPACE = CODE_FULL` status instruction was corrected to `DISKUSI`.
- Durable project facts, decisions, constraints, work scopes, results, failures, risks, blockers, validation/build provenance and next actions must be stored in the canonical file for their role and re-read before another workspace consumes them. Raw transcript dumps and credentials/secrets are excluded.
- This is a documentation/memory-governance change only. The Code WP-REPO-1 checkpoint remains ready and unchanged; no App/Firmware source, test, dependency, workflow runtime, Build, Release, OTA, Firebase, signing or device operation changed.

---

## Workspace synchronization decision and WP-REPO-1 completion — 2026-11-29

- **Owner-approved operating model:** Diskusi is the sole planning/decision authority. The three chats share GitHub memory/checkpoints, not transcripts. Diskusi records a complete bounded task in the active CHAT_TRANSFER.md checkpoint; the owner then sends only the corresponding short command. No WP identifier or extra task text is required in the execution command.
- **Code dispatch:** exactly one WP marked `READY_FOR_EXECUTION_COMMAND` may be consumed by one `@Thinking Eksekusi Code!` command. If none or multiple are marked ready, stop and return to Diskusi. After completion, execution records the next candidate as `DRAFT — DISKUSI DECISION REQUIRED` and stops.
- **Build dispatch:** exactly one `BUILD_APP_TASK` marked `READY_FOR_BUILD_COMMAND` may be consumed by one `@Thinking Eksekusi Build App!` command. No Build task is currently ready; Build App #174 remains the latest recorded release.
- **WP-REPO-1 — Repository Hygiene & Documentation CI:** COMPLETED. Its implementation scope, exact-SHA CI evidence, failure repair and one-WP stop outcome are recorded in the active checkpoint. No next Code WP has been selected; the next candidate is DRAFT — DISKUSI DECISION REQUIRED.
- This synchronization is documentation-only. It does not change source, tests, dependencies, workflow runtime, App behavior, Firmware, BIN, BLE/P1, OTA, Firebase, signing, APK/Release, flashing or device state.

---


## WP-REPO-1 — REPOSITORY HYGIENE & DOCUMENTATION CI — COMPLETED — 2026-11-29T12:31:48.079+07:00

- **Scope:** added a standard-library-only checker for tracked repository-local Markdown links and heading fragments, deterministic unit fixtures, a read-only main-push workflow, and a Kotlin Gradle local-data ignore rule. No App/Firmware runtime or release behavior changed.
- **Exact implementation commits:** initial implementation 382fc519defce13ef6a2cd5e720cd9d57ba3ce98; evidence-based parser/test repair 08adb285fdec12d8128cff909609acba9398c396. Both are direct-main commits with expected-HEAD protection.
- **Changed implementation paths:** .gitignore; scripts/check_markdown_links.py; scripts/test_check_markdown_links.py; .github/workflows/documentation-validation.yml. Their exact blob SHAs and full outcomes are in CHAT_TRANSFER.md.
- **Validation Only workflow compatibility:** existing jexfyz-app-validation.yml and guarded jexfyz-app-build-trigger.yml were inspected and left unchanged. Documentation CI uses contents: read, pinned checkout, no secrets/write permission, bounded concurrency/timeout and no publishing operations.
- **First hosted attempt:** Documentation Validation run #1 / 46228927649, exact initial implementation SHA 382fc519defce13ef6a2cd5e720cd9d57ba3ce98, terminal FAILURE. The 18/18 tests passed; scan found one parser false positive on Flutter Text notation in immutable APP_BUILD_REPORT.md. The report was not changed.
- **Repair and final exact-SHA evidence:** run #2 / 46229235677 / job 141241094726, exact source/test/workflow SHA 08adb285fdec12d8128cff909609acba9398c396, terminal SUCCESS. Hosted logs show 19/19 unit tests PASS and 54 tracked Markdown files scanned with zero broken local paths or heading fragments.
- **Local checks:** Python bytecode compilation PASS; unit tests 19/19 PASS; YAML parse/workflow security review PASS; git diff --check PASS; root and Android Kotlin Gradle ignore checks PASS. Local full-repository link scanning was NOT RUN because the scratch workspace lacked the full tracked Markdown corpus; hosted CI completed that acceptance.
- **Final implementation tree:** ce30ad6a1f45b248eb99d03ef88f7774e6c500c7; 189 recursive entries / 142 blobs / 47 tree nodes; truncated=false. No App package was built. No Build App, Firmware/BIN, BLE/P1, OTA, Firebase production, signing, flashing or device operation occurred.
- **Disposition:** WP-REPO-1 COMPLETED. The inventory below is reconciled to the 142 live tracked blobs. No subsequent WP is started or self-authorized.

---
## WP-REPO-0 — DOCUMENTATION CLEANUP — COMPLETED — 2026-11-29

- **Scope:** owner-authorized repository documentation consolidation, link/reference verification, retention review and checkpoint. No other WP was started.
- **Live inventory:** 185 recursive entries / 139 blobs / 46 tree nodes, `truncated=false`; 54 Markdown files. The existing file inventory retains 139 unique path rows matching all 139 live blobs; no path was added, removed, renamed or moved.
- **Consolidated in place:** README.md, AGENTS.md, CHAT_RULES.md, MEMORY_INDEX.md, PROJECT_STATE.md, HANDOVER.md, BUILD_NOTES.md and SKILLS_INDEX.md. CHAT_TRANSFER.md now contains one active WP-REPO-0 checkpoint.
- **History ownership:** APP_BUILD_REPORT.md remains unchanged and authoritative for all attempt-level Build/Validation evidence. BUILD_NOTES.md now contains only the current package baseline and guarded procedure. CHANGELOG.md received this dated entry; previous entries remain intact.
- **Retention:** all four archive/*.md snapshots, APP_BUILD_REPORT.md, CHANGELOG.md and all Firmware/BLE/P1/safety/OTA contracts remain present. No archive, ledger, protected reference or source path was moved, renamed or deleted.
- **Link review:** relative Markdown links in every revised entrypoint, state/handover, skills and Build procedure file were checked against the live recursive tree before commit; no missing internal targets were found. Existing paths remain stable, so no inbound link required modification.
- **Protected boundary:** no executable App/Firmware source, tests, dependency, configuration, workflow, BIN, P1 wire/security, OTA behavior, Firebase production, signing, APK/Release, flashing or device operation changed or ran.
- **Acceptance:** all modified documents, retained file SHAs, exact commit and final tree were read back and verified. The complete 139-path inventory still matches the final live tree.

---

## Post-WP10 Firmware safety/security review — Diskusi — 2026-11-29

- Reviewed active `firmware/JEXFYZ-V7.2.ino` at blob `842e2a3952739001b232a3d9e327c592ff9a6b5a`, Firmware contract tests, current OTA/BLE/voltage notes and official Espressif ESP32-C3 Secure Boot/OTA semantics.
- **High-priority source-level gaps recorded:** BLE encrypted Just Works bonding + `SYNC_READY` does not establish official-App identity; Online OTA uses `cloudClient.setInsecure()`; Local OTA relies on a fixed source-defined SoftAP passphrase without separate HTTP authentication; the sketch does not provide a signed-manifest/hash check or semantic anti-rollback rule; device Secure Boot/eFuse state is unknown.
- **High-priority thermal gap recorded:** rapid Hotside-rise/rate-of-rise shutdown remains an owner requirement but is absent in V7.2. Peltier interlock checks logical `fanOn`, not physical fan RPM/airflow; no tach input was found in the sketch. NTC model/divider/placement calibration and independent thermal cutout are not evidenced in the repository.
- **Additional verification risks:** commanded voltage/Fan/Peltier states are not independently measured rail/current/RPM feedback; OTA safe-output state disables both Fan and Peltier while normal NTC scheduling is pre-empted; Local OTA hard-limit clock is based on SoftAP startup rather than first interaction; two reset incidents remain without captured reset diagnostics; no Arduino Core 3.3.7 compile, BIN provenance, eFuse report or physical test is available.
- **Strengths preserved:** invalid NTC forces Peltier OFF/Fan 100%/Adaptive OFF/safe 5V; absolute Hotside threshold and manual re-arm behavior; fail-closed persistent Voltage Lock; 200ms selector break-before-make, 1s guard and active-only Peltier soft-start pause/resume; cooperative loop; URL/redirect/size/stream/image checks and OTA recovery sequence.
- **Test limitation:** `test/firmware_qc_contract_test.dart` is an App-side Flutter source-contract test that reads Firmware source text; it is not a C++ firmware compile or runtime test. It also pins the current SoftAP password constant and should be reviewed when an authorized security design changes that interface.
- **Disposition:** documentation-only review. No Firmware source, BIN, Firebase, OTA, BLE protocol, App source, tests, workflow, signing material, flash or physical-device operation changed. OTA and Firmware protections remain in force; WP0–WP10 App sequence stays closed. See `FIRMWARE_NOTES.md`, `OTA_PROTECTION.md`, `BLE_APP_AUTH.md` and `firmware/FIRMWARE_TECHNICAL_REFERENCE.md` for detailed findings.

## Latest CODE_FULL checkpoint — WP10 FINAL CLOSURE COMPLETED — 2026-11-29

**Disposition: WP10 COMPLETED.** The explicit owner command authorized this one final work package only. No subsequent WP was started.

- **Live repository baseline at WP10 preflight:** canonical `TenzoNkz/JEXFYZ-App`, branch `main`; preflight HEAD `98c4273e688aa4902c9e11a0a1815c5c451826c7`; recursive tree `251e88b0251efbe90850aea2763591106a520349`; 185 entries / 139 blobs / 46 tree entries; `truncated=false`.
- **Inventory closure:** `REPOSITORY_UPGRADE_PLAN.md` has 139 unique tracked-blob dispositions for all 139 live blobs. Comparison found no missing, stale or duplicate paths. Protected asset/security items remain explicitly protected/blocked; no asset, BLE identity/security, Firmware or OTA scope was changed.
- **Current source/test validation:** Validation Only #339 / run `46127470525` / job `140925152695`, exact source/test SHA `c6206989cb0e30c94578c95b4d9c13bde5d36d71`, terminal SUCCESS: locked dependencies PASS; Dart formatter 63 files / 0 changed; analyzer 157 info / 0 warnings / 0 errors; Flutter suite 362/362 PASS. Comparing that tree with the WP10 preflight tree found only 11 Markdown files changed; all 139 code/test/config/workflow/asset blob paths remained identical. The #339 result therefore still validates the live App source and tests exactly.
- **Formatter side effects:** all 12 paths from the historical Validation Only #72 formatter patch were individually re-opened at current live blobs, reconciled to their inventory dispositions and reviewed for source/test intent and relevant comments. No semantic correction was justified and no Dart file was edited in WP10.
- **Test-quality review:** `test/widget_test.dart` has 120 test declarations (17 widget tests and 103 regular tests), 89 source reads across 45 test bodies and 10 `containsDartFragment` assertions. These helper assertions compact whitespace and check lexical source fragments; they are not AST-aware or independent runtime behavior proofs. They are now explicitly classified as structural/source-contract coverage with the false-positive limitation retained. No assertion was weakened or removed.
- **Comment review:** targeted functional comments in the 4 formatter-touched source files and associated tests were inspected for stale versions, wrong units/timing, obsolete assumptions and unsupported runtime claims. No material correction was required. P1 V3.1/V3.2 handshake and V6.6 LED_SYNC references describe compatibility milestones, not the current Firmware version; the Firmware reference still records V7.2. No Firmware source was touched.
- **Build/release reconciliation:** Build App #174 / run `46128979174` / job `140929762652` remains terminal SUCCESS on immutable source `c1408fff0fae10bf6b98237c4485c2c5fb77c368`; `jexfyz-latest` points to that source. This is historical prior-work evidence; WP10 did not trigger Build App, rebuild, sign, publish or alter Release assets.
- **Validation recovery history:** #337 and #338 failed only because two WP9 tests were not yet in canonical Dart format; dependency resolution, analyzer and 362/362 tests passed in both. The runner's exact formatting output was applied without assertion changes; #339 then passed every gate on the final source/test SHA. This history remains visible.
- **Residual validation limits:** local Flutter/Dart/Gradle/ADB/emulator are unavailable, so local checks are BLOCKED / NOT RUN. No current-main Android/Kotlin runtime, OEM screenshot matrix, native Canvas/WindowManager runtime, SQLite v1→v2 migration fixture, or Usage Statistics 1h/6h/24h profile was run. Whole-App visual status remains **VISUAL NOT VERIFIED**; only the owner-provided Home locked-card screenshot and previously owner-accepted individual views are reviewed.
- **Hardware/security boundary:** cooler BLE discovery/session, commands, telemetry, physical Firmware interaction, thermal/electrical behavior and OTA remain **DEFERRED / NOT TESTED**. BLE identity/security remains protected/blocked pending a separate trusted design. Opaque launcher-icon alpha and uninspected cooler-art bytes remain protected for owner review; neither asset was edited.
- **WP10 implementation outcome:** documentation/status/handover reconciliation only. No App source, tests, dependency, workflow, Firmware, BIN, P1 wire/security, OTA, Firebase production, signing material, APK, Release/tag/asset, flash or device operation changed. Since the diff is Markdown-only and the Validation Only workflow path filter excludes Markdown, no new Validation Only run was triggered; #339 remains applicable to the unchanged exact source/test tree.
- **Next package:** **NONE within the WP0–WP10 App rework sequence.** WP10 is the final package and is COMPLETED. Any new work outside this completed sequence requires a fresh owner command in its proper workspace.

---

## Previous WP9 checkpoint — SOURCE/TEST COMPLETED / HOME SCREENSHOT REVIEWED — 2026-11-29

- **WP9 implementation and Flutter regression:** COMPLETED / VERIFIED CI. The owner accepted the current App build/visual stage. The locked-card screenshot supplied after the change is reviewed; no Connect/Hubungkan CTA is visible and the Home top-left Bluetooth control remains. This supersedes the historical pre-Build #174 screenshot-waiting checkpoint below.
- **Exact source/test SHA:** `c6206989cb0e30c94578c95b4d9c13bde5d36d71`; Validation Only #339 / run `46127470525` / job `140925152695`, terminal SUCCESS: locked dependencies PASS; formatter 63 files / 0 changed; analyzer 157 info / 0 warnings / 0 errors; Flutter suite 362/362 PASS. The prior #337/#338 runs failed only formatter gates and were repaired with exact canonical formatter output.
- **Implementation:** commit `62a89aa3602575062f268c4823a186f034faf9ec` removes the disconnected-state Connect CTA and injected callback from `JexDashboardLockedMenu`. The card is informational. Home's top-left Bluetooth remains the entry point to the existing guarded manual Connection flow. Connection sheet, Settings > Bluetooth, BLE/session ownership, lock precedence, blur/dim, pointer blocking and semantics exclusion are preserved.
- **Regression coverage:** `test/dashboard_display_menu_test.dart` checks no Connect/Hubungkan action in EN/ID, lock panel visibility, pointer blocking and semantics exclusion across 350/420 dp × EN/ID × Light/Dark. `test/widget_test.dart` preserves the Home-to-manual-Connection contract and confirms the top-left Bluetooth callback.
- **Repository inventory at the WP9 checkpoint:** 185 entries / 139 blobs / 46 trees, `truncated=false`; this register contains 139 unique live paths. WP10 subsequently re-enumerated this tree and completed the 139/139 disposition reconciliation recorded above.
- **Build App #174:** terminal SUCCESS; Issue #51; Actions run `46128979174` / job `140929762652`; immutable source SHA `c1408fff0fae10bf6b98237c4485c2c5fb77c368`. Validation #339 source/test and built release source differ only by documentation/status commits. Release tag `jexfyz-latest`; APK SHA-256 `dc5576c0018175878ef708721ebcb77098cd1ab03c742be7a0cbe616d5c58288`; source ZIP SHA-256 `5ed5e3dd18e6fc7bf42aae3b5c5dbe9ddaaad6fa0602a7889efdf85c66805968`. Build, packaging, V1/V2/V3 signature, pinned-certificate and fresh-download verification gates passed. Native `:app:testDebugUnitTest` was NO-SOURCE.
- **Updated Home screenshot:** owner supplied a 691 × 1536 px screenshot, English / Light / disconnected. The informational lock card has no Connect/Hubungkan CTA and top-left Bluetooth remains visible. The owner identifies it as the latest App; Build #174 is the latest repository Release. Exact screenshot-to-package identity is owner-attributed rather than embedded in the image.
- **Visual acceptance boundary:** the owner accepts the current stage with the screenshot coverage available. This image does not independently show all five Dashboard tabs, Settings subpages, Usage Statistics, further dialogs/sheets, Floating Monitor configuration or native Canvas/WindowManager overlay. Record these as outside the current screenshot evidence; do not claim they were individually reviewed. The earlier owner-accepted views remain evidence only for the surfaces they show.
- **Physical-device boundary:** cooler BLE discovery/session, commands, telemetry, Firmware interaction, thermal/electrical performance, OTA and physical operation remain **DEFERRED / NOT TESTED** until the cooler is available. The owner explicitly intends to provide a physical connection demonstration later. No physical pass is inferred from CI, APK signatures or screenshots.
- **WP9 disposition:** source/test implementation, current-stage owner visual acceptance and the requested Home locked-card screenshot review are complete. No additional WP9 UI change is indicated by the submitted image. Unshown screens and physical hardware remain recorded limitations, not silently converted into passes.
- **Next package:** **WP10 — Final closure**. Its defined scope is to reconcile all live file dispositions, comments, formatter deltas, tests, full diffs, commits, exact-SHA Validation Only, residual risks, platform evidence and durable handoff. It can be performed without the cooler if hardware/BLE remains explicitly deferred/not tested and final closure is limited to the App code/repository stream. WP10 is now COMPLETED as recorded in the latest checkpoint above; this prior readiness note is retained only as history.

## Historical WP9 screenshot-matrix blocker — PRE-BUILD #173 OWNER ACCEPTANCE — 2026-11-28

- The fresh `@Thinking Eksekusi Code!` command authorized exactly WP9. WP8 remains COMPLETED; WP9 is BLOCKED, not COMPLETED; WP10 has not started.
- App source/test SHA `048c22ba4722848b962dc58d5b3e9dc7fe994961` is verified by Validation Only #327 / run 46113283625 / job 140881362489 terminal SUCCESS: locked dependencies PASS, formatter 62 files / 0 changed, analyzer 159 info / 0 warnings/errors, Flutter suite 359/359 PASS. Ten subsequent commits to main are documentation-only; there are no source/test changes in this WP9 attempt.
- Partial existing widget coverage: Home 350/420-dp × EN/ID × theme; Temperature 360/420-dp accessibility × EN/ID × Light/Dark; LED controls 350-dp Light/EN + 420-dp Dark/ID; Floating Monitor settings 350/420-dp × EN/ID × Light/Dark. Flutter widgets/semantics are not Android/OEM screenshots.
- No screenshot/golden files are tracked; image files are only cooler/logo/icon artwork. Build #167's old Home-only screenshot has incomplete metadata. Current `jexfyz-latest` Release uses older source `67ff49fdb566a2fa7748e32e5207217c8e4b98b7` and cannot qualify as current evidence.
- Local Flutter/Dart/Gradle/ADB/emulator and Android SDK are unavailable; Validation Only is Flutter-only. Actual Android/OEM screenshots and native Floating Monitor Canvas/WindowManager capture remain NOT RUN. Outcome is **VISUAL NOT VERIFIED**.
- No source/test/inventory paths changed; recursive tree remains 184 entries / 138 blobs / 46 trees, `truncated=false`; the per-file register remains 138 unique live-blob dispositions. Do not add a fabricated visual disposition or claim the WP9 matrix passed. Unblock requires the exact-SHA screenshot matrix and metadata recorded in `CHAT_TRANSFER.md` and `DESIGN_NOTES.md`, followed by a fresh owner command to resume WP9.

---

## Latest WP8 checkpoint — Floating Monitor boundary COMPLETED / Validation Only #327 exact source/test SHA — 2026-11-28

- Fresh `@Thinking Eksekusi Code!` authorized exactly WP8. The validated source/test SHA is `048c22ba4722848b962dc58d5b3e9dc7fe994961`; Validation Only #327 / run 46113283625 / job 140881362489 terminal SUCCESS.
- CI: locked dependencies PASS; formatter 62 files / 0 changed; analyzer 159 info, zero warnings/errors; Flutter suite 359/359 PASS.
- New Dart modules isolate immutable models, process-local state, secure config persistence, typed MethodChannel transfer and stateless Flutter Settings presentation. Controller keeps permission/lifecycle/runtime confirmation; AppBootstrap explicitly publishes restore; Dashboard remains sole BLE/GATT/P1/session/telemetry owner and captures selected locale in its telemetry value.
- Schema v2/v1 metric mapping, storage keys, six IDs, size/opacity contract, existing channel/method/JSON payload and native lifecycle remain unchanged. Native Kotlin/Manifest hashes are unchanged from WP8 baseline; no native recovery or renderer changes.
- Earlier #324–#326 validation failures were repaired without weakening gates; #327 is the final exact-SHA success.
- Exact tree at validation: 184 recursive entries / 138 blobs / 46 trees, `truncated=false`. The File inventory below now has 138 unique dispositions matching all 138 live blobs.
- Local Flutter/Dart/Gradle/ADB BLOCKED / NOT RUN; Android/Kotlin build, native renderer runtime/device and Android/OEM screenshots NOT RUN. Whole-App visual remains **VISUAL NOT VERIFIED**. No App package was built.
- **Next pending WP9 — visual/regression evidence — WAITING_OWNER** for a fresh explicit `@Thinking Eksekusi Code!` command.

---

## Latest WP7 checkpoint — Usage Statistics static audit COMPLETED / Validation Only #303 exact source/test match — 2026-11-28

- WP7 was the one package authorized by the fresh 2026-11-28 `@Thinking Eksekusi Code!` command. The live Usage Statistics source/test and relevant Dashboard callsite were reviewed; no production source, test, schema or workflow change was justified.
- Exact current blobs: `lib/usage_statistics.dart` `3ec69d21305226bf06983b86dc4ef6b330dd4163`; `test/usage_statistics_test.dart` `ca3ba978d750bd9c33fe5584e9ae2d24f981640f`; `lib/main.dart` `68c3d2b0dc5307ea5c9496d67a9c8851a49846f3`. They match Validation Only #303's validated source/test SHA `6bdb6cc6d712120bb7afa1bd3d4ba4f31e733a0`.
- #303 / run 46107526220 / job 140863506688 terminal SUCCESS: locked deps PASS, formatter 57/0, analyzer 159 info / 0 warnings/errors, Flutter suite 358/358 PASS.
- Reviewed schema v2/v1→v2 sparse sample migration, 30-day retention, raw 1-Hz samples, session/timestamp semantics, HOT-only P1 freshness, explicit null gaps, gap-safe decimation and 64+8+1 queue; reviewed 29 Usage Statistics test cases.
- Tree/register: 179 entries / 133 blobs / 46 trees, `truncated=false`; 133 unique register rows map to all live blobs. Local Flutter/Dart/Gradle/ADB BLOCKED / NOT RUN; SQLite runtime migration and 1h/6h/24h profile NOT RUN; whole-App visual NOT VERIFIED. No App package built.
- **Next pending WP8 — Floating Monitor boundary — WAITING_OWNER** for a fresh explicit `@Thinking Eksekusi Code!` command.

---

## Latest App checkpoint — WP5 Control/Adaptive/LED accessibility review / Validation Only #303 SUCCESS — 2026-11-28

- **Validated App source/test SHA:** `6bdb6cc6d712120bb7afa1bd3d4ba4f31e733a0d`. Validation Only #303 / run `46107526220` / job `140863506688`, terminal SUCCESS on that exact source SHA: locked dependencies PASS, read-only Dart formatter PASS, Flutter analyzer PASS, full Flutter suite **358/358 PASS**. Main's subsequent `c7a2f19b46656ee1d69caf468c05dc578a879636` commit was a documentation-only `00_WORK_STATUS.md` update; #303 does not validate later documentation commits as source changes.
- **Current recursive tree:** 179 entries / **133 tracked blobs** / 46 trees, `truncated=false`. The inventory below now contains 133 live-path dispositions plus 12 non-file skill metadata labels (145 unique rows total); no live blob path is missing, stale or duplicated after the two new accessibility test rows are added.
- **Changes since Validation Only #293:** 11 commits advanced the App source. The current delta includes LED mode-navigation accessibility, Adaptive Lock Voltage inactive-state copy, Temperature 350/420-dp and EN/ID accessibility coverage, and Floating Monitor size/opacity slider semantics.
- **WP5 component evidence:** `JexDashboardToggle` exposes known/unknown, enabled, toggled and tap semantics; `JexAdaptiveProfileChoice` exposes selected/disabled semantics. `test/dashboard_control_components_test.dart` exercises those shared components. `test/dashboard_display_menu_test.dart` checks disconnected submenu blocking/Connect, Adaptive lock copy and telemetry-confirmed 5V copy.
- **LED evidence:** `test/led_controls_accessibility_test.dart` checks localized Previous/Next LED mode buttons, enabled/disabled action semantics, 48×48-dp target geometry, callbacks and the 350-dp Light/English and 420-dp Dark/Indonesian cases. Firmware-phase synchronization and reduced-motion scheduling remain source contracts; this is not physical LED/device validation.
- **Floating Monitor evidence:** `test/floating_monitor_accessibility_test.dart` covers localized Size/Opacity slider labels, formatted values, slider actions and target height. The source uses `MergeSemantics`, a localized `Semantics(label: ...)`, and `semanticFormatterCallback`, keeping the visible label/value out of duplicate screen-reader announcements. Validation Only #302 was terminal FAILURE (formatter plus one Floating Monitor accessibility test); #303 is the current terminal SUCCESS after the subsequent test/source revision.
- **New static WP5 finding — P2 accessibility candidate:** in `lib/dashboard_control_tabs.dart`, the Control Fan Speed slider and LED Brightness slider do not currently apply the localized label/value semantics pattern used by Floating Monitor. Their visible labels/value text are siblings of the Slider; no local `MergeSemantics`, `Semantics(label: ...)` or `semanticFormatterCallback` appears at either callsite. This is a **STATIC SOURCE CHECK**, not a runtime screen-reader observation. Candidate scope: expose localized Fan Speed/Brightness names and formatted percentage values, preserve existing enabled gates/ranges/callbacks, and add semantics tests for enabled/disabled states and EN/ID.
- **Adaptive integration coverage remains open:** component-level profile semantics and the locked-menu overlay are tested, but the complete Dashboard Adaptive tab combinations (connected/disconnected, runtime outputs known/unknown, Adaptive active/transitioning, and synchronized Lock Voltage on/off) are not yet demonstrated by a focused screen-level matrix. Add tests only around existing state/callback gates; do not move command or BLE ownership.
- **Product truth review point, not a confirmed defect:** the Control Fan Speed readout currently falls back to OFF when disconnected or `runtimeOutputsKnown == false`. `APP_NOTES.md` requires unknown physical state not to imply ON/OFF, while earlier Control-tab notes also preserve a disabled OFF-looking fallback for switch rows. Resolve whether this specific numeric Fan Speed readout needs an unknown `--` presentation before changing it; do not silently alter the visual contract.
- **Evidence boundary:** source inspection and hosted Flutter CI only. No test/build command was run in this DISKUSI session; no Android/Kotlin build, actual Android/OEM screenshot, physical BLE/device or LED-output test was performed. Whole-App visual acceptance remains **VISUAL NOT VERIFIED**. No Build App, Release, Firmware/BIN, Firebase, OTA, flash or device operation was triggered.
- **Next action:** move the bounded WP5 accessibility work to the separate Eksekusi Code workspace: label the two Dashboard sliders and add focused semantics/gating tests for Control/Adaptive/LED, preserving all current command, P1, telemetry, safety and visual contracts. This recommendation is not an implementation action in DISKUSI.

## Historical checkpoint — Validation Only #258 SUCCESS (superseded by #261 and #263)

- Current live `main` HEAD: `437e8cab350f98d8b3693aa4e53430e01e24aa2b`. App source/test commit validated at `29fff74a9f95658be47369ce0c86013ab40fddbc`; the subsequent HEAD commit is documentation-only (`00_WORK_STATUS.md`).
- Live recursive tree: **172 entries / 126 blobs / 46 trees**, `truncated=false`. The reconciled register below contains **126 unique rows for 126 tracked blobs**, with zero missing, stale or duplicate paths.
- Validation Only #258 / run `46066693702` / job `140733610643`, exact App source SHA `29fff74a9f95658be47369ce0c86013ab40fddbc`, terminal SUCCESS: locked dependencies PASS; formatter **50 files / 0 changed**; analyzer PASS with **139 info-level diagnostics and zero warnings/errors**; full Flutter suite **330/330 PASS**; summary SUCCESS.
- WP3 batch: `3c49ceb86cfa168aca1444cd1c9e5a218891955d` extracts the pure pre-session P1 command write gate; Dashboard remains the only GATT/session/ACK/telemetry/command owner. `d0b1e63b28d073c720d7860fda6c7a5aa8c7bd65` was not clean under formatting; `29fff74a` applies canonical Dart formatting and is the validated source.
- WP0 source review completed this session for Home, Temperature, Control/Adaptive/LED, shared control widgets, lock menu, Settings pages, App bootstrap/preferences and Floating Monitor Flutter configuration/bridge/lifecycle. Review evidence distinguishes source checks from rendered/device validation.
- Review gaps remain explicit: full Dashboard `main.dart` content/ownership audit; broad widget-test body review and screen matrix; complete Usage Statistics audit and 1h/6h/24h profiling; full design-token role classification; Floating Monitor Flutter/native lifecycle split; screenshot/Android/OEM evidence; final WP10 closure.
- Evidence limits: local Flutter/Dart/Gradle/ADB unavailable. Hosted Validation Only #258 is executed CI, not an App Build. No Android/Kotlin compile, actual screenshot/device operation, SQLite v1→v2 runtime fixture or performance profile. Whole-App visual result **VISUAL NOT VERIFIED**. No Build App/APK/sign/release, Firmware/BIN, P1 wire/security, OTA, Firebase production, flashing or device operation.

## Historical checkpoint — WP4 semantic tests + Home NOTIFY / Validation Only #265 SUCCESS — 2026-11-28

- **Current exact App source/test SHA:** `c655234c7c91070d924743864cc6b327d4c07e1d`. Consult `00_WORK_STATUS.md` for the live branch tip because documentation-only checkpoints may advance `main`. The exact parent test SHA `80be633b0732758c9caa058319b1d2e2713af0f8` is the input to Validation Only #264.
- **Recursive tree:** 175 entries / **129 blobs** / 46 trees, `truncated=false`. The register contains **129 unique dispositions for all 129 live paths**, with zero missing, stale or duplicate entries.
- **Latest Validation Only #265:** run `46070276225` / job `140745286582`, exact SHA `c655234c7c91070d924743864cc6b327d4c07e1d`, currently IN_PROGRESS. It includes the canonical-format-only follow-up for the Home NOTIFY widget assertion. Do not claim PASS until terminal SUCCESS.
- **Validation Only #264:** run `46069997105` / job `140744382071`, exact source/test SHA `80be633b0732758c9caa058319b1d2e2713af0f8`, terminal FAILURE due solely to formatter reporting one changed file (`test/widget_test.dart)); dependency resolution, analyzer, and all **340 tests** passed. Commit `c655234...` applies the exact canonical formatter output with no assertion changes; #265 verifies it.
- **Validation Only #263:** run `46069705593` / job `140743435177`, exact SHA `fafbe1072e76bb007bb3e2012566cef2aeec88f2`, terminal SUCCESS: dependencies PASS; formatter 53 files / 0 changed; analyzer 139 information-level diagnostics with zero warnings/errors; Flutter suite **340/340 PASS**; summary SUCCESS. This validates the four runtime design-token contract tests.
- **Validation Only #262 history:** run `46069453714` on `eb8d338...` failed only because the read-only formatter requested canonical wrapping for the new token test; analyzer passed and all 340 tests passed. `fafbe107...` applied exact formatter output without changing assertions; #263 verified it.
- **WP3 command gate:** owner commit `fa8a74a77815857869cdb799b1863891e93e4cab` adds the existing P1 pre-session readiness condition to the queued phone-battery heartbeat path. The heartbeat waits for BLE ready, RX present and P1 session readiness; queue serialization and the existing 1-Hz cadence remain. P1 payload and framing are unchanged.
- **WP3 telemetry parser:** owner commit `9e74fe9a1fe7a381058b6b78e32776b53f97ede6` extracted the existing first-colon key/value parse into pure `P1TelemetryContract.parseLine`. ACK routing still occurs before parser calls; sync snapshot commit, live telemetry commit, SYNC/SYNC_READY and physical-state authority remain Dashboard-owned. No new frame decoder, ACK owner, transport or protocol vocabulary was introduced.
- **WP0 review:** source review covers Dashboard ownership and major Home/Temperature/Control/Adaptive/LED routes, Settings/bootstrap/preferences, Floating Monitor Flutter bridge/config/runtime, Usage Statistics recorder/storage/session/freshness/decimation/queue/chart paths, and targeted tests. `test/widget_test.dart` has 117 top-level cases (14 widget + 103 regular), 84 source-file reads in 45 test bodies and 10 `containsDartFragment` calls; broad per-test brittleness review remains open. Its latest edit adds a runtime assertion for disconnected Home NOTIFY.
- **WP4 token audit:** existing Flutter tokens alias `ColorScheme` surface/foreground/accent/error roles and preserve fixed 360×420 Dashboard geometry. `jexCanvas` currently aliases `surface`, as does `jexSurface`; no independent canvas role exists. Home/Control and Connection keep metric/status-specific values, while Settings uses `JexSemanticColors` and Flutter Floating Monitor uses Material roles. Android Floating Monitor is a separate WindowManager Canvas/Paint renderer. The four-test `jex_design_tokens_test.dart` suite is VERIFIED by #263. No token/palette production change is justified until semantic roles, consumers, Light/Dark and accessibility impact are mapped.
- **Home NOTIFY recheck:** Build #167 screenshot notes are historical and do not identify the current exact source SHA. Current source gates error/warning status on `connected`, selects neutral info while disconnected and supplies #475467 Light / #B8C1CC Dark foregrounds. The new widget assertion is under CI #265. Source-level review supersedes the stale screenshot candidate as a current source defect; visual acceptance remains NOT VERIFIED.
- **Usage Statistics static audit:** `lib/usage_statistics.dart` reviewed across the full source for schema-v2 and v1→v2 migration shape, 30-day retention, session semantics, HOT-only coverage, explicit null gaps, gap-safe decimation, chart rendering and bounded queue behavior. No schema edit or optimization was made. Runtime migration fixtures and 1h/6h/24h performance profiles remain NOT RUN.
- **Open WP0/WP4–WP10:** detailed Dashboard decomposition/content decisions; source-test assertions that could be brittle or false-positive; semantic-token role/consumer classification; screen refinements and accessibility/localization matrix; Floating Monitor Flutter/native lifecycle evidence; rendered screenshot/Android/OEM validation; final WP10 closure.
- **Evidence limits:** local Flutter/Dart/Gradle/ADB unavailable, so local checks are BLOCKED / NOT RUN. #263 validates token tests on the parent source; #265 is pending for the new NOTIFY widget assertion. Neither is Android/Kotlin compilation or screenshot evidence. Whole-App visual result **VISUAL NOT VERIFIED**. No App Build/APK/release/signing, Firmware/BIN, P1 wire/security, OTA transport/recovery, Firebase production, flashing or device operation.

## Latest live inventory — WP4 semantic canvas contract verified / Validation Only #267 SUCCESS — 2026-11-28

- Tested App source/test SHA: f69bc4915f946c7e1dfca1c545ded6e102eea3e7; source fix 1a004c08fee6d39ec2d7e0eca9534277e39d67fc and canonical-format follow-up f69bc4915f946c7e1dfca1c545ded6e102eea3e7.
- Recursive inventory: 175 entries / 129 blobs / 46 trees, truncated=false. The register has 129 unique dispositions for all 129 tracked blob paths; no missing or duplicate tracked paths. Twelve skill metadata rows are not repository blobs.
- Validation Only #267 / run 46070875101 / job 140747239194, exact SHA f69bc4915f946c7e1dfca1c545ded6e102eea3e7, terminal SUCCESS: locked dependencies PASS; formatter 53 files / 0 changed; analyzer 139 info-level diagnostics, zero warnings/errors; full Flutter suite 340/340 PASS; summary SUCCESS.
- WP4 scope: lib/jex_design_tokens.dart adds JexThemeSemanticRoles.jexCanvas => ThemeData.scaffoldBackgroundColor, removes the duplicate ColorScheme canvas alias and changes JexSemanticColors.from(ThemeData); lib/app_settings.dart and four Settings semantic-color callsites pass ThemeData; test/jex_design_tokens_test.dart and test/widget_test.dart verify a distinct canvas on custom ThemeData and all Default/Light/Dark App presets.
- Design decision: use the existing scaffold background rather than keep the duplicate surface alias or introduce an unapproved palette value. No production widget consumes semantic.canvas; no current pixels are intentionally changed. Palette HEX, presets, Home composition, 360×420 canvas, DPI scaling, touch targets, hardware status colors and native renderer remain unchanged.
- CI recovery: #266 on 1a004c0 failed only formatter; dependencies/analyzer and 340/340 tests passed. f69bc49 applies exact CI formatter output; #267 verifies the resulting SHA.
- Home NOTIFY: Validation Only #265 / run 46070276225 on c655234c7c91070d924743864cc6b327d4c07e1d, terminal SUCCESS.
- Test review: widget_test.dart has 117 top-level cases (14 widget +103 regular), 84 source reads across 45 bodies and 10 whitespace-only containsDartFragment calls; assertion brittleness remains open. Usage Statistics test suite contains 29 tests.
- Usage Statistics source review covers schema v2/v1→v2 migration design, 30-day retention, session/timestamp semantics, HOT-only freshness, null gaps, gap-safe decimation and bounded 64+8+1 queue. Runtime migration fixture and 1h/6h/24h profiles remain NOT RUN.
- Open: role-based typography/spacing/shape classification; Dashboard decomposition; WP5–WP9 screen refinement; native overlay lifecycle; Android/OEM screenshot matrix; WP10 closure.
- Evidence: local Flutter/Dart/Gradle/ADB absent (local checks BLOCKED / NOT RUN). #267 is hosted Flutter validation, not Android/Kotlin/device proof. Whole-App visual status VISUAL NOT VERIFIED. Protected scopes remain untouched.

# JE X FYZ / JE Cooler — Repository File-by-File Upgrade Register

Last inventory snapshot: 2026-11-28 (Asia/Jakarta). Authority: `MASTER_PROMPT.md`.

## Purpose and completion rule

This is the single file-level inventory and rolling review register for the canonical repository `TenzoNkz/JEXFYZ-App`. Its purpose is to ensure every tracked file is consciously reviewed and either improved when justified or explicitly retained as verified/protected/immutable.

**"All files reviewed" does not mean "all files modified".** No file may be changed merely to create activity. A file that already meets its contracts must be recorded as `KEEP / VERIFIED`; a protected file must be respected; historical evidence must remain intact. Never mass-rewrite files without a file-level reason and acceptance test.

## Baseline inventory evidence

- Repository / branch: `TenzoNkz/JEXFYZ-App` / `main`.
- Baseline HEAD before adding this register: `c9699c2bf9c4b5843eb28014e34c34fb436d6b15`.
- Recursive tree: 141 entries, 95 blobs, 46 trees; `truncated=false`.
- Extensions: 53 Markdown, 19 Dart, 3 workflow YML, 2 YAML, 1 Gitignore, 3 Gradle, 1 JSON, 1 ProGuard, 2 XML, 4 Kotlin, 3 PNG, 1 properties, 1 Firmware INO and 1 lockfile.
- This inventory is **path-complete, not content-audited**. Except for files explicitly reviewed in a linked work-package note, all rows begin with CONTENT REVIEW PENDING.

## HISTORICAL — live inventory checkpoint after Validation Only #198 (superseded by #205)

- Validated App source: 727f30a0f0cb6bbb14921b4a9ded77b668cc0183; source root tree 2408f2e0c1f0a430ec6d548081fd209c86452a3c; recursive tree 166 entries / 120 blobs / 46 trees, truncated=false.
- Register reconciliation: the File inventory below contains 120 unique rows for 120 tracked blobs, with no duplicate paths. Path coverage is not proof of a full content/architecture review or WP0–WP10 completion.
- Validation Only #198: run 45986589466 / job 140463697552, exact source SHA above, terminal SUCCESS — locked dependencies PASS; Dart formatter 44 files / 0 changed; analyzer PASS (121 information-level diagnostics, zero warnings/errors under --no-fatal-infos); full Flutter tests 281/281 PASS.
- WP1 storage coverage: test/app_settings_store_test.dart adds seven plugin-mock behavior tests for AppSettingsStore load/defaults/save/firmware-notice gating and KnownCoolerStore trim/blank/save/clear. Production storage keys/defaults/schema were not changed. Secure-storage error/failure injection remains open.
- WP2/WP3: ordered bootstrap, App root, Settings presentation, P1 frame decoder, pure command contract and FIFO ACK-waiter lifecycle remain separated. Dashboard remains the only BLE/GATT/P1/session and authoritative telemetry/command owner.
- WP4: shared geometry, semantic color, typography and shape tokens exist; cross-route consumer audit and actual visual acceptance remain open.
- WP5 Batch 1: lib/dashboard_shared_components.dart extracts the established Dashboard Card and section heading as presentation-only widgets; 12 Card and 7 heading call sites in Control/Temperature use them. Widget contract test covers margins, padding, radius, semantic surface/border, shadow and heading typography. No device/session/command state moved; Validation Only #194 verifies the exact source.
- WP5 Batch 2: lib/dashboard_control_components.dart extracts _switchRow, _jexToggle and _smoothList into a state-bound presentation extension; Control and Temperature callsites use these helpers. Widget and Firmware QC source-contract tests read the correct part file. No BLE/GATT/P1/session/command owner or protocol behavior moved; Validation Only #198 verifies the exact source.
- WP0/WP4/WP5–WP10 remaining: full Dashboard/main.dart owner and content audit; remaining large-module review; cross-route semantic-token audit; WP5 screen refinement and visual evidence; WP6 Connection/Settings/dialogs; WP7 Usage Statistics architecture/UI; WP8 Floating Monitor Flutter/native split; WP9 screenshots/goldens/integration/platform evidence; WP10 final file/diff/governance closure.
- Evidence limits: local Flutter/Dart/Gradle/ADB unavailable. Android/Kotlin compile, Android/OEM screenshots/device behavior, SQLite v1→v2 runtime fixture and 1h/6h/24h performance profiles remain NOT RUN. Whole-App visual result remains VISUAL NOT VERIFIED. Build #167 remains the latest published package on immutable source 0dd96228d33b08c66e736ae91a8a6c3e5c3ddb81; current main is not packaged.
- Scope: no Build App/APK/sign/release, Firmware/BIN/P1 wire/security, OTA, Firebase production, signing material, flashing or device operation occurred.

## HISTORICAL — inventory checkpoint after Validation Only #91 (superseded 2026-11-27)

- **Current source/test HEAD:** `a91ce73d6e7cafbc5a6b04af95fa9d4455c04407`; root tree `5616dd76d1ddde85ed4ffdba506bf03f1abbee3a`; recursive inventory **146 entries / 100 blobs / 46 trees**, `truncated=false`.
- The new App modules `lib/home_notify.dart` and `lib/led_controls.dart` are included and have file-level dispositions below. All 100 tracked paths now have explicit dispositions; this is not proof that every content audit or WP0–WP10 implementation gate is complete.
- **Validation Only #91:** run `45873143183` / job `140093397714`, terminal SUCCESS on exact source/test HEAD above. Locked dependencies, formatter precheck/post-check, analyzer and Flutter tests **230/230 PASS**; analyzer emitted 107 info-level diagnostics under `--no-fatal-infos`. Formatter application/commit was skipped because the read-only formatter check was clean.
- **Interim regressions retained:** #88 failed 1/230 because the bilingual phrase scan did not include the newly extracted Home presentation module; #89 added `lib/home_notify.dart` without lowering the threshold and passed 230/230. #90 failed 1/230 because the LED picker Cancel-copy assertion still read `main.dart`; #91 redirected that unchanged assertion to `led_controls.dart` and passed 230/230.
- **Implementation commits:** Home Notification/OTA presentation extraction `ef7186ac2f8350f515d911893556c98f33b2b6bd`; localization scanner correction and #89 validation input `57b217470439be86912f3ef0dd3bf15876d04e8a`; LED controls/preview extraction `461561e24fd25518f06ee51aa86eb1dd341d0967`; LED picker test correction and current HEAD `a91ce73d6e7cafbc5a6b04af95fa9d4455c04407`.
- **Current source blobs:** `lib/main.dart` `71b06b5537ef2f36d1355a2767cbad8141a4c874` (9,735 lines); `lib/led_controls.dart` `e795122f61ca31fc814a9b4b04840332a33c980f` (965 lines); `test/widget_test.dart` `bbb327323abb7d782f4fcf3c847e045acc4d1ebd`; `test/firmware_qc_contract_test.dart` `212424531b0ca0e49b4389985187246eb0cb0cb8`; `test/localization_contract_test.dart` `30e87d63efaecedd74abd2a72db7ed813db0e8d4`.
- Build #167 remains the latest published package on immutable source `0dd96228d33b08c66e736ae91a8a6c3e5c3ddb81`; the latest source/test changes are not in that package. No Build App/APK/sign/Release, Firmware/BIN, Firebase production, OTA, flashing or physical-device operation was performed.
## HISTORICAL — direct-main checkpoint before governance batch (2026-11-27; superseded)

- **Live branch:** `main` at `10cca8e160ebd7f1d25d3af48c2d94b69b4e64a9`; GitHub reported exactly one branch and no active repository rulesets.
- **Recursive tree:** 148 entries / 102 blobs / 46 trees; `truncated=false`. This batch retires the PR-only validator and registers both `lib/jex_animated_icon.dart` and `lib/connection_sheet.dart`.
- **Direct-main CI:** one read-only Validation Only workflow runs on relevant main pushes. It does not apply formatting, upload formatter patches, push bot commits or request write permissions. Guarded Build App remains a separate manual issue/title/token release path.
- **Connection extraction evidence:** source and tests are present. Validation Only #96 ran against earlier SHA `c00b7a81d777bf98e9d57796373a4606b9aaf579`; dependency/formatter/analyzer/test steps passed, but the final summary failed because main advanced before the formatter-only commit. It does not establish a terminal pass for current main.
- Build #167 remains the latest published App package. No App Build/release, Firmware/BIN, Firebase production mutation, OTA, flashing or physical-device operation was performed.

## Latest live inventory — Home NOTIFY validated on current main (2026-11-27)

- **Live main:** `c97a2fdc2698b16339d3f03ff04d992f2a0e7848`; root tree `0fb0dc18806ca564ea937964eb9ad77dae486e3c`; 147 entries / 101 blobs / 46 trees; `truncated=false`.
- **Branch/ruleset:** GitHub returned exactly one branch (`main`) and zero active repository rulesets. No secondary branches or PRs; all project changes commit directly to `main`.
- **Register:** File inventory contains 101 unique path rows for all 101 live blobs; no missing/stale/duplicate path.
- **Validation Only:** run `45884911511` / job `140133094930`, exact source/test SHA `c97a2fdc2698b16339d3f03ff04d992f2a0e7848`, terminal SUCCESS. Locked dependency resolution, read-only formatter, analyzer and Flutter tests **233/233 PASS**; final summary SUCCESS.
- **CI shape:** main-only and read-only (`contents: read`, checkout credentials disabled, no formatter mutation or bot commit). PR validator removed. Guarded Build App workflow unchanged.
- **Home NOTIFY:** `lib/home_notify.dart` contains stateless `HomeNotifyCard` with fixed 44-dp layout. Dashboard supplies final state/copy/theme/error/warning/foreground values and retains safety/HOT-limit decisions. Tests cover disconnected and warning renders.
- **Other presentation boundaries:** `lib/connection_sheet.dart`, `lib/jex_animated_icon.dart` and `lib/led_controls.dart` are present. Dashboard retains scanner/GATT/P1/session authority.
- Build #167 remains latest published App package on immutable source `0dd96228d33b08c66e736ae91a8a6c3e5c3ddb81`. Current main source is not released. No Build App/APK/sign/release, Firmware/BIN, Firebase production, OTA, flashing or device operation occurred.


## HISTORICAL — WP3 P1 command contract extraction and clean regression formatting; superseded by Validation Only #158 (2026-11-27)

- **Live source/test checkpoint:** `main` `0448d03c39536c57ad7e8c2d36718d525d2d60fb`; recursive tree `0223c26690013fe45ec3ac521b68642f5177b7fd`, **157 entries / 111 blobs / 46 trees**, `truncated=false`. The live file register contains **111/111 unique tracked blob dispositions**; all seven paths added since the 104-blob checkpoint are now recorded.
- **Validation state:** Validation Only #148 / run `45943879592` is currently IN_PROGRESS on exact source/test SHA `0448d03c39536c57ad7e8c2d36718d525d2d60fb`. Do not mark the current P1 command-contract tests VERIFIED CI until this run is terminal.
- **Prior green evidence:** Validation Only #142 / run `45942130255`, exact SHA `03c6abe7fef1fe785ad57c8d028f0025527511f9`, terminal SUCCESS — locked dependencies, read-only formatter (33 files / 0 changed), analyzer, and **249/249 Flutter tests**. It covers the App root shell, base layout/semantic tokens, P1 frame decoder and its tests, Temperature accessibility regression, bootstrap and extracted Settings pages. This is hosted Flutter/Dart evidence, not Android/Kotlin compilation or screenshots.
- **P1 framing boundary:** `lib/p1_frame_decoder.dart` owns only a partial receive buffer and frame boundaries; Dashboard still parses ACKs, commits snapshots and gates SYNC/SYNC_READY/session readiness. The decoder is reset on a new Dashboard connection session. Existing newline framing, atomic SYNC ordering, incomplete-frame blocking and 16,000-character overflow behavior are retained and covered by pure tests.
- **P1 command boundary:** `lib/p1_command_contract.dart` contains pure classification only: command→ACK item, output command→expected telemetry, GATT write-response policy and ACK-success vocabulary. Dashboard still owns BLE/GATT, serialized writes, command transaction sequencing, ACK waiters, SYNC, telemetry mutation and physical-output confirmation. No P1 wire value or Firmware source changed.
- **Regression history:** #143/#144 exposed stale source-test references and an incorrect MapEntry/ACK expected-value table; #145 confirmed analyzer PASS and **254/254 tests PASS**, but formatter was not clean. #147 confirmed analyzer PASS and **254/254 tests PASS**, formatter detected two changed tests. Exact Dart formatter output was applied to `test/p1_command_contract_test.dart`, `test/firmware_qc_contract_test.dart` and `test/widget_test.dart`; the temporary capture probe was removed in commit `0448d03c39536c57ad7e8c2d36718d525d2d60fb`.
- **Known remaining scope:** Dashboard is still a 6,500-line screen/state owner; typed session state, one adapter/controller boundary, ACK waiter lifecycle, telemetry projection, screen presentation extraction and WP4–WP10 remain open. Whole-App visual acceptance remains **VISUAL NOT VERIFIED**; Android/Kotlin build, real screenshots/OEM behavior, SQLite v1→v2 runtime fixture and 1h/6h/24h performance profiling are NOT RUN.
- **Implementation commits:** P1 command classification `6a94513e161cc5751bce3559176b09754a63e4ca`; test source-contract relocation/fixes `344eab583e01e0074847ec8995c3ed2c950b72ca`, `d7664d03d2513c723ffe6c02f2ec3be47bb022b2`; formatter/diagnostic follow-up `1ca028aceb0479c33a9a7c4688972afbc4bb244b`, `3629b7cb9fde3455071d37182fcbe0aabcb10bf2`; probe removal and final formatting `0448d03c39536c57ad7e8c2d36718d525d2d60fb`.
- **Release boundary:** Build #167 remains the latest published package on immutable source `0dd96228d33b08c66e736ae91a8a6c3e5c3ddb81`; current main is not packaged. No Build App/APK/signing/Release, Firmware/BIN, Firebase production, OTA, flashing or physical device operation occurred.

## Latest live inventory — CODE_FULL WP2 bootstrap and Settings extraction (2026-11-27)

- **main:** `56445f0919672e34a7cabb069066228de0c3ac23`; root tree `f602e0f29bc6fccc0e9c62d1bcdd01478961e03d`; recursive tree 150 entries / 104 blobs / 46 trees; `truncated=false`.
- **Path reconciliation:** 104 unique rows cover all 104 tracked blobs; no missing, duplicate or stale paths after the three additions.
- **Added paths:** `lib/app_bootstrap.dart` isolates startup orchestration; `lib/settings_pages.dart` contains Settings presentation as a part of `floating_monitor.dart`; `test/app_bootstrap_test.dart` covers five startup gate/order/failure paths.
- **Validation Only:** #116 passed locked dependencies, analyzer and 239/239 Flutter tests but failed only the read-only formatter gate. Current #118 / run `45919092056` / job `140245350553` validates the exact current code source `4c5feb51c8777b0576d0ac11f3fafb921db91b38`; terminal result pending.

## File state model

`INVENTORIED — CONTENT REVIEW PENDING` → `REVIEWED — DECISION RECORDED` → one of:
- `KEEP / VERIFIED`
- `UPGRADE APPROVED`
- `REPLACE APPROVED`
- `PROTECTED — NO CHANGE`
- `RETIRE CANDIDATE — OWNER REVIEW REQUIRED`
- `IMMUTABLE — RETAIN`

If approved for change: `CHANGE PLANNED` → `IN_PROGRESS` → `CHANGED` → `VALIDATED` → `CLOSED / READ-BACK VERIFIED`.

Exceptional states: `BLOCKED`, `RECOVERY_REQUIRED`, `FAILED`, `WAITING_OWNER`. A file is not closed while required evidence is absent.

## Required per-file review record

For every reviewed file, update its row with the actual disposition and add a concise record under the relevant work package:
1. Exact path, file role, current source/commit checkpoint and content reviewed.
2. Owner contract/invariants and all relevant callers, imports, path links, workflow consumers or data dependencies.
3. Findings, including why keeping the file unchanged is or is not the best decision.
4. Disposition and explicit included/excluded scope.
5. Acceptance checks: static references, formatter, analyzer, unit/widget/integration tests, workflow checks, visual/device evidence, or rationale for not applicable.
6. Exact observed results and evidence class; never infer a test from test-source existence.
7. Final diff review, committed content read-back and closing main HEAD.

Do not duplicate large test/build logs here; link to the canonical subject note, `APP_BUILD_REPORT.md`, `CHANGELOG.md` or active checkpoint.

## Work-package sequence and dependency order

| WP | Scope | Main gate |
|---|---|---|
| WP0 | Governance, command names, status model, prompts, handoff and this register | One source of truth; three distinct workspaces; register complete |
| WP1 | Toolchain and test/validation foundations; analyzer/formatter/CI trust | Reproducible environment, exact SHA and stable quality baseline |
| WP2 | Dart application core, state ownership, BLE/P1 and telemetry contracts | Requirement-to-test traceability; no protocol/safety regression |
| WP3 | Flutter UI, accessibility, animation, localization and visual design | Behavioral tests plus screenshot/device acceptance where applicable |
| WP4 | Android native Kotlin, manifest, notifications, foreground service and overlay | Native lifecycle/security/permission regression and device evidence |
| WP5 | Android/Flutter configuration, Gradle, dependencies, lockfile and signing boundaries | Compatibility matrix, lock integrity, no identity/signing drift |
| WP6 | Main-only read-only Validation Only CI and direct-main governance; no PR/branch workflow | Least privilege, pinned actions, no unintended write/publish path |
| WP7 | Guarded Build App workflow, packaging and release provenance | Fresh Build App authorization; no duplicate run; exact artifact/source verification |
| WP8 | Assets, iconography, transparency, dimensions, localization resources | Reference/path integrity and actual visual inspection |
| WP9 | Firmware source/reference, OTA, Firebase and other protected subsystems | Separate explicit authorization for each protected operation; no implicit compile/BIN/device/OTA permission |
| WP10 | Historical ledgers, archives, retention and final cross-link audit | Append-only/immutable evidence preserved; all live references resolve |

Dependency order may change only when a documented technical dependency requires it. Work in small, dependency-coherent batches; do not start a downstream WP while its prerequisite gate is failed or blocked.

## Cross-workspace operating flow

1. **Diskusi!** — read-only technical inspection/planning. Establish facts, file map, risks, alternatives and acceptance matrix. Save decision, exclusions and handoff packet in the bounded active checkpoint plus the relevant subject note. Do not change executable source/tests/config/workflows or trigger external processes.
2. **Eksekusi Code!** — verify the handoff against live `main`, re-fetch target SHAs, review each approved file individually, implement only the authorized work package, add/maintain regression coverage, run required available checks, review the full diff and save verified canonical memory. No App package/release, Firmware compilation/BIN, Firebase production mutation, OTA, flashing or device operation.
3. **Eksekusi Build App!** — accept only a build-ready handoff tied to an exact verified source commit and required source validation. Read current `BUILD_NOTES.md` and the full guarded workflow; check active runs before acting; require a fresh explicit Build App authorization; run the guarded process once; inspect jobs/logs/artifacts/release/tag/source digests; update the evidence ledger and final handoff. No Firmware/device work.
4. **Chat Stuck!** — recovery only inside the selected workspace. Verify live operation state, repository HEAD and previous results first. It never widens authorization or repeats a side effect blindly.

Keep the three authorization workspaces separate. All changes commit directly to `main`; do not create secondary branches or PRs. The shared `WORKSPACE` marker records the selected mode.

## Fail-closed gates

- G0 — session/workspace, current main HEAD/tree, direct-main policy and external-operation preflight.
- G1 — exact owner authorization, included/excluded paths and protected-path check.
- G2 — complete inventory, source-of-truth map and dependency/reference trace.
- G3 — accepted design/technical decision, risks, test plan and acceptance criteria.
- G4 — scoped implementation; per-file decisions recorded.
- G5 — independent diff review, formatter, analyzer, focused tests and full required regression.
- G6 — exact source SHA and hosted CI reconciliation; no unverified claim.
- G7 — separate Build App authorization and package/release provenance (when requested).
- G8 — documentation/checkpoint/status read-back, final main HEAD/tree and handoff closure.

A failed gate blocks dependent work. Retry only after classifying root cause (source defect, test defect, formatting, dependency/network, runner/queue, credentials, workflow guard, artifact/release, environment or device). Never downgrade a required gate or make a retry to hide a failure.

## Active owner request — full App rework overlay — 2026-11-26

- The owner requested a full App-side repository rework and complete premium/elegant UI redesign. The detailed execution plan and ordered WPs are in `APP_PREBUILD_AUDIT.md` → “Owner-requested full App rework + premium UI redesign — 2026-11-26”; design direction and screen brief are in `DESIGN_NOTES.md` → “Full App visual redesign brief — owner request 2026-11-26”.
- This register remains the single source of truth for **per-file disposition**. Review every file against actual role, consumers, contracts and evidence. Do not mass-edit or mark every file UPGRADE just because the request says “full rework”.
- Historical 2026-11-26 Diskusi snapshot: **17/96 blob dispositions** were recorded and `lib/jex_animated_glyph.dart` was then the next unreviewed path. This count and pointer are superseded by the live WP10 preflight: 139/139 current blobs now have unique dispositions; all 12 formatter-touched files were individually re-reviewed. Keep the earlier planning record as history only.
- In the Code workspace, first reconcile live HEAD/tree/status, then resume WP0 and WP1. Keep the App-only scope and protected path exclusions in the active plan; Firmware/BIN, BLE protocol/security changes, OTA, Firebase production, signing, package/release, flashing and device operation are not authorized by this register or owner UI request.

## File inventory

| Path | File class | Guard / authority | Current review state |
|---|---|---|---|
| `.agents/skills/ble-p1-protocol-audit/SKILL.md` | Canonical agent skill | CANONICAL SKILL | KEEP / VERIFIED (2026-11-26) |
| `.agents/skills/code-review/SKILL.md` | Canonical agent skill | CANONICAL SKILL | KEEP / VERIFIED (2026-11-26) |
| `.agents/skills/documentation-memory-governance/SKILL.md` | Canonical agent skill | CANONICAL SKILL | KEEP / VERIFIED (2026-11-26) |
| `.agents/skills/esp32c3-firmware-safety/SKILL.md` | Canonical agent skill | CANONICAL SKILL | PROTECTED — NO CHANGE (2026-11-26) |
| `.agents/skills/flutter-app-engineering/SKILL.md` | Canonical agent skill | CANONICAL SKILL | KEEP / VERIFIED (2026-11-26) |
| `.agents/skills/flutter-quality-and-regression/SKILL.md` | Canonical agent skill | CANONICAL SKILL | KEEP / VERIFIED (2026-11-26) |
| `.agents/skills/github-actions-triage/SKILL.md` | Canonical agent skill | CANONICAL SKILL | KEEP / VERIFIED (2026-11-26) |
| `.agents/skills/hardware-power-thermal-analysis/SKILL.md` | Canonical agent skill | CANONICAL SKILL | PROTECTED — NO CHANGE (2026-11-26) |
| `.agents/skills/ota-and-release-integrity/SKILL.md` | Canonical agent skill | CANONICAL SKILL | KEEP / VERIFIED (2026-11-26) |
| `.agents/skills/product-design-and-visual-quality/SKILL.md` | Canonical agent skill | CANONICAL SKILL | KEEP / VERIFIED (2026-11-26) |
| `.agents/skills/repository-forensics/SKILL.md` | Canonical agent skill | CANONICAL SKILL | KEEP / VERIFIED (2026-11-26) |
| `.agents/skills/technical-research-and-second-opinion/SKILL.md` | Canonical agent skill | CANONICAL SKILL | KEEP / VERIFIED (2026-11-26) |
| `.github/skills/ble-p1-protocol-audit/SKILL.md` | Copilot skill mirror | MIRROR — MUST MATCH CANONICAL | KEEP / VERIFIED (2026-11-26) |
| `.github/skills/code-review/SKILL.md` | Copilot skill mirror | MIRROR — MUST MATCH CANONICAL | KEEP / VERIFIED (2026-11-26) |
| `.github/skills/documentation-memory-governance/SKILL.md` | Copilot skill mirror | MIRROR — MUST MATCH CANONICAL | KEEP / VERIFIED (2026-11-26) |
| `.github/skills/esp32c3-firmware-safety/SKILL.md` | Copilot skill mirror | MIRROR — MUST MATCH CANONICAL | PROTECTED — NO CHANGE (2026-11-26) |
| `.github/skills/flutter-app-engineering/SKILL.md` | Copilot skill mirror | MIRROR — MUST MATCH CANONICAL | KEEP / VERIFIED (2026-11-26) |
| `.github/skills/flutter-quality-and-regression/SKILL.md` | Copilot skill mirror | MIRROR — MUST MATCH CANONICAL | KEEP / VERIFIED (2026-11-26) |
| `.github/skills/github-actions-triage/SKILL.md` | Copilot skill mirror | MIRROR — MUST MATCH CANONICAL | KEEP / VERIFIED (2026-11-26) |
| `.github/skills/hardware-power-thermal-analysis/SKILL.md` | Copilot skill mirror | MIRROR — MUST MATCH CANONICAL | PROTECTED — NO CHANGE (2026-11-26) |
| `.github/skills/ota-and-release-integrity/SKILL.md` | Copilot skill mirror | MIRROR — MUST MATCH CANONICAL | KEEP / VERIFIED (2026-11-26) |
| `.github/skills/product-design-and-visual-quality/SKILL.md` | Copilot skill mirror | MIRROR — MUST MATCH CANONICAL | KEEP / VERIFIED (2026-11-26) |
| `.github/skills/repository-forensics/SKILL.md` | Copilot skill mirror | MIRROR — MUST MATCH CANONICAL | KEEP / VERIFIED (2026-11-26) |
| `.github/skills/technical-research-and-second-opinion/SKILL.md` | Copilot skill mirror | MIRROR — MUST MATCH CANONICAL | KEEP / VERIFIED (2026-11-26) |
| `.github/workflows/documentation-validation.yml` | Read-only repository-local Markdown link and fragment validation workflow | WORKFLOW — CONTENTS: READ ONLY / NO RELEASE | ADDED / VERIFIED CI #2 — EXACT SHA `08adb285`; 19/19 tests and 54 Markdown files clean |
| `.github/workflows/jexfyz-app-build-trigger.yml` | Guarded release workflow | WORKFLOW — SECURITY / SCOPE GATED | PROTECTED — NO CHANGE (2026-11-26) |
| `.github/workflows/jexfyz-app-validation.yml` | Main-only read-only Validation Only workflow | WORKFLOW — LEAST PRIVILEGE / CI GATE | UPGRADE / VERIFIED CI #187 — MAIN-ONLY READ-ONLY VALIDATION; ON-FAILURE FORMAT DIAGNOSTIC |
| `.gitignore` | Repository ignore policy | REPOSITORY CONFIG | UPGRADE / VERIFIED CI #2 — added only `.kotlin/` local Kotlin Gradle data ignore; existing rules preserved |
| `00_WORK_STATUS.md` | Session continuity and external-operation lifecycle marker | ACTIVE STATUS / CODE_FULL CHECKPOINT | IN_PROGRESS — WP-REPO-1 completed; exact-SHA Documentation Validation #2 SUCCESS; final documentation-checkpoint CI is pending before session close. |
| `AGENTS.md` | Operating governance | CANONICAL GOVERNANCE | KEEP / VERIFIED (2026-11-26) |
| `APP_BUILD_REPORT.md` | Append-only evidence ledger | APPEND-ONLY / NO REWRITE | APPEND-ONLY / READ-ONLY / REVIEWED (2026-11-26) |
| `APP_NOTES.md` | App behavior, architecture and UI contract reference | APP NOTES — CURRENT + HISTORICAL SNAPSHOTS | UPGRADE / CURRENT — WP8 boundary + exact Validation Only #327 SUCCESS (359/359); native renderer and device evidence remain distinct |
| `APP_PREBUILD_AUDIT.md` | Current App rework and acceptance plan | APP PREBUILD AUDIT — WP0–WP10 AUTHORITY | WP0–WP10 FINAL CHECKPOINT — WP10 COMPLETED; 139/139 live blob dispositions; #339 exact source/test SHA remains valid; visual/hardware limits explicit. |
| `BLE_APP_AUTH.md` | BLE trusted-App identity and enrollment design | BLOCKED / PROTECTED — REQUIRES FIRMWARE + TRUSTED BACKEND SECURITY WORK | STATIC SOURCE LIMITATION RECONFIRMED; ACTIVE V7.2 POINTER RECONCILED (2026-11-29) |
| `BUILD_NOTES.md` | Project/configuration file | REVIEW REQUIRED | KEEP / VERIFIED — BUILD #167 HISTORICAL; NO CURRENT BUILD |
| `CHANGELOG.md` | Append-only evidence ledger | APPEND-ONLY / NO REWRITE | APPEND-ONLY / UPDATED — CLEAR HISTORY P1 FRESHNESS FIX (#82) |
| `CHAT_RULES.md` | Compatibility pointer to canonical operating policy | ACTIVE POLICY POINTER | KEEP / VERIFIED (2026-11-26) |
| `CHAT_TRANSFER.md` | Rolling active continuation checkpoint | ACTIVE CODE_FULL CHECKPOINT | ACTIVE CHECKPOINT — WP-REPO-1 COMPLETED; exact-SHA Documentation Validation #2 SUCCESS; next Code WP is DRAFT — DISKUSI DECISION REQUIRED. |
| `CHAT_TRANSFER_PROMPTS.md` | Three dedicated workspace LOAD + CONTINUE templates | ACTIVE WORKSPACE TEMPLATES | UPGRADE — CLOSED / READ-BACK VERIFIED (2026-11-26) |
| `DESIGN_NOTES.md` | Owner-approved screen-specific visual contracts | ACTIVE DESIGN SUBJECT REFERENCE | WP8 boundary recorded; no composition/renderer visual change claimed; VISUAL NOT VERIFIED |
| `FIRMWARE_NOTES.md` | Firmware and hardware requirements reference | PROTECTED FIRMWARE CONTRACT | DISKUSI STATIC SAFETY/SECURITY AUDIT RECORDED (2026-11-29); NO EXECUTABLE FIRMWARE CHANGE |
| `HANDOVER.md` | Immediate next-action handover | ACTIVE CURRENT HANDOVER | WP-REPO-1 COMPLETED — Diskusi to select the next bounded WP; no subsequent Code task is ready. |
| `BRAIN_MEMORY.md` | Pinned pointer to global Tenzo Brain-Memory, shared standards, bug/tool registries and adoption rules | NEW / INTEGRATED |
| `MASTER_PROMPT.md` | Operating governance | CANONICAL GOVERNANCE | UPGRADE / REVIEWED — FULL-CYCLE EKSEKUSI CODE POLICY |
| `MEMORY_INDEX.md` | Documentation map and retention policy | CANONICAL GOVERNANCE | KEEP / VERIFIED — no Markdown paths added or reclassified by WP-REPO-1; current tracked-blob inventory is maintained in REPOSITORY_UPGRADE_PLAN.md. |
| `OTA_PROTECTION.md` | Protected OTA contract and safety gates | PROTECTED OTA SECURITY CONTRACT | STATIC AUTHENTICITY / LOCAL AP RISKS RECORDED (2026-11-29); NO TRANSPORT OR SOURCE CHANGE |
| `OTA_REGRESSION_MEMORY.md` | Online OTA regression and historical security trade-off | PROTECTED OTA REGRESSION RECORD | ACTIVE V7.2 SOURCE POINTER RECONCILED (2026-11-29); NO OTA BEHAVIOR CHANGE |
| `PRODUCT_DESIGN_CONSTITUTION.md` | Project/configuration file | REVIEW REQUIRED | KEEP / VERIFIED — EXISTING BRAND / DESIGN AUTHORITY |
| `PROJECT_STATE.md` | Current-only product/source/release/validation truth | CANONICAL CURRENT STATE | WP-REPO-1 COMPLETED — Documentation Validation #2 exact SHA SUCCESS; no next Code WP ready; Build App #174 unchanged. |
| `README.md` | Project entrypoint / navigation index | ACTIVE PROJECT INDEX | KEEP / VERIFIED (2026-11-26) |
| `REPOSITORY_UPGRADE_PLAN.md` | Repository-wide upgrade register | CANONICAL PER-FILE AUDIT REGISTER | WP-REPO-1 COMPLETED; 142 unique path dispositions match all 142 live tracked blobs; 54 Markdown files; no next Code WP selected. |
| `SKILLS_INDEX.md` | Reusable skill and capability catalogue | ACTIVE CAPABILITY INDEX | UPGRADE — CLOSED / READ-BACK VERIFIED (2026-11-26) |
| `VISUAL_QUALITY_GATE.md` | Project/configuration file | REVIEW REQUIRED | KEEP / VERIFIED — ACTUAL SCREENSHOTS STILL REQUIRED |
| `VOLTAGE_TRANSITION_MEMORY.md` | Firmware-owned rail/transition safety contract | PROTECTED FIRMWARE SAFETY CONTRACT | ACTIVE V7.2 POINTER AND RAPID-RISE STATUS RECONCILED (2026-11-29); NO SOURCE CHANGE |
| `analysis_options.yaml` | Dart analyzer policy | QUALITY CONFIG — ANALYZER GATE | KEEP / VERIFIED — 2026-11-26 (WP1) |
| `android/app/build.gradle` | Android build configuration | BUILD CONFIG — COMPATIBILITY GATED | KEEP / VERIFIED (2026-11-26) |
| `android/app/google-services.json` | Firebase Android config | PROTECTED — SENSITIVE CONFIGURATION | PROTECTED — NO CHANGE (METADATA ONLY; CONTENT NOT OPENED) |
| `android/app/proguard-rules.pro` | Android shrinker rules | ANDROID CONFIG — PLATFORM REGRESSION | KEEP / VERIFIED (2026-11-26) |
| `android/app/src/main/AndroidManifest.xml` | Android manifest/resource/security config | ANDROID CONFIG — PLATFORM REGRESSION | KEEP / VERIFIED (2026-11-26) |
| `android/app/src/main/kotlin/com/horizontalzzz/jexfyz/FloatingMonitorService.kt` | Android native source | ANDROID NATIVE — CODE AUTHORIZATION | KEEP / VERIFIED (2026-11-26) |
| `android/app/src/main/kotlin/com/horizontalzzz/jexfyz/JeForegroundService.kt` | Android native source | ANDROID NATIVE — CODE AUTHORIZATION | KEEP / VERIFIED (2026-11-26) |
| `android/app/src/main/kotlin/com/horizontalzzz/jexfyz/JexNotificationUtils.kt` | Android native source | ANDROID NATIVE — CODE AUTHORIZATION | KEEP / VERIFIED (2026-11-26) |
| `android/app/src/main/kotlin/com/horizontalzzz/jexfyz/MainActivity.kt` | Android native source | ANDROID NATIVE — CODE AUTHORIZATION | KEEP / VERIFIED (2026-11-26) |
| `android/app/src/main/res/drawable-nodpi/jexfyzicon.png` | Binary visual asset | BINARY ASSET — VISUAL / INTEGRITY REVIEW | PROTECTED — NO CHANGE / OPAQUE-RGB TRANSPARENCY MISMATCH; OWNER VISUAL REVIEW REQUIRED (2026-11-26) |
| `android/app/src/main/res/drawable/ic_notification.xml` | Android notification small icon vector | ANDROID RESOURCE — NOTIFICATION BRANDING | KEEP / VERIFIED (2026-11-26) |
| `android/build.gradle` | Android root build configuration | BUILD CONFIG — COMPATIBILITY GATED | KEEP / VERIFIED (same blob as Build #167; 2026-11-26) |
| `android/gradle.properties` | Android Gradle properties | BUILD CONFIG — COMPATIBILITY GATED | KEEP / VERIFIED (same blob as Build #167; 2026-11-26) |
| `android/settings.gradle` | Android plugin/bootstrap configuration | BUILD CONFIG — COMPATIBILITY GATED | KEEP / VERIFIED (same blob as Build #167; KGP matrix caveat recorded; 2026-11-26) |
| `archive/ARTIFACT_REPO_NOTES_PRE_BIN_ONLY_2026-10-14.md` | Immutable archive | IMMUTABLE / HISTORICAL | IMMUTABLE / HISTORICAL / REVIEWED (2026-11-26) |
| `archive/CHAT_TRANSFER_PRE_COMPACTION_2026-11-15.md` | Immutable archive | IMMUTABLE / HISTORICAL | IMMUTABLE / HISTORICAL / REVIEWED (2026-11-26; superseded) |
| `archive/LEGACY_NOTES_SNAPSHOT_2026-10-14.md` | Immutable archive | IMMUTABLE / HISTORICAL | IMMUTABLE / HISTORICAL / REVIEWED (2026-11-26; never current truth) |
| `archive/LEGACY_TRANSFER_HISTORY_2026-10-14.md` | Immutable archive | IMMUTABLE / HISTORICAL | IMMUTABLE / HISTORICAL / REVIEWED (2026-11-26; never current truth) |
| `assets/jexfyzcooler.png` | Binary visual asset | BINARY ASSET — VISUAL / INTEGRITY REVIEW | PROTECTED / NO CHANGE — BINARY VISUAL REVIEW BLOCKED (bytes unavailable in Code workspace) |
| `assets/jexfyzicon.png` | Binary visual asset | BINARY ASSET — VISUAL / INTEGRITY REVIEW | PROTECTED / NO CHANGE — OPAQUE RGB / TRANSPARENCY MISMATCH; OWNER REVIEW |
| `firmware/FIRMWARE_TECHNICAL_REFERENCE.md` | Firmware source-level architecture and safety reference | PROTECTED FIRMWARE CONTRACT | SOURCE POINTER / V7.2 HEADER / LOCAL OTA TIMER DOCUMENTATION RECONCILED (2026-11-29); NO SOURCE CHANGE |
| `firmware/JEXFYZ-V7.2.ino` | Active versioned Firmware source | PROTECTED — EXPLICIT FIRMWARE AUTHORIZATION REQUIRED | PROTECTED — NO CHANGE (2026-11-26) |
| `lib/app_bootstrap.dart` | Flutter App ordered startup/security/Firebase/App Check orchestration and explicit restored FloatingConfig publication | APP SOURCE — WP2 BOOTSTRAP / WP8 STATE COMPOSITION | WP8 VERIFIED CI #327 — load result explicitly published to floatingConfigNotifier; official gate and startup ordering preserved; blob cf6b86076f21a417fbbff45f5ea1c303e290ab6e |
| `lib/app_root.dart` | Flutter App root composition; receives the Dashboard widget from the entry point | APP SOURCE — WP2 / APP ROOT SHELL | UPGRADE / VERIFIED CI #142 — INJECTED DASHBOARD, SHARED THEME/LOCALE; NO SECOND BLE OWNER |
| `lib/app_security.dart` | Flutter App security/platform adapter | APP SOURCE — CODE AUTHORIZATION | UPGRADE / CLOSED — OFFICIAL-BUILD FAIL-CLOSED ADAPTER (#87) |
| `lib/app_settings.dart` | Flutter App source — persisted App preferences, localization and shared themes | APP SOURCE — WP4 / THEME + SETTINGS PRESENTATION | KEEP / VERIFIED — 353 EN/ID locale/placeholder parity and 14 store-mock tests #217; compact theme now passes ThemeData into semantic-color factory; App preference keys/schema unchanged |
| `lib/connection_scan_coordinator.dart` | Flutter App source — process-wide BLE scanner ownership coordinator | APP SOURCE — TIER 1 / CONCURRENCY & LIFECYCLE CONTRACT | KEEP / VERIFIED (2026-11-26) |
| `lib/connection_scan_state.dart` | Flutter App source — Connection empty-state and device-name presentation mapping | APP SOURCE — TIER 2 / PRESENTATION STATE CONTRACT | KEEP / VERIFIED (2026-11-26) |
| `lib/connection_sheet.dart` | Flutter App source — manual Connection sheet UI and OS status lifecycle; BLE orchestration injected | APP SOURCE — TIER 2 / CONNECTION PRESENTATION | UPGRADE / CLOSED — PRESENTATION EXTRACTION; INCLUDED IN VALIDATION ONLY #458849 (233/233) |
| `lib/dashboard_control_components.dart` | Shared Dashboard switch/list/profile presentation; no device/session ownership | APP SOURCE — WP4 SHARED CONTROL PRESENTATION | UPDATED 2026-11-28 — JexDashboardSwitchRow is value/callback-only; Dashboard _switchRow remains adapter; theme fill/border, state-known/localization and icon animation gate retained. Validation Only #274 exact SHA cc25bd2… PASS: 347/347 |
| `lib/dashboard_control_tabs.dart` | Flutter App part — Dashboard Voltage, Control, Adaptive and LED presentation builders | APP SOURCE — WP5 PRESENTATION ONLY; Dashboard retains command/BLE/GATT/P1/session authority | SOURCE REVIEW COMPLETED — voltage gating, telemetry-owned control state, Adaptive lock/profile behavior and LED unsupported-mode preview reviewed; rendered screenshot/design acceptance OPEN (VISUAL NOT VERIFIED) |
| `lib/dashboard_display_menu.dart` | Stateless Dashboard submenu lock policy and presentation-only overlay | APP SOURCE — WP5 PRESENTATION ONLY; NO BLE/GATT/P1/SESSION/COMMAND/PERSISTENCE OWNER | WP9 PRESENTATION COMPLETE — informational disconnected lock card without Connect/Hubungkan CTA; blur/dim, state precedence, pointer blocking and semantics exclusion retained; Home top-left Bluetooth remains the manual entry point. Current blob `77516b4fa1f3e9ee6b543779fdde9e786fec9c08`; exact source/test Validation Only #339 SHA c6206989cb0e30c94578c95b4d9c13bde5d36d71 PASS; owner-provided Home locked-card screenshot REVIEWED (package provenance owner-attributed). |
| `lib/dashboard_home_tab.dart` | Dashboard Home presentation builder | APP SOURCE — WP5 HOME PRESENTATION ONLY; Dashboard retains telemetry/notification/BLE/P1 authority | SOURCE REVIEW COMPLETED — approved cooler composition, seven uniform 45-dp metrics, telemetry unknown-state display, 48-dp header controls and 210/90-ms reduced-motion state color transitions; Home 350/420-dp EN/ID × Light/Default/Dark matrix and header semantics PASS #287; actual Android/OEM screenshot evidence OPEN / VISUAL NOT VERIFIED |
| `lib/dashboard_shared_components.dart` | Dashboard Card, section heading and keyed tab transition presentation widgets | APP SOURCE — WP5 SHARED PRESENTATION ONLY; NO BLE/GATT/P1/SESSION OWNER | SOURCE REVIEW COMPLETED — semantic surface/outline retained; Dashboard tab transition consumes shared 210-ms/90-ms reduced-motion tokens; screenshot matrix remains OPEN / VISUAL NOT VERIFIED |
| `lib/dashboard_temperature_tab.dart` | Dashboard Temperature presentation builder | APP SOURCE — WP5 TEMPERATURE PRESENTATION ONLY; Dashboard retains command/session authority | UPDATED 2026-11-28 — +/- affordances match the existing 2°C battery-zone guard; ranges, read-only 9V, locks and command ownership preserved; source commit 8b882350d6a3f0af480145110cbb72ef6a81eef5; Validation Only #279 PASS |
| `lib/floating_monitor.dart` | Floating Monitor permission/lifecycle/native-runtime controller; compatibility exports for extracted Dart boundaries | APP SOURCE — WP8 CONTROLLER / NATIVE RENDERER IS DISTINCT | WP8 COMPLETED — extracted models/store/state/bridge/stateless view; permission-return, bounded runtime reconciliation and start/stop controller retained; no native lifecycle recovery change; blob 21ef40cf3a6379769fb48775e83354b397ddcf2c |
| `lib/floating_monitor_bridge.dart` | Typed MethodChannel adapter for native overlay permission/start/stop/config/data/runtime operations | APP SOURCE — WP8 NATIVE BRIDGE / NO BLE OR STORAGE OWNER | NEW WP8 MODULE — blob eee9be430178ca4ca3d372f5d73645f91ed37911; stable je_x_fyz/floating channel, method names, JSON payload and typed current/legacy runtime keys preserved; Validation Only #327 PASS |
| `lib/floating_monitor_models.dart` | Immutable FloatingConfig, FloatingMetric, FloatingTelemetry and FloatingRuntimeState value models | APP SOURCE — WP8 VALUE CONTRACTS / NO GLOBAL STATE OR CHANNEL | NEW WP8 MODULE — blob 87c92aa5de045c40fca80e14a01e190a00bdc560; schema v2/v1 mapping and six metric IDs preserved; locale explicit in telemetry value; Validation Only #327 PASS |
| `lib/floating_monitor_settings_view.dart` | Stateless Floating Monitor Settings renderer with localized labels and injected values/callbacks | APP SOURCE — WP8 FLUTTER PRESENTATION / NO STORE, CHANNEL OR LIFECYCLE OWNER | NEW WP8 MODULE — blob ce34f6fba733b6774d219cee8e22a4ca8b461319; visible controls/geometry retained and view tested 350/420 dp EN/ID Light/Dark; Validation Only #327 PASS; Android visual NOT VERIFIED |
| `lib/floating_monitor_state.dart` | Process-local FloatingConfig and FloatingTelemetry ValueNotifier projections | APP SOURCE — WP8 SHARED PROCESS STATE / NO PERSISTENCE OR BRIDGE | NEW WP8 MODULE — blob 5fc1ed163bddfa19994f7f2092bffccc272bb70c; state publication moved out of secure store and into composition/controller; Validation Only #327 PASS |
| `lib/floating_monitor_store.dart` | Secure persistence of Floating Monitor configuration only | APP SOURCE — WP8 PERSISTENCE / NO UI NOTIFIER OR NATIVE BRIDGE OWNER | NEW WP8 MODULE — blob 9bdfcf29e43c80512238deb59e37e7e006d796c6; existing key and schema-v2 serialization preserved; load returns a value, save persists supplied config; failure containment tested; Validation Only #327 PASS |
| `lib/home_notify.dart` | Flutter App source — localized Home/OTA copy helpers and stateless fixed 44-dp HomeNotifyCard | APP SOURCE — TIER 2 / PRESENTATION CONTRACT | UPGRADE / CLOSED — DASHBOARD-OWNED STATUS ADAPTER; VALIDATION ONLY #458849 (233/233) |
| `lib/jex_animated_glyph.dart` | Flutter App source | APP SOURCE — CODE AUTHORIZATION | KEEP / VERIFIED — STATELESS STATIC ICON |
| `lib/jex_animated_icon.dart` | Flutter App source — animated state indicators and glyph painters | APP SOURCE — TIER 2 / PRESENTATION CONTRACT | UPGRADE / VERIFIED CI #247 — ICON/GLYPH PRESENTATION ONLY; LOCK REASON POLICY MOVED TO DASHBOARD_DISPLAY_MENU.DART |
| `lib/jex_design_tokens.dart` | Shared semantic App/Dashboard design token roles | APP SOURCE — WP4 DESIGN SYSTEM | UPDATED 2026-11-28 — switch-row layout/spacing/typography/shape roles preserve established values; explicit Dashboard state motion tokens 210 ms normal / 90 ms reduced-motion are consumed by tab and Home presentation; no global scale/palette/canvas change; #287 PASS |
| `lib/led_controls.dart` | Flutter App source — LED mode/color/phase preview and picker presentation | APP SOURCE — TIER 2 / LED PRESENTATION CONTRACT | UPGRADE / CLOSED / READ-BACK VERIFIED — EXTRACTED FROM `main.dart`; VALIDATION ONLY #91 (2026-11-27) |
| `lib/main.dart` | App entry and Dashboard sole BLE/GATT/P1/session/telemetry/command owner; explicit locale captured in FloatingTelemetry projection | APP SOURCE — TIER 1 SESSION OWNER / WP8 TELEMETRY PROJECTION | WP9 CURRENT — Dashboard remains the single BLE/GATT/P1/session/ACK/telemetry/command owner; locked-card callback removed while Home top-left Bluetooth flow remains. Current blob 8ff97e4c7f28885bc0fa8cd33ecc481cfe030935; exact source/test SHA validated by Validation Only #339 (362/362). |
| `lib/p1_ack_waiters.dart` | Pure per-item FIFO P1 ACK waiter coordinator; registration, timeout, exact cancellation and bulk completion only | APP SOURCE — WP3 / ACK WAITER LIFECYCLE; NO BLE/GATT OR SESSION OWNER | UPGRADE / VERIFIED CI #155 + #158 — FIVE LIFECYCLE TESTS; DASHBOARD RETAINS TRANSPORT/ACK DISPATCH/SESSION AUTHORITY |
| `lib/p1_command_contract.dart` | Pure P1 command classification, expected telemetry, write response, ACK success and pre-session send eligibility | APP SOURCE — WP3 PURE CONTRACT; NO TRANSPORT OR SESSION OWNER | VERIFIED CI #258 — added `canSendCommand`: link+RX required; pre-session allows only normalized SYNC/SYNC_READY; post-ready preserves prior acceptance; Dashboard still owns every BLE write and ACK sequence |
| `lib/p1_frame_decoder.dart` | Pure P1 stream framing and bounded partial-buffer decoder | APP SOURCE — WP3 / FRAME DECODER ONLY | UPGRADE / VERIFIED CI #142 — FRAME ORDER, SPLIT SYNC, OVERFLOW AND SESSION CLEAR TESTS PASS |
| `lib/p1_telemetry_contract.dart` | Pure parser for one already-decoded P1 telemetry row; first-colon key/value split only | APP SOURCE — WP3 PURE PARSER; NO FRAME/ACK/SESSION/TRANSPORT OWNER | KEEP / VERIFIED CI #261 — preserves key/value trimming, case and additional colons; Dashboard retains ACK routing and telemetry commits |
| `lib/settings_pages.dart` | Settings root, navigation and preference subpages | APP SOURCE — WP2 / WP4 SETTINGS PRESENTATION; persistence delegated to AppSettingsStore | WP4 CALLSITES MIGRATED to JexSemanticColors.from(ThemeData); Settings presentation, persistence keys/schema and 48-dp rows unchanged; screenshot/EN-ID/Light-Dark acceptance OPEN |
| `lib/usage_statistics.dart` | Usage Statistics recorder, storage, analytics and chart presentation | APP SOURCE — WP7 STATIC AUDIT COMPLETED; schema/freshness/queue contracts protected | REVIEWED AT LIVE BLOB `3ec69d21305226bf06983b86dc4ef6b330dd4163` (3,684 lines) — schema v2/v1→v2 migration, 30-day retention, 1-Hz samples, session/timestamp semantics, HOT-only freshness, null gaps, decimation and 64+8+1 queue. No source change; runtime DB fixture and 1h/6h/24h profiles NOT RUN; no optimization claimed |
| `pubspec.lock` | Flutter dependency manifest/lock | DEPENDENCY CONTRACT — REVIEW BEFORE CHANGE | KEEP / VERIFIED (2026-11-26) |
| `pubspec.yaml` | Flutter dependency manifest/lock | DEPENDENCY CONTRACT — REVIEW BEFORE CHANGE | UPGRADE — CLOSED / READ-BACK VERIFIED (2026-11-26) |
| `scripts/check_markdown_links.py` | Standard-library-only checker for tracked Markdown repository-local links and heading fragments | REPOSITORY HYGIENE / STATIC AUDIT | ADDED / VERIFIED CI #2 — 54 tracked Markdown files clean; blob `42c21ce5` |
| `scripts/test_check_markdown_links.py` | Python unittest fixtures for Markdown link and heading-fragment behavior | TEST / REPOSITORY HYGIENE REGRESSION | ADDED / VERIFIED CI #2 — 19/19 PASS; blob `5c18f140` |
| `test/app_bootstrap_test.dart` | Dart test | TEST / REGRESSION | UPGRADE / VERIFIED CI #142 — OFFICIAL GATE, STARTUP ORDER AND CLOUD-FAILURE BEHAVIOR |
| `test/app_protocol_notify_contract_test.dart` | Dart test | TEST / REGRESSION | KEEP / VERIFIED — P1 / NOTIFICATION SOURCE CONTRACT |
| `test/app_security_test.dart` | Dart test | TEST / REGRESSION | UPGRADE / CLOSED — TRUE/FALSE/NULL/EXCEPTION CHANNEL CONTRACT (#87) |
| `test/app_settings_model_test.dart` | Pure AppSettings value-model JSON/default/fallback/copy regression tests | TEST / WP1 PREFERENCES MODEL | UPGRADE / VERIFIED CI #187 — 11 PURE MODEL/JSON/FALLBACK/PALETTE TESTS |
| `test/app_settings_store_test.dart` | Flutter plugin-mock behavioral regression tests for AppSettingsStore and KnownCoolerStore | TEST / WP1 PERSISTENCE REGRESSION | UPGRADE / VERIFIED CI #217 — 14 MOCK-STORAGE TESTS (7 NORMAL + 7 FAILURE-INJECTION) |
| `test/connection_scan_coordinator_test.dart` | Dart test | TEST / REGRESSION | UPGRADE / CLOSED — PASSIVE REDISCOVERY ERROR CONSUMPTION TEST (#85) |
| `test/connection_scan_state_test.dart` | Dart unit tests for Connection scan-state precedence and advertised/platform name trimming | TEST / WP1 CONNECTION REGRESSION | UPGRADE / VERIFIED CI #166 — PRIORITY + NAME NORMALIZATION |
| `test/dashboard_battery_telemetry_contract_test.dart` | Dashboard phone-battery telemetry unavailable-state source contract | TEST / WP5 DASHBOARD TELEMETRY REGRESSION | KEEP / VERIFIED CI #247 — PLATFORM READ ERROR PUBLISHES UNKNOWN UI, NULL HISTORY SAMPLE AND `PHONE:BT=-1.0`; SOURCE CONTRACT ONLY, NO DEVICE READ EXECUTED |
| `test/dashboard_control_components_test.dart` | Flutter widget test for Dashboard shared control-row presentation | TEST / WP4 SHARED COMPONENTS | NEW 2026-11-28 — rendered test verifies 64-dp observed row height and 62-dp minimum constraint, 42-dp icon, existing typography/radii, Tristate toggled/enabled semantics and callback; exact SHA cc25bd2… Validation Only #274 PASS, 347/347 |
| `test/dashboard_display_menu_test.dart` | Widget tests for Dashboard disconnected/Adaptive/Lock Voltage submenu overlays and informational disconnected lock card | TEST / WP9 PRESENTATION REGRESSION | UPDATED 2026-11-28 — no Connect/Hubungkan/action button; pointer blocking and semantics exclusion; 350/420-dp × EN/ID × Light/Dark matrix checks localized copy and viewport bounds; blob d4b1f69b53e324697a107315230e44aad3490ff1; Validation Only #339 PASS, 362/362 |
| `test/dashboard_shared_components_test.dart` | Flutter widget test for shared Dashboard presentation primitives | TEST / WP4 SHARED COMPONENTS | WHOLE-FILE REVIEWED 2026-11-28 — 3 rendered widget tests inspect card margin/padding/radius/surface, consumer padding override and section-title typography/spacing; included in parent CI #269 baseline |
| `test/device_copy_notification_contract_test.dart` | App/native source-contract regression tests for bilingual notifications and Floating Monitor visibility | TEST / REGRESSION; STATIC CONTRACT ONLY | WHOLE-FILE REVIEW COMPLETED — 5 source-contract cases; assertions inspect Dart/Kotlin/Android source and do not execute native notification/overlay behavior; CI #258 PASS |
| `test/firmware_qc_contract_test.dart` | Dart test | TEST / REGRESSION | UPDATED 2026-11-28 — source contract follows Dashboard switch-row language parameter after presentation extraction; assertion-only test maintenance, no Firmware source/config/BIN change. Validation Only #274 PASS (347/347) |
| `test/firmware_touch_adaptive_sync_test.dart` | Dart test | TEST / REGRESSION | KEEP / VERIFIED — TOUCH / ADAPTIVE SOURCE CONTRACT |
| `test/floating_monitor_accessibility_test.dart` | Flutter Slider semantics/widget matrix for stateless Floating Monitor Settings view | TEST / WP8 ACCESSIBILITY REGRESSION | WP8 VERIFIED CI #327 — 350/420-dp × EN/ID × Light/Dark; localized slider names/values/actions and >=48-dp control height; 359/359 full suite |
| `test/floating_monitor_bridge_test.dart` | FloatingBridge MethodChannel permission/start/stop/config/telemetry/runtime/error and typed legacy/current DTO contract | TEST / WP8 NATIVE BRIDGE | WP8 VERIFIED CI #327 — current + legacy runtime key aliases; explicit locale payload; native method/channel contract preserved |
| `test/floating_monitor_layout_contract_test.dart` | Floating Monitor geometry, Settings token, Dart ownership and native source-contract tests | TEST / WP8 ARCHITECTURE / PRESENTATION / INTEGRATION REGRESSION | WP8 VERIFIED CI #327 — pure model/store/state/bridge/view/controller ownership and native boundary assertions; Android/WindowManager/OEM runtime not executed; VISUAL NOT VERIFIED |
| `test/floating_monitor_store_test.dart` | FloatingStore secure config persistence round-trip/default/read-failure/write-failure and side-effect boundary tests | TEST / WP8 PERSISTENCE | WP8 VERIFIED CI #327 — store returns loaded config and persists supplied values without mutating UI notifiers; failure containment retained |
| `test/github_actions_workflow_contract_test.dart` | Dart test — guarded release and main-only CI contracts | TEST / REGRESSION | UPGRADE / VERIFIED CI #458849 — 233/233; main-only read-only validation and guarded release contracts PASS |
| `test/home_notify_ota_copy_test.dart` | Pure tests for safe localized OTA-result and reset-reason presentation copy | TEST / HOME NOTIFY PRESENTATION ONLY; NO OTA TRANSPORT OWNER | KEEP / VERIFIED CI #258 — 9 EN/ID test cases cover diagnostic redaction, malformed metadata, bounded progress, generic fallbacks, legacy events and reset-reason localization |
| `test/jex_design_tokens_test.dart` | Runtime tests for semantic ColorScheme aliases, semantic value object, geometry, typography and shape tokens | TEST / WP4 DESIGN TOKEN CONTRACT; NO SOURCE-FRAGMENT ASSERTIONS | Runtime token coverage includes shared Dashboard 210-ms state and 90-ms reduced-motion durations plus switch-row token values; #287 formatter/analyzer/full suite PASS |
| `test/led_controls_accessibility_test.dart` | Flutter semantics/widget regression for LED mode navigation actions | TEST / WP5 ACCESSIBILITY REGRESSION | NEW 2026-11-28 — localized Previous/Next labels, 48×48-dp targets, enabled/disabled semantics and callback behavior across 350-dp Light/EN and 420-dp Dark/ID; #303 PASS, full suite 358/358 |
| `test/localization_contract_test.dart` | Dart test | TEST / REGRESSION | UPGRADE / VERIFIED CI #89 — bilingual phrase scan includes extracted `home_notify.dart`; threshold retained |
| `test/p1_ack_waiters_test.dart` | Dart unit tests for per-item FIFO ACK waiter lifecycle | TEST / WP3 ACK WAITER REGRESSION | UPGRADE / VERIFIED CI #155 + #158 — FIFO ISOLATION, EXACT CANCELLATION, TIMEOUT, DISCONNECT AND DISPOSAL |
| `test/p1_command_contract_test.dart` | Pure P1 command/ACK/telemetry/write-policy and pre-session eligibility tests | TEST / WP3 P1 REGRESSION | VERIFIED CI #258 — previous classification/ACK contracts retained; three new pure send-gate cases cover BLE/RX readiness, SYNC-only bootstrap and unchanged post-ready acceptance; 330/330 suite PASS |
| `test/p1_frame_decoder_test.dart` | Dart unit tests for pure P1 stream framing | TEST / WP3 P1 REGRESSION | UPGRADE / VERIFIED CI #142 — SPLIT/ATOMIC FRAMES, ORDER, OVERFLOW AND CLEAR |
| `test/p1_telemetry_contract_test.dart` | Unit and Dashboard wiring tests for pure P1 telemetry-line parsing | TEST / WP3 PARSER REGRESSION; NO TRANSPORT OWNER | KEEP / VERIFIED CI #261 — six tests: five pure parse behaviors and one Dashboard SYNC/live-path wiring check; 336/336 full suite PASS |
| `test/settings_pages_accessibility_test.dart` | Flutter widget regression matrix for Settings root and preference subpages | TEST / WP9 SETTINGS ACCESSIBILITY REGRESSION | NEW 2026-11-28 — 350/420-dp × EN/ID × Light/Dark across Settings, About, Language, Appearance, Notifications and Bluetooth; checks localized labels, layout exceptions and >=48-dp root row hit height; Validation Only #329 exact SHA 1488577f PASS, full suite 360/360; actual Android/OEM screenshots remain NOT RUN |
| `test/support/source_contract_helpers.dart` | Dart test | TEST / REGRESSION | KEEP / VERIFIED — SOURCE ASSERTION NORMALIZATION |
| `test/temperature_accessibility_test.dart` | Flutter semantics/widget test for Temperature limit action labels and handles | TEST / ACCESSIBILITY REGRESSION | UPDATED 2026-11-28 — 3 rendered widget tests cover six EN/ID labels, 48×48-dp semantics, 360/420-dp widths, Light/Dark, hard endpoints, 2°C gap and settled transition; test commit f322b675aec6c46170d9be9f9dcb8e7f82460418; Validation Only #279 PASS (349/349) |
| `test/usage_statistics_test.dart` | Usage Statistics unit, widget and source-contract coverage | TEST / WP7 REGRESSION — STATIC REVIEW COMPLETED | REVIEWED AT LIVE BLOB `ca3ba978d750bd9c33fe5584e9ae2d24f981640f` (1,285 lines / 29 cases) — pure analytics, queue, source-contract and widget coverage. Schema/migration/retention assertions are not SQLite runtime fixtures. Exact source/test blobs passed full Validation Only #303 (358/358); migration fixture and 1h/6h/24h profiles NOT RUN |
| `test/widget_test.dart` | Dashboard and feature widget/unit/source-contract regression tests | TEST / APP UI REGRESSION / WP8 + WP9 CALLER CONTRACT | WP10 REVIEWED — current blob 78c182fd238923d92d308e8d0e22f66084a0f489; 5,097 lines / 120 declarations (17 widget, 103 regular), 89 source reads across 45 test bodies and 10 whitespace-only source-fragment assertions. Lexical assertions are structural contracts, not AST/runtime proof; limitation retained. Validation Only #339 PASS, 362/362. |

### WP9 — Dashboard locked-card Connect CTA removal — SOURCE/REGRESSION COMPLETED CI #339 / SCREENSHOT WAITING_OWNER — 2026-11-28

- **Exact validated source/test SHA:** c6206989cb0e30c94578c95b4d9c13bde5d36d71. Implementation 62a89aa3602575062f268c4823a186f034faf9ec; viewport/theme/locale matrix 80fb686609ce60112e0e67d185a23488a71bb0df; Home-to-Connection structural contract 49bc706986600b52f21666abd57ab71bdb1ca9f2; canonical formatter-only follow-up c6206989cb0e30c94578c95b4d9c13bde5d36d71.
- **Owner-approved outcome:** remove only the Connect/Hubungkan CTA and callback from the locked submenu card; keep it informational and preserve state-derived lock presentation, blur/dim, pointer blocking and semantics exclusion. Home top-left Bluetooth remains the single Home entry point to the existing manual Connection flow. Connection sheet, Settings > Bluetooth and BLE/session implementation are unchanged.
- **Files:** lib/dashboard_display_menu.dart, lib/main.dart, test/dashboard_display_menu_test.dart and test/widget_test.dart; no new inventory path was added.
- **Expanded regression:** disconnected card 350/420 dp × EN/ID × Light/Dark; no action buttons, localized copy and viewport bounds. Home connection structural contract verifies the guarded modal, manual coordinator, ConnectionSheetContent, scan/connect callbacks and cleanup.
- **Validation Only #339:** run 46127470525 / job 140925152695, exact SHA c6206989cb0e30c94578c95b4d9c13bde5d36d71, terminal SUCCESS: locked dependencies PASS; formatter 63/0 changed; analyzer 157 info / zero warnings/errors; Flutter tests 362/362 PASS.
- **Recovery history:** #337 and #338 failed only formatter gates while all 362 tests passed. Exact runner formatter output was applied; #339 verifies final formatting.
- **Visual/package boundary:** Build #173 source 478bdfdc5ee18379e07baad5e4dfd8ab598dc2db and its five owner-accepted screenshots predate this patch. The new Home card has not been captured from a package containing c6206989cb0e30c94578c95b4d9c13bde5d36d71. No package was built in CODE_FULL; Build App is postponed by the owner. WP9 overall WAITING_OWNER for fresh screenshot; WP10 NOT STARTED.

### WP5 — Dashboard lock submenu presentation boundary — HISTORICAL INITIAL IMPLEMENTATION — 2026-11-28

- **Exact live base and resulting source:** parent `f44f185103ea1d3a88baa49fe71574b61239ae5d`; implementation/test commits `900740e1ad85ed71dd6e18780c5153799c12d37a`, `4e7e66b8bf1a78faff9dbfe1ecc92fbbd33a913a`, `2239405b9c616abdbc61d0aa27bc88fd6572c715`, `828c42c8c6d7ac17bab0e168ac6fbf063d5abcae`; resulting `main` HEAD `828c42c8c6d7ac17bab0e168ac6fbf063d5abcae`. All commits were direct to main after exact branch/blob preflight; every changed file was read back.
- **Files:** new `lib/dashboard_display_menu.dart`; updated `lib/main.dart`, `lib/jex_animated_icon.dart`, `test/widget_test.dart`; new `test/dashboard_display_menu_test.dart`; updated `test/device_copy_notification_contract_test.dart`.
- **Ownership:** `DashboardScreen` remains the sole BLE/GATT/P1/session/ACK/telemetry/command owner. Dashboard supplies current status and existing guarded Connect callback. The extracted widget is stateless presentation; it does not issue BLE commands or own persistence.
- **Behavior contracts:** disconnection > Adaptive gate > Lock Voltage gate precedence remains; existing tab scope is preserved. Covered submenu input is blocked. Disconnected Connect callback remains Dashboard-owned and button min-height is 48 dp. “Locked at 5V” appears only after 5V telemetry confirmation; otherwise the panel reports return/wait state. EN/ID copy covered.
- **Test correction history:** #244 / run `46055080425` failed with two stale source/format expectations (315 pass / 2 fail); #245 / run `46055568472` failed because formatter transcript text was copied into test files; #246 / run `46055930195` exposed a broad IgnorePointer finder (316 pass / 1 fail). All causes were corrected; no CI gate was weakened.
- **Acceptance:** Validation Only #247 / run `46056210434` / job `140699207905`, exact SHA `828c42c8c6d7ac17bab0e168ac6fbf063d5abcae`, terminal SUCCESS. Locked dependencies PASS; formatter 49 files / 0 changed; analyzer PASS (135 info diagnostics, `--no-fatal-infos`); Flutter suite **317/317 PASS**; summary SUCCESS.
- **Static review:** complete change diff and all affected file read-backs inspected. No P1 UUID/framing/commands/SYNC, BLE scanner ownership, ACK/telemetry truth, storage key/schema, OTA transport, Firebase production, native renderer or release workflow changes.
- **Evidence limits:** widget tests verify Flutter presentation and injected callback semantics, not physical device connection or Android/OEM rendering. No App Build/APK, Android/Kotlin build, physical device operation or visual PASS was performed. UI remains **VISUAL NOT VERIFIED**.
- **Next action:** continue the live `lib/main.dart` Dashboard content/ownership audit. WP0–WP10 remain IN_PROGRESS.

## Content review records

### WP-REPO-1 — repository hygiene and Documentation Validation — 2026-11-29T12:31:48.079+07:00

- .gitignore: added only .kotlin/ for local Kotlin Gradle project data; verified the pattern matches root and android/.kotlin/. Existing Gradle/build rules remain unchanged.
- scripts/check_markdown_links.py: added a deterministic standard-library-only checker using Git's tracked-file inventory. It checks local inline/reference/image links, path and fragment targets, duplicate GitHub-style heading slugs, directory links and repository-root traversal; external URLs, mailto and code fences are excluded. One CI false positive on Flutter Text-[<'key'>]('value') notation was repaired with a narrow recognizer and regression.
- scripts/test_check_markdown_links.py: 19 Python unit tests cover valid/missing targets, heading fragments, fenced and inline code, external/mailto links, reference/image links, duplicate slugs, percent-encoded paths, root-relative paths, traversal, directories, Setext headings, query strings and Flutter keyed-text notation.
- .github/workflows/documentation-validation.yml: push-only main workflow with contents: read, SHA-pinned checkout, persist-credentials: false, bounded concurrency and timeout, Python unit tests and tracked-Markdown check. It uses no secrets, no write token scopes and no publishing/build steps. The operational 00_WORK_STATUS.md path is excluded as a trigger to prevent recursive status-commit CI; all tracked Markdown remains scanned whenever the workflow runs.
- Initial Validation run #1 / 46228927649 failed at the scan after 18/18 tests passed; the immutable report was not edited. Repair commit 08adb285fdec12d8128cff909609acba9398c396 added the parser/test correction.
- Exact-SHA final Validation run #2 / 46229235677 / job 141241094726, commit 08adb285fdec12d8128cff909609acba9398c396, terminal SUCCESS. Hosted log: 19/19 tests PASS; 54 tracked Markdown files checked; zero missing local targets or heading fragments. Runner token scope observed as contents: read.
- Local: Python py_compile PASS; unit tests 19/19 PASS; YAML syntax and workflow-guard review PASS; git diff --check PASS. Local full-corpus link scan NOT RUN because the scratch workspace did not contain all repository Markdown; hosted CI provides this acceptance.
- **Disposition:** all four WP-REPO-1 implementation paths are ADDED/UPGRADED and VERIFIED CI. No App, Firmware, BLE/P1, OTA, backend, signing or Release runtime change. No package built.

### WP0/WP6 — direct-main recovery and read-only Validation Only — 2026-11-27

- **Owner decision:** GitHub state is one branch (`main`) and zero repository rulesets. No secondary branches or PRs; all changes commit directly to main with expected-HEAD protection.
- **Workflow:** Validation Only triggers on relevant main pushes, has `contents: read`, disables persisted checkout credentials, checks formatting read-only, analyzes and runs the full Flutter suite. It never writes formatter output or pushes commits. The PR validator is removed. Guarded Build App workflow is unchanged.
- **Exact evidence:** Validation Only run `45884911511` / job `140133094930`, source SHA `c97a2fdc2698b16339d3f03ff04d992f2a0e7848`, terminal SUCCESS; dependency lock, formatter, analyzer and 233/233 Flutter tests PASS.
- **Path inventory:** recursive tree 147 entries / 101 blobs / 46 trees, not truncated. The File inventory contains 101 unique rows with no missing/stale/duplicate path.
- **Disposition:** direct-main policy and source CI are CLOSED / VERIFIED CI. Full content audit and WP0–WP10 App rework remain IN PROGRESS.
- **Next:** continue CODE_FULL Dashboard state ownership and dependency-ordered App review. REPO_FULL follows only after CODE_FULL closes.

### WP3 — Home NOTIFY presentation extraction — 2026-11-27

- **Implementation:** `HomeNotifyCard` is a stateless fixed 44-dp presentation widget. Dashboard supplies final text, label, theme, connected/error/warning flags and foreground color. Safety/HOT-limit classification, stale command-error suppression, locale and contrast decisions remain in Dashboard; BLE/GATT/P1/session authority is unchanged.
- **Regression:** Flutter widget tests include a fixed-height render check for disconnected and warning states plus existing Home text/geometry contracts.
- **Exact evidence:** source and tests included in main SHA `c97a2fdc2698b16339d3f03ff04d992f2a0e7848`; Validation Only #458849, formatter/analyzer and 233/233 tests PASS. Evidence class: VERIFIED CI. Whole-App screenshot/OEM/device acceptance remains NOT VERIFIED.
- **Disposition:** Home NOTIFY extraction CLOSED / VERIFIED CI; Dashboard architecture/design work remains OPEN.


### WP1 — `analysis_options.yaml` — KEEP / VERIFIED (2026-11-26)

- **Reviewed checkpoint:** `main` HEAD `35959019dfeae2aaecd62ed9c2c7ac4fb11ed150`; file blob `26a17a80d98bcde51b90f61ee57eb2ab59b4ea90`.
- **Role and content:** the root analyzer policy contains only the repository intent comment and `include: package:flutter_lints/flutter.yaml`. It delegates lint definitions to the project dependency instead of copying or forking rule sets in this file.
- **Dependencies and consumers:** `pubspec.yaml` declares `flutter_lints: ^6.0.0` under `dev_dependencies`; `pubspec.lock` pins `flutter_lints 6.0.0` with its hosted checksum. The non-publishing Validation Only workflow includes this path in its main push filter and runs `flutter analyze --no-fatal-infos`, so analyzer changes remain covered by the normal quality gate.
- **Finding / disposition:** the include, manifest declaration and lock entry are consistent. No stale override, duplicate analyzer policy or mismatch was found. The current configuration is intentionally minimal; no change is justified. Disposition: **KEEP / VERIFIED**.
- **Acceptance evidence:** Validation Only #67 / run `45696341946` / job `139494616397` on source `538c0eb760f89cdcf6efb13e0bb4a906d941668e` reported its analyzer step SUCCESS; the job also reports formatter PASS and **219/219 Flutter tests PASS**. This file has the same blob SHA at the reviewed `3595901` HEAD, so the CI analyzer evidence applies to its unchanged contents. Evidence class: **VERIFIED CI** for the cited source SHA; this is not a test executed locally in this interaction.
- **Local validation:** Dart and Flutter executables are not installed in the current execution container. Local formatter/analyzer/test commands are **BLOCKED / NOT RUN**; no local test result is claimed. YAML-specific formatter/test is not applicable to this one-include policy.
- **Scope:** this review changes only the inventory disposition. It does not authorize changes to dependencies, analyzer rules, tests, workflows or App packaging.
- **Next file:** review `pubspec.yaml` and its lockfile/import/workflow consumers as a separate dependency-manifest audit.

### WP1 — `pubspec.yaml` — UPGRADE / CLOSED / READ-BACK VERIFIED (2026-11-26)

- **Reviewed checkpoint:** current `main` HEAD `003bccd6e88b38710557df1d352386665491a254`; manifest blob `a0b8698c7c89efe43bb32b3ac6871c66bfcc873d`; lock blob `7475e368d4c6c237c726a61a38631b75bb84f0c1`; regression test blob after format-only commit `e0851999ca7177e3ef080e0b9c5ad1be10ba062d`.
- **Role and consumers:** this is the Flutter package manifest, defining package identity/version, SDK bounds, direct runtime/dev dependencies and the two registered assets. Every direct package has a source/test or platform integration consumer: Firebase Core/App Check, BLE `flutter_blue_plus`, secure storage, permissions, Phosphor icons, `path` and local SQLite via `sqflite`; Flutter Test and `flutter_lints` serve tests/analyzer. Android integration is resolved through Flutter's Gradle plugin loader and the tracked platform manifest/services. Both `assets/jexfyzcooler.png` and `assets/jexfyzicon.png` are present in the repository and declared here.
- **Finding / repair:** the prior Dart lower bound `>=3.9.0` was below the resolved dependency graph's lockfile minimum `>=3.13.0`, and the manifest omitted the lockfile's Flutter SDK minimum `>=3.38.4`. Validation Only and guarded Build App workflows use Flutter `3.47.2`. Updated `environment.sdk` to `>=3.13.0 <4.0.0`, added `environment.flutter: '>=3.38.4'`, and changed only the root `sqflite` constraint from exact `2.4.2` to `^2.4.2`. A nearby comment explains that the lockfile preserves the exact resolved release/CI version.
- **Dependency/lock invariants:** no package version was upgraded, removed or added. `pubspec.lock` is unchanged and still pins `sqflite 2.4.2`; all other resolved package versions and checksums remain unchanged. App version `1.0.0+3` and both asset declarations remain unchanged. The locked graph and root constraints are now consistent.
- **Regression repair:** `test/usage_statistics_test.dart` now asserts that the root manifest uses the intended caret range rather than pinning the exact package version, while preserving the assertions for local SQLite tables/schema/upgrade path and the exclusion of Firebase persistence. The file was restored from the verified pre-edit baseline before applying this one-assertion/comment change.
- **Validation evidence:** local YAML parsing and manifest/source/asset structural checks PASS. Validation Only #72 / run `45700008025` / job `139507345524` completed SUCCESS on input source `27ac09c5b77401c37f5fdbfd575001bab5ea9544`: locked dependency resolution (`flutter pub get --enforce-lockfile`) PASS; formatter applied and post-format verification PASS; analyzer PASS (106 info-level notices, no warning/error failures); Flutter tests **219/219 PASS**. The same job committed the formatter-only child `003bccd6e88b38710557df1d352386665491a254` with message `style: format Dart sources and tests`; it touched exactly 12 paths under `lib/` and `test/` and is the current main HEAD. The commit parent is the tested source SHA. No further run was triggered by the bot's GITHUB_TOKEN push, so CI evidence is labelled against the parent source; the child is strictly the workflow's Dart formatter output, and the job's post-format check was PASS.
- **Local toolchain boundary:** Flutter, Dart, Gradle and ADB are unavailable in the execution container. Local Dart format/analyzer/Flutter tests are **BLOCKED / NOT RUN**. The local YAML parser/structural checks are STATIC SOURCE CHECK evidence, not Flutter test execution.
- **Release boundary:** the manifest/test changes and formatter commit are not included in the immutable Build #167 APK. No Build App, APK, signing, tag, Release or asset operation occurred.
- **Scope/disposition:** change is limited to SDK lower bounds, the `sqflite` root version range/comment and its regression assertion; no dependency upgrade or lockfile rewrite was performed. Disposition: **UPGRADE — CLOSED / READ-BACK VERIFIED**.
- **Next file:** audit `pubspec.lock` independently as the exact resolved dependency graph: direct/transitive declarations, SDK constraints, package sources/checksums, platform packages and correspondence to the manifest/workflows. Do not update package versions unless a specific mismatch or defect is demonstrated.

### WP1 — `pubspec.lock` — KEEP / VERIFIED (2026-11-26)

- **Reviewed checkpoint:** current `main` HEAD `46ab7901341a5dda943c756f9ba01efdf72bf4c6`; lock blob `7475e368d4c6c237c726a61a38631b75bb84f0c1`; matching manifest blob `a0b8698c7c89efe43bb32b3ac6871c66bfcc873d`.
- **Role and graph:** generated Flutter package lock containing 91 package records: 9 direct runtime, 2 direct development, and 80 transitive/SDK-support records. The 11 direct package declarations match `pubspec.yaml` one-for-one. Each locked direct hosted version satisfies its declared caret constraint; `flutter` and `flutter_test` are SDK dependencies.
- **Integrity/source structure:** 87 hosted package records resolve from `https://pub.dev` and each includes a SHA-256 checksum. Four packages are supplied by the Flutter SDK. No Git or path package source is present. Locked platform-interface/implementation families exist for Firebase Core/App Check, BLE, secure storage, permission handling and SQLite/sqflite. This verifies the lock graph's declared package structure, not runtime behavior on every platform.
- **SDK correspondence:** lockfile Dart constraint `>=3.13.0 <4.0.0` and Flutter constraint `>=3.38.4` exactly match the current manifest environment bounds. The locked `sqflite 2.4.2` satisfies the manifest's `^2.4.2`; no package is outside the current direct constraints.
- **Workflow consumers:** Validation Only and the read-only PR validator both use Flutter `3.47.2` and run `flutter pub get --enforce-lockfile`. The PR workflow has `contents: read`, disables checkout credential persistence and cache, and does not write files. Validation Only's formatter commit is explicitly restricted to `lib/` and `test/`; it does not regenerate or stage `pubspec.lock`.
- **Acceptance evidence:** Validation Only #72 / run `45700008025` / job `139507345524` recorded locked dependency resolution PASS on input source `27ac09c5b77401c37f5fdbfd575001bab5ea9544`. The current `main` manifest and lock blobs are byte-identical to those at that tested input SHA, so that specific CI dependency-resolution evidence applies to the same manifest/lock contents. This is **VERIFIED CI** from the recorded run, not a run executed during this Diskusi session.
- **Local validation boundary:** Flutter/Dart executables are unavailable in the current ChatGPT execution container. No local `flutter pub get`, formatter, analyzer or test was run. This interaction's package/constraint/source checks are **STATIC SOURCE CHECK** only.
- **Finding / disposition:** no missing/extra direct package, out-of-range locked direct version, SDK-bound mismatch, non-pub.dev hosted source, absent hosted checksum, or Git/path dependency was found. Rewriting the lockfile would create churn without correcting an evidenced defect. Disposition: **KEEP / VERIFIED**; lockfile remains unchanged.
- **Next file:** `README.md` remains the next inventory entry for the separate repository-wide content audit. The audit remains incomplete; the 12 formatter-only Dart files still require individual content review.

### WP0 — `README.md` — KEEP / VERIFIED (2026-11-26)

- **Reviewed checkpoint:** `main` HEAD `0f6a5e1e1edb7ec8f6898211c5b17022c6666baa`; README blob `f6232cb8685202f43d0b68c06feb5455d86e96fa`. The complete 64-line / 6,557-byte file was inspected.
- **Role and consumers:** root project entrypoint and navigation index. It routes users and repository-aware agents to the canonical Master Prompt, workspace prompts, status/checkpoint, current-state and handover documents, skill index, App/design references, protected Firmware/OTA notes and evidence ledgers. Repository search also confirms the guarded Build App source-archive step explicitly includes `README.md` in the corresponding source ZIP; no release workflow change is included in this review.
- **Link/reference audit:** all 31 Markdown path links in README were resolved against the current recursive tree (142 entries; `truncated=false`); no missing path was found. No external URL dependency was embedded in README. Duplicate links in separate navigation sections are intentional cross-entry points, not broken references.
- **Finding / disposition:** content accurately describes the repository purpose, three isolated workspaces and permissions, current memory/navigation authorities, twelve reusable skills and release boundaries. It does not fork the Master Prompt into a second policy or duplicate product/build chronology. No obsolete path, inaccurate skill count or actionable content defect was found. Rewriting it as part of the App UI redesign would add unrelated churn. Disposition: **KEEP / VERIFIED**.
- **Acceptance evidence:** complete content review and internal-link/path check **PASS — STATIC SOURCE CHECK**. README remained unchanged from the Validation Only #72 tested source; that Flutter validation did not validate Markdown content. No Markdown linter was available or required by this review; no Flutter test, formatter, analyzer, build or screenshot is claimed for README.
- **Scope:** inventory row and this audit record only. `README.md`, source, tests, workflow, assets and package/release configuration remain unchanged. No source ZIP/APK or Release operation was initiated.
- **Next file:** `SKILLS_INDEX.md` (next inventory entry). Continue the remaining file review one path at a time; the 12 formatter-touched Dart files remain pending separate content review.

### WP0 — `SKILLS_INDEX.md` — UPGRADE / CLOSED / READ-BACK VERIFIED (2026-11-26)

- **Reviewed checkpoint:** `main` HEAD `e1e5e1ed08da968f0cedc0bf26e4c52d9f13f84a`; prior index blob `79491279a7720f85bff0940439b94bb4d3343403`. The full 116-line capability/skill index was inspected; updated blob `cd8924f7eebbb815f204a5ae34d517dbcb8ea773`.
- **Role and consumers:** single catalogue for the 12 canonical project skills, 12 GitHub Copilot mirror paths, current product-design references, connected tool families, local engineering environment and task-to-tool boundaries. Search confirms active references from `AGENTS.md`, `README.md`, `MASTER_PROMPT.md`, `MEMORY_INDEX.md`, `PROJECT_STATE.md`, `HANDOVER.md`, `CHAT_TRANSFER.md`, `CHAT_TRANSFER_PROMPTS.md` and historical `CHANGELOG.md`; their roles remain compatible with the updated index.
- **Skill-library check — STATIC SOURCE CHECK:** current recursive tree lists 12 `.agents/skills/*/SKILL.md` canonical skills and 12 `.github/skills/*/SKILL.md` mirrors. All 12 canonical/mirror blob SHA pairs are equal; no skill file was modified.
- **Capability correction:** this session's available tool catalogue confirms GitHub, Figma, Context7, file/skill, and automation tool families, plus general web product search. It did **not** expose a dedicated Shopee connector. The former Shopee-specific capability row and session claim were replaced with a precise web product-discovery statement; this does not claim Shopee account/listing integration.
- **Environment correction:** live container checks on 2026-11-26 report Git 2.47.3, Python 3.13.5, OpenJDK/Javac 21.0.12.1; `flutter`, `dart`, `gradle`, `adb`, `arduino-cli` and `idf.py` are absent from PATH. The environment heading/date and exact absence boundary were refreshed. Do not infer availability from an older environment snapshot.
- **Finding / disposition:** the skill catalogue and product-design routing remain accurate; no new skill or connector is justified. Updating the current capability/toolchain facts prevents a false implication of Shopee-specific access and stale SDK availability. Disposition: **UPGRADE — CLOSED / READ-BACK VERIFIED**.
- **Acceptance evidence:** full content review, 12/12 mirror-hash comparisons and tool/runtime inventory are **STATIC SOURCE CHECK**. The Markdown file has no Markdown-link destinations requiring path repair; path consumers were searched. No Flutter formatter, analyzer, unit/widget tests, build, or visual/device checks apply to this index; the local Flutter toolchain is unavailable. No CI was started.
- **Scope:** `SKILLS_INDEX.md` and its disposition/record in this inventory only. No skills, source, tests, workflows, dependency files or assets changed; no plugins were installed or external operation started.
- **Next file:** `CHAT_RULES.md` in current tree order; continue WP0 one path at a time. Twelve formatter-touched Dart files remain pending individual review.

### WP0 — `CHAT_RULES.md` — KEEP / VERIFIED (2026-11-26)

- **Reviewed checkpoint:** `main` HEAD `55ae74be4bc996b2200a4db12ebc6f68cdaa6c69`; file blob `49677fd773ad434c09991ee6ee8c401007c01ebc`. The complete 18-line compatibility pointer was inspected.
- **Role and consumers:** preserves existing repository/chat-transfer links while routing all command permissions and policy to `MASTER_PROMPT.md`. It describes the three dedicated workspaces and directs owners to the three matching prompts in `CHAT_TRANSFER_PROMPTS.md`; it does not create a competing rule source.
- **Reference audit:** repository search confirms current references from `README.md`, `MASTER_PROMPT.md`, `CHAT_TRANSFER_PROMPTS.md`, `MEMORY_INDEX.md`, `PROJECT_STATE.md`, `HANDOVER.md`, and the documentation-governance skill pair. Historical references in `CHANGELOG.md` and immutable archives are intentional. The linked `MASTER_PROMPT.md` and `CHAT_TRANSFER_PROMPTS.md` exist in the live tree; no broken path or migration is required.
- **Finding / disposition:** the file clearly labels itself as a compatibility pointer, defers to the canonical operating authority and avoids duplicating authorization or safety rules. It remains useful for legacy links and onboarding. No content change is justified. Disposition: **KEEP / VERIFIED**.
- **Acceptance evidence:** complete content review and repository path/caller search **PASS — STATIC SOURCE CHECK**. No Markdown linter, formatter, Flutter analyzer/test, build or visual check was run or applicable to this pointer; no external operation was initiated.
- **Scope:** register disposition and this record only. `CHAT_RULES.md`, source, tests, config, workflows, assets and release artifacts remain unchanged.
- **Next file:** `CHAT_TRANSFER_PROMPTS.md` in current tree order. Continue the file-by-file WP0 audit; the 12 formatter-touched Dart files remain pending individual content review.

### WP0 — `CHAT_TRANSFER_PROMPTS.md` — UPGRADE / CLOSED / READ-BACK VERIFIED (2026-11-26)

- **Reviewed checkpoint:** `main` HEAD `b3378c99fd95a28be939737af583c74af7b703c0`; prior file blob `a8804f75a20c96e0292d26eabd2ee3ba7ff28cf9`; corrected file blob `ebf275817689ab9a64274e87cb4cb6e5d337b658`. The complete 178-line, three-prompt file was inspected.
- **Role and consumers:** provides the exact three first-message workspace payloads (Diskusi, CODE_FULL and guarded Build App) and onboarding instructions. Direct consumers include `README.md`, `MASTER_PROMPT.md`, `AGENTS.md`, `HANDOVER.md` and `BUILD_NOTES.md`; their current references resolve and retain the intended separation. Current Prompt 2 contains the owner-approved App WP0–WP10 scope and hard exclusions.
- **Finding / repair:** Prompt 2's startup block hard-coded the historical 3/96 audit count and told the next session to start at `README.md`, which became stale once WP0 dispositions advanced. Replaced this with a live-tree/register instruction: recalculate current disposition counts, resume at the first unreviewed live inventory path, and individually review formatter-touched Dart files still pending. This prevents duplicated audit work without changing authorization or the owner-approved work package.
- **Structure / safety check — STATIC SOURCE CHECK:** exactly three prompt headings remain; Prompt 1 remains Diskusi read-only; Prompt 2 remains CODE_FULL with App-only code/docs/tests/static-audit scope and protected exclusions; Prompt 3 remains the separate guarded Build App workspace. The stale 3/96/README startup text is absent and the dynamic live-register instruction is present. No prompt's permissions were widened.
- **Acceptance evidence:** full text review, consumer search and three-prompt/stale-checkpoint assertions **PASS — STATIC SOURCE CHECK**. Current environment command inventory confirms Git 2.47.3, Python 3.13.5 and OpenJDK 21.0.12.1; Flutter, Dart, Gradle and ADB are **NOT FOUND**. No Flutter format/analyzer/test, Android build, visual screenshot or device test was run. No CI or external operation was started.
- **Scope:** one stale startup instruction in Prompt 2 plus its register row/record. No source, tests, dependency files, workflow, Firmware, assets, APK, Release, signing or device files changed.
- **Next file:** `CHAT_TRANSFER.md` (active checkpoint). Refresh its bounded checkpoint for CODE_FULL recovery and then continue WP0 at the next unreviewed path after `CHAT_TRANSFER_PROMPTS.md`.

### WP0 — `CHAT_TRANSFER.md` — UPGRADE / CLOSED / READ-BACK VERIFIED (2026-11-26)

- **Reviewed checkpoint:** prior `main` HEAD `f13924f85350fe187d3e066e9d80c6e76381c7aa`; prior file blob `fd80756a13c93abc49044641a164fde033ca3b5a`; updated file blob `8503075a7842411e5c465114e9956d0682c55ec8`; checkpoint commit `6ef502cd238ce40060390045b779e9f613591a04`. The complete 46-line file and its bounded checkpoint markers were inspected.
- **Role and consumers:** single rolling handoff checkpoint read between `ACTIVE_CHECKPOINT_START/END`; `MASTER_PROMPT.md` defines this boundary and root onboarding/agent documents link to the file. The checkpoint must not duplicate the full policy or historical build ledger.
- **Finding / repair:** prior active content was a Diskusi restore and still said implementation had not started, directed the next session to open a separate Code chat, and retained the obsolete 3/96 / README-first position. Replaced only the bounded active checkpoint with a concise `CODE_FULL` recovery state: current HEAD/tree, seven dispositions, next file, CI/Actions/release evidence, toolchain absence, protected invariants/exclusions and WP1 evidence limits. No archived history or separate build ledger was added.
- **Acceptance evidence:** exact marker pair, new active workspace/state and required continuation fields are verified by file read-back. Result: **PASS — STATIC SOURCE CHECK**. No Markdown linter/formatter or Flutter tests apply to the checkpoint; no local Flutter tests/build/device checks were run.
- **Scope:** bounded checkpoint content plus this register row/record. No source, tests, config, workflows, Firmware, OTA, Firebase, assets or release artifacts changed.
- **Next file:** `PROJECT_STATE.md` (current-only project state summary). Refresh its former “planning only / 3 of 96 / next README” statements against live evidence; then reconcile `HANDOVER.md`.

### WP0 — `DESIGN_NOTES.md` — UPGRADE / CLOSED / READ-BACK VERIFIED (2026-11-26)

- **Reviewed checkpoint:** `main` HEAD `c1417f003ff463850e9ffff9ddf6d9c78b5ed674`; prior design-note blob `ff5b4de94342a713ed14c613fb2732cc7bdd3edc`; corrected blob `a78900bf8bf9119ed3d298ade34d6bb1dad57e31`. The complete 335-line file (including the Build #167 UI baseline, 2026-11-26 full redesign brief, screen contracts and historical accepted designs) was inspected.
- **Role and authority:** canonical record of owner-approved screen-specific layout/interaction contracts and current visual baseline. `PRODUCT_DESIGN_CONSTITUTION.md` owns cross-screen principles; `VISUAL_QUALITY_GATE.md` owns screenshot-based acceptance; `APP_NOTES.md` owns current behavior/data contracts; live source/tests determine actual implementation. The new “Quiet Luxury / Precision Instrument” brief is explicitly not a new brand/font/palette/asset approval and keeps the WP0–WP10 incremental sequence.
- **Consumers and path audit:** repository search verified references from `README.md`, `00_WORK_STATUS.md`, `MASTER_PROMPT.md`, `MEMORY_INDEX.md`, `PROJECT_STATE.md`, `HANDOVER.md`, `CHAT_TRANSFER.md`, `CHAT_TRANSFER_PROMPTS.md`, `SKILLS_INDEX.md`, `APP_NOTES.md`, `FIRMWARE_NOTES.md`, `APP_PREBUILD_AUDIT.md`, `PRODUCT_DESIGN_CONSTITUTION.md`, `VISUAL_QUALITY_GATE.md`, `BUILD_NOTES.md`, the Flutter/design skills, and historical `CHANGELOG.md`/immutable archive. The file contains one external MDN named-colors reference and no internal Markdown path links. All current referenced canonical files exist in the complete tree (142 entries, `truncated=false`).
- **Finding / repair — Usage Statistics consistency:** the “Usage Statistics density and performance follow-up — current main” paragraph incorrectly said the visible `Observed` row remained and its status still cited Build #162 / 188 tests. The live `lib/usage_statistics.dart` UI source contains no rendered `Observed` label; `test/usage_statistics_test.dart` explicitly asserts `find.text('Observed')` is `findsNothing` (line 1158); `APP_NOTES.md` confirms the current visible summary is Min/Avg/Max only, with Observed / More details / Last sample removed while internal aggregates remain. Corrected the design note to reflect Min/Avg/Max-only presentation, retained analytics aggregates and the current Build #167 / 205-of-205 package suite. The long-duration Android CPU/memory soak and screenshot visual acceptance remain **NOT VERIFIED**.
- **Preserved contracts:** Build #167 Home image remains flex 14, uniform 1.08× right-anchored scale, `BoxFit.contain`, seven 45-dp metrics, transparent square artwork and protected 360-dp DPI transform. EN/ID, Light/Dark, Phosphor, Connection's 40–42 dp legacy controls, 48-dp new target intent, P1/telemetry truth, command/ACK/confirmed state, hardware-coupled Fan/LED/Peltier motion, Usage Statistics schema v2/v1→v2, 30-day retention, raw 1-Hz samples, HOT freshness, explicit gaps, gap-safe decimation and 64+8+1 writer queue remain protected. Floating Monitor stays a native Canvas/WindowManager surface and a Flutter telemetry projection; Firmware Update remains presentation-only.
- **Finding / disposition:** two stale Usage Statistics display/package statements were corrected; no new design tokens, font, palette, asset or layout contract was introduced. Historical design/build records were retained rather than rewritten. Disposition: **UPGRADE — CLOSED / READ-BACK VERIFIED**.
- **Acceptance evidence:** complete file review, consumer search, Markdown link/path inspection, current source/test comparison and exact text read-back **PASS — STATIC SOURCE CHECK**. No Flutter test, formatter, analyzer, Android build, screenshot or device validation was executed for this documentation-only correction; local Flutter/Dart/Gradle/ADB remain unavailable. No CI or external process was triggered.
- **Scope:** `DESIGN_NOTES.md` plus this register row/record only. No App source/test/config/workflow, assets, Firmware, OTA, Firebase, APK, Release, signing or device file changed.
- **Next file:** `FIRMWARE_NOTES.md` in live inventory order. Continue WP0 one file at a time; the 12 formatter-touched Dart/test files remain individually pending content review.

### WP0 — `FIRMWARE_NOTES.md` — PROTECTED / NO CHANGE (2026-11-26)

- **Reviewed checkpoint:** `main` HEAD `d868284ab082c3a64b326f6f60a53fe3bb189eed`; document blob `47ca7c0fcfe56dd3a137060357f3b4ea81484899`. Complete 172-line / 28,863-byte contents were reviewed, including the owner field report, BLE identity limitation, pinout, timing/safety contracts, Lock Voltage/Touch requirements, App-to-Firmware telemetry boundaries, OTA restrictions and evidence/incident routing.
- **Role and consumers:** durable Firmware/hardware contract, not an App implementation note. Search confirms consumers/references from `README.md`, `MASTER_PROMPT.md`, `MEMORY_INDEX.md`, `FIRMWARE_TECHNICAL_REFERENCE.md`, `BLE_APP_AUTH.md`, `OTA_PROTECTION.md`, `OTA_REGRESSION_MEMORY.md`, `VOLTAGE_TRANSITION_MEMORY.md`, the BLE/ESP32 safety skill definitions and App subject references. Historical archive references are intentionally retained. The file contains no Markdown link destinations requiring path repair.
- **Finding / protection:** requirements and status labels explicitly distinguish source implementation, App/Dart hosted CI, owner-reported field use, Firmware compilation/BIN provenance, OTA, and physical device evidence. The latest field report remains clearly **USER-REPORTED** (Firmware V7.2 + App Build #159 as of 2026-11-13); it does not claim Build #167 is installed or prove physical/thermal acceptance. BLE App-only identity stays BLOCKED / NOT IMPLEMENTED and Online OTA's certificate-authentication limitation stays explicit. These are protected hardware/security contracts and are not being rewritten as part of the App UI work.
- **Cross-reference finding (not changed):** the opening baseline sentence still labels blob `140e758e7101cadc3ccc58cc5c52e49534b0032c` as the active Firmware sketch, while the live recursive `main` tree identifies `firmware/JEXFYZ-V7.2.ino` as blob `842e2a3952739001b232a3d9e327c592ff9a6b5a`. The later V7.2 implementation checkpoint in this same document already cites `842e2a...`; several related protected notes also retain the older fingerprint. This is a documentation-pointer discrepancy only; source behavior/version are not inferred from the hash. A correction would touch the protected Firmware/OTA/BLE subject-note set and is outside this App-only authorization, so it is recorded for a separately scoped documentation review.
- **Disposition:** **PROTECTED — NO CHANGE**. No Firmware source, version, sketch filename, technical reference, OTA/BLE security document, Firebase, BIN, Release, flash or device file was edited. Do not treat this as a pass on Firmware behavior or physical safety.
- **Acceptance evidence:** complete content inspection, repository consumer search, current tree/path check and exact live sketch blob comparison **PASS — STATIC SOURCE CHECK** for this audit decision. No Arduino compile, Firmware test, BIN, Firebase, OTA, flashing, NVS power-cycle or physical operation was run or authorized. No App test/build is claimed for this Firmware reference.
- **Next file:** `firmware/FIRMWARE_TECHNICAL_REFERENCE.md` (next inventory path). Continue its review as a protected reference only; do not repair Firmware claims or source fingerprints under this App-only work package.

### WP0 — `firmware/FIRMWARE_TECHNICAL_REFERENCE.md` — PROTECTED / NO CHANGE (2026-11-26)

- **Reviewed checkpoint:** `main` HEAD `b5dea79c4b62b4b3100b4cbb134080af99f9ae9e`; technical-reference blob `004923c4638398b11bec5d9136d006f3b33515a0`. The complete 91-line document was inspected.
- **Role and consumers:** canonical source-level Firmware architecture, GPIO/timing/safety, voltage/Peltier transitions, Hotside/Adaptive, Touch/LED/persistence, OTA and evidence reference. It is referenced by `README.md`, `MASTER_PROMPT.md`, `MEMORY_INDEX.md`, `FIRMWARE_NOTES.md`, `BLE_APP_AUTH.md`, `OTA_PROTECTION.md`, `OTA_REGRESSION_MEMORY.md`, `VOLTAGE_TRANSITION_MEMORY.md`, and the canonical/mirrored ESP32-C3 safety skills. Historical and protected source-link paths remain resolvable; the file has no Markdown link destinations requiring repair.
- **Protected-scope finding:** the document correctly states that Firmware telemetry owns physical state, App ACK does not prove outputs, and source-contract tests do not prove Arduino compilation, BIN provenance, NVS power-cycle, electrical/thermal safety, BLE security or OTA/device behavior. These contracts are outside the owner-approved App-only code work package and were not edited.
- **Discrepancies recorded, not repaired:** the “Current source blob” still identifies `140e758e7101cadc3ccc58cc5c52e49534b0032c`, whereas the live recursive tree identifies the active `firmware/JEXFYZ-V7.2.ino` as `842e2a3952739001b232a3d9e327c592ff9a6b5a`. The note also says the opening sketch comment still says V7.1; the live sketch header now reads “Firmware V7.2 source.” These are documentation/reference drifts, not evidence that the active sketch source/version is wrong. Because the reference is a protected Firmware contract and this workspace has no Firmware-doc repair authorization, leave it unchanged and record the discrepancy for a separately authorized Firmware documentation pass.
- **Disposition:** **PROTECTED — NO CHANGE**. No Firmware source/BIN/version, App source, test, workflow, OTA, Firebase, release, signing, flashing or device file changed.
- **Acceptance evidence:** full document review, current tree/blob identity, live sketch header (first 40 lines), consumer search and path checks **PASS — STATIC SOURCE CHECK** for the protection decision only. No Arduino compile, Firmware tests, BIN generation, OTA, flashing, physical hardware or thermal/electrical check was run or authorized.
- **Next file:** `firmware/JEXFYZ-V7.2.ino` (next inventory entry). Record it as a Firmware-protected source path only; do not perform functional source review, edit, compile or operation in this App-only workspace.

### WP0 — `firmware/JEXFYZ-V7.2.ino` — PROTECTED / NO CHANGE (2026-11-26)

- **Reviewed checkpoint:** live `main` before this register update: `106e3c819c8aaeaf8928058abfc875bf4bce4f1c`; recursive tree `142 entries / 96 blobs / 46 trees / truncated=false`. The tree contains exactly one active `firmware/*.ino`: `firmware/JEXFYZ-V7.2.ino`, blob `842e2a3952739001b232a3d9e327c592ff9a6b5a`, 177,751 bytes. Only the first 40 lines were fetched to confirm the filename-matching V7.2 header; no functional source review was performed.
- **Role and authorization:** active ESP32-C3 Firmware sketch containing hardware control, BLE/P1, thermal/rail safety, Touch/LED and OTA behavior. The current owner request explicitly excludes all Firmware/BIN work and reserves Firmware edits for a separate explicitly scoped request with the Firmware safety skill/references. This App-only audit cannot authorize a functional review, edit, compile, BIN, Firebase, OTA, flash or device operation.
- **Disposition:** **PROTECTED — NO CHANGE**. Keep the single current sketch and its versioned filename untouched. The current tree's one-sketch count and V7.2 header are inventory evidence only; they are not proof of compilation, BIN provenance, installed-device identity, thermal/electrical safety or physical behavior.
- **Acceptance evidence:** recursive tree/path identity and first-line/header inspection **PASS — STATIC SOURCE CHECK** for the protection decision. Arduino-ESP32 Core 3.3.7 compile, tests, BIN, NVS, OTA, flashing, BLE/Touch/rail/thermal and physical validation are **NOT RUN / UNVERIFIED** under this authorization.
- **Scope:** no bytes of the Firmware sketch or any Firmware/BIN/Firebase/OTA/device artifact were changed.
- **Next file:** `HANDOVER.md` in live inventory order. Review whether its immediate-next-action role is concise/current and reconcile links with the already refreshed CODE_FULL checkpoint.

### WP0 — `HANDOVER.md` — UPGRADE / CLOSED / READ-BACK VERIFIED (2026-11-26)

- **Reviewed checkpoint:** prior `main` HEAD `de2f6c74aebcdccf75068b958af827e81ca5d45f`; prior handover blob `2e3a1899c1074ee7dd7911cea8b22e102b922b37`; corrected blob `ef841269dc6232e3dd307e02d1b352413838fa4d` (13/96 update commit `838accc7f1065bc21ffe346b721f43549a45167d`). The complete prior 120-line / 26,376-byte file was inspected.
- **Role and consumers:** immediate next-action handover. Current links/references from `README.md`, `MASTER_PROMPT.md`, `CHAT_TRANSFER_PROMPTS.md`, `CHAT_TRANSFER.md`, `PROJECT_STATE.md` and memory governance are preserved. Repository search found no `HANDOVER.md#...` anchor references.
- **Finding / repair:** the former file repeated the three-workspace setup, Workflow v2 policy, Gemini risk review, Diskusi restore, Build #167 artifact hashes, historic WP1 checkpoints and obsolete 8/96 / README-first instructions. Those are already retained in their authoritative locations (`MASTER_PROMPT.md`, `APP_PREBUILD_AUDIT.md`, `PROJECT_STATE.md`, `CHAT_TRANSFER.md`, `APP_BUILD_REPORT.md`, `CHANGELOG.md` and immutable archives). The handover is now a concise 17-line CODE_FULL action packet with live audit position, exact current next file, #72 historical CI boundary, local tooling blockers, Build #167 package boundary and hard exclusions. No unique historical evidence was deleted.
- **Acceptance evidence:** current active workspace, 12/96 progress, protected exclusions, CI/evidence qualifiers and single next action were verified by exact read-back; obsolete Diskusi/Gemini history is absent. Result: **PASS — STATIC SOURCE CHECK**. No build, Flutter test, formatter, analyzer, screenshot or device check was run for this Markdown rewrite.
- **Scope:** `HANDOVER.md` and this register row/record only. No source/tests/config/workflows/Firmware/OTA/Firebase/package/release/device files changed.
- **Disposition:** **UPGRADE — CLOSED / READ-BACK VERIFIED**.
- **Next file:** `lib/app_settings.dart` in the live inventory. Review persisted keys/defaults, theme/language ownership, side effects, callers and tests before proposing any App-only source change.

### WP0 — `lib/app_settings.dart` — KEEP / VERIFIED (2026-11-26)

- **Reviewed checkpoint:** `main` HEAD `b92027b29a6349908376f2bc5544039eb71d764b`; current file blob `1a1f1482eddc47914755c484d4301b30dbb16e31`, 66,079 bytes / 1,894 lines. The complete file was inspected. Pre-formatter CI input source `27ac09c5b77401c37f5fdbfd575001bab5ea9544` contains blob `da9dd8239f6903fb90b53ab1ad3cf5834c3d9675` (66,179 bytes / 1,904 lines).
- **Role / state ownership:** one source for the small persisted `AppSettings` model, app-level preference persistence, shared `ValueNotifier` projections, known-cooler identity storage, bilingual `JexText` lookup/format/relocalization, app themes and compact Settings/Connection typography. It does not own BLE/GATT, device output state, or runtime telemetry.
- **Persisted compatibility contracts:** `jexfyz_app_settings_v2` stores enum names `language`/`theme` and the `notifySafety`, `notifyFirmware`, `notifyBluetooth`, `autoConnect` booleans. New/malformed defaults remain English, `defaultTheme`, notifications enabled and Auto Connect disabled (Manual). Firmware notification deduplication uses separate `jexfyz_last_firmware_notice`. Known cooler identity uses `jexfyz_known_cooler_remote_id_v1`, trims/ignores blank IDs, and exposes only the known remote ID through its notifier. These keys, enum names, defaults and JSON fields are preserved; no storage identity/schema migration is justified.
- **Caller / side-effect map:** `main.dart` loads AppSettings and known cooler identity after the official-build gate, before Firebase initialization and app mount; it observes language and Auto Connect changes. Its passive reconnect path requires the stored preference, known remote ID, scan/connect permissions, Bluetooth adapter readiness and legacy location readiness; it saves the cooler remote ID only after GATT discovery and the P1 `SYNC/SYNC_READY` flow completes. The existing BLE owner remains in `main.dart`. `floating_monitor.dart` consumes the notifiers for Settings/theme and persists language, theme, notification and Auto Connect choices through `AppSettingsStore.save`; native notification-language updates remain a separate bridge. `usage_statistics.dart` consumes the language notifier for presentation. Firmware-notice de-duplication is called from the existing presentation path; no OTA transport/trust/recovery code was changed.
- **Localization inventory — STATIC SOURCE CHECK:** bounded parsing of the `JexText._values` map found **353 unique keys**, with exactly one English and one Indonesian value for every key; no duplicate IDs, missing locale values or mismatched named-placeholder sets were found. The current `test/localization_contract_test.dart` scans 353 matching entries, checks locale presence and placeholder parity, and exercises inline bilingual placeholder parity. `JexText.of` asserts on missing keys/locale values in debug; `JexText.format` asserts on unresolved placeholders; `formatNumber` retains EN/ID numeric display separators without changing stored/protocol values. Current `APP_NOTES.md` states the 353-key inventory; the separate 354-key statement belongs to its explicitly historical 2026-11-14 source baseline and was not rewritten.
- **Theme/design contracts:** `defaultTheme` remains the approved dark Settings theme with the hybrid Home header/content behavior supplied by the two palette helpers; light/dark foreground/surface mapping and compact Settings/Connection typography stay centralized here. `PRODUCT_DESIGN_CONSTITUTION.md` and `DESIGN_NOTES.md` remain authoritative for the protected 360-dp/DPI, visual identity and compact Connection contracts. No new palette, font, global TextScaler change or design token was introduced.
- **Formatter-side-effect audit:** current `app_settings.dart` and the corresponding `27ac09c` blob have identical 8,775-token Dart lexical sequences after whitespace and formatter-only trailing-comma normalization; comments/string literals and semantic tokens were retained. The same normalized token comparison is equal for the live caller paths `lib/main.dart`, `lib/floating_monitor.dart` and relevant `test/localization_contract_test.dart`, `test/widget_test.dart`, `test/floating_monitor_layout_contract_test.dart` and `test/firmware_qc_contract_test.dart`. This is a static lexical comparison, not a Dart AST parse or executed formatter.
- **Regression / coverage assessment:** Validation Only #72 / run `45700008025` / job `139507345524` ran on exact parent source `27ac09c` and recorded locked dependency resolution, formatter post-check, analyzer and **219/219 Flutter tests PASS**. The current source/callers/relevant tests are token-equivalent to that tested input apart from formatter whitespace/trailing commas, so this is applicable **VERIFIED CI** evidence for those contents; it is not a test executed locally in this interaction. Current widget tests check the Manual default and basic AppSettings parsing, theme helpers/default, passive Auto Connect prerequisites; localization tests check all 353 key pairs/placeholders.
- **WP1 regression disposition:** the separate `test/app_settings_store_test.dart` now includes seven test-only failure-injection cases covering settings load/read failure, settings save/write failure and notifier-before-write ordering, firmware notice blank/read/write error handling, and KnownCoolerStore load/read, save/write and clear/delete failures. Together with the seven pre-existing normal-path tests, Validation Only #217 verifies all **292 App tests PASS** including the new cases. Production error semantics and compatibility keys were preserved. Real Android secure-storage behavior remains unverified; do not infer physical keystore behavior from the plugin mock.
- **Finding / disposition:** no source defect, wrong owner, duplicate storage key, missing locale, placeholder mismatch, stale current comment or formatter semantic delta was demonstrated. The file already satisfies its current AppSettings/localization/theme ownership contract. Disposition: **KEEP / VERIFIED**; retain source unchanged.
- **Acceptance evidence:** full file inspection, caller and test map, persisted-key/default inspection, 353-key structural/placeholder check and normalized token comparison **PASS — STATIC SOURCE CHECK**. Validation Only #72 is **VERIFIED CI** on the token-equivalent parent input. Local Dart formatter, analyzer, focused tests and full Flutter suite are **BLOCKED / NOT RUN** because Flutter/Dart are not installed in this runtime. No screenshot, Android build, device, BLE/P1 or physical behavior was validated.
- **Scope:** register row and this file review record only. `lib/app_settings.dart`, callers, tests, storage keys, configuration, workflows, Firmware, OTA, Firebase and release artifacts remain unchanged.
- **Next file:** `lib/connection_scan_coordinator.dart` (next live inventory path). Continue WP0 one path at a time. WP1 secure-storage failure-injection coverage is now closed by Validation Only #217; real Android secure-storage behavior remains platform evidence to gather separately.

### WP0 — lib/connection_scan_coordinator.dart — KEEP / VERIFIED (2026-11-26)

- **Reviewed checkpoint:** main HEAD 0fabc0b72ddad1a757919f6da7adc53cfb86588a; file blob c633e90b61ca51b096b2c98afdb647df6e0ef729, 3,310 bytes / 116 lines. Current coordinator content is byte-identical to Validation Only #72 input source 27ac09c5b77401c37f5fdbfd575001bab5ea9544 (same blob SHA c633e90b61ca51b096b2c98afdb647df6e0ef729).
- **Role / ownership:** small in-memory coordination layer for the process-wide FlutterBluePlus scanner: passive Auto Connect rediscovery, one-shot Auto Connect/OTA discovery and manually opened Connection sheet. It explicitly does not own GATT connection/session state, P1 framing/protocol or physical device state. The sole App instance is owned by DashboardScreen in lib/main.dart; no second BLE client/owner was found.
- **Concurrency model:** one shared monotonically increasing generation is used by passive and one-shot attempt leases. A stale token cannot pass its current-attempt predicate, and stale finish operations clear a reservation only when their token still matches. Manual sheet open and connection handoff invalidate outstanding attempts; selected-device dismissal retains the handoff fence until _connect preflight has stopped the scanner and assigned _bleConnecting. Neutral sheet dismissal permits reconnect resumption only after scan cleanup succeeds.
- **Scanner command ordering:** runSerialized chains native scanner commands FIFO. The returned future preserves each operation's error, while the internal queue tail resolves both success and failure so a failed scan command does not poison future work. The queue is not held for the entire radio scan window. One-shot primary/fallback scan starts and stops use the queue with an in-queue lease check; passive/manual paths also serialize their scanner mutations.
- **Caller / lifecycle trace:** main.dart invalidates leases on dashboard dispose and rediscovery cancellation; the passive loop captures a lease before permission/adapter/SDK checks, rechecks after each asynchronous prerequisite, uses fresh onScanResults, and holds its reservation until isScanning == false; one-shot discovery reserves synchronously before prerequisites, rechecks mutable connection state before starting, uses fresh primary and fallback result streams, and releases in finally; manual sheet open blocks autonomous attempts, performs passive cleanup, serializes stop/start commands, and differentiates neutral close from selected-device handoff. Connection handoff wraps the stop/cancel preflight and closes before the BLE connecting state becomes authoritative. All callers and the focused pure helper tests were inspected.
- **Regression coverage:** test/connection_scan_coordinator_test.dart covers manual-sheet pre-emption of passive and one-shot prerequisites, passive/one-shot mutual exclusion, stale-token completion versus a newer generation, selected-device handoff, handoff blocking, full scan-lease duration, FIFO serialization and queue recovery after an error. test/floating_monitor_layout_contract_test.dart additionally asserts the production passive/one-shot scanner source structure and critical call ordering (reservation before permission, primary/fallback use fresh onScanResults, serial command wrapper, and finish after the passive scan-completion wait). test/connection_scan_state_test.dart covers permission/unavailable/error/scanning/not-found state priority and advertisement/platform/localized device-name fallback.
- **Test-quality qualification:** the coordinator tests are behavioral unit tests for its state and queue, but they simulate scanner operations through futures rather than invoking the FlutterBluePlus native/plugin radio. The layout contract test deliberately inspects source strings and call ordering; it is a useful structural guard, not an integration/runtime test and could miss a semantically dead caller path. This is retained rather than weakened. Android permission, adapter loss, real scan cancellation, advertisement timing and OEM behavior remain UNVERIFIED / DEVICE NOT TESTED.
- **Evidence alignment:** current lib/main.dart is byte-content token-equivalent to #72's input after formatter whitespace/trailing-comma normalization (57,645 tokens each); test/connection_scan_coordinator_test.dart is likewise token-equivalent (1,316 tokens); test/floating_monitor_layout_contract_test.dart is token-equivalent (5,550 tokens). The coordinator itself is byte-identical. Therefore Validation Only #72 / run 45700008025 / job 139507345524 terminal SUCCESS (formatter post-check, analyzer, locked dependency resolution and 219/219 tests) is applicable VERIFIED CI evidence for these contents. This is not a local test executed in the current interaction and no CI was retried.
- **Finding / disposition:** generation fencing, mutual exclusion, FIFO scanner command sequencing, selected-device handoff and cleanup ordering are internally consistent in the inspected source. No behavioral defect or unjustified second scanner owner was found. The method name invalidatePassiveAttempts() also increments the shared generation used by one-shot tokens; tests intentionally rely on that shared invalidation. This is a naming asymmetry, not a functional defect, and renaming all callers is not justified in this audit. Disposition: KEEP / VERIFIED.
- **Acceptance evidence:** complete coordinator/caller/test review, state transition/race analysis and CI-source equivalence PASS — STATIC SOURCE CHECK / VERIFIED CI. Local focused Flutter test, analyzer and formatter are BLOCKED / NOT RUN because Flutter/Dart are unavailable. No BLE scan, Android permission flow, App Build, physical device, Firmware, OTA or hardware operation was run or authorized.
- **Scope:** register row and this audit record only. No source/test/workflow/config/Firmware/OTA/Firebase/release/device code was changed.
- **Next file:** full `lib/main.dart` ownership/content review, continuing from Dashboard scan and FloatingTelemetry caller paths already sampled. `lib/connection_scan_coordinator.dart` and `lib/connection_scan_state.dart` are KEEP / VERIFIED; `lib/floating_monitor.dart` remains UPGRADE APPROVED for further modularization. Do not alter native service recovery until the product decision in APP_PREBUILD_AUDIT.md is resolved.

### WP0 — lib/connection_scan_state.dart — KEEP / VERIFIED (2026-11-26)

- **Reviewed checkpoint:** main HEAD f5f37228531b30416361af86988f9b3d232fae84; source blob 2cabc8aefe3f9b22a321f7632b5e743277d2c1bb (1,092 bytes / 32 lines); focused test blob c689e0cd58569ea67fd02670a4559a31305fef0f (2,864 bytes / 113 lines). Both files are byte-identical to Validation Only #72 input source 27ac09c5b77401c37f5fdbfd575001bab5ea9544.
- **Role / boundary:** two pure presentation helpers for the Flutter Bluetooth Connection sheet. They do not access FlutterBluePlus, own scan/session state, parse P1, identify an authenticated App or change physical device state.
- **Empty-state priority:** permission-required → Bluetooth/legacy-location unavailable → explicit scan error → active scan → completed/no matching device. Main.dart computes the live prerequisite/scanning/error inputs in _ConnectionSheetContentState and renders the returned localized JexText key beside the relevant connection-state icon and guarded scan/retry action. Localization entries exist for every returned key in app_settings.dart.
- **Peripheral identity display:** connectionDeviceDisplayName trims the current advertisement local name and returns it when non-empty; otherwise trims/uses Android platformName; only when both are empty does it return the localized generic Device/Perangkat fallback. main.dart passes result.advertisementData.advName and result.device.platformName from the current scan result in the rendered device row. No stale previous scanResults list or hard-coded generic label replaces an available JE X FYZ name in this row.
- **Caller / reference map:** one production caller for each pure helper was found in the live main.dart Connection sheet. test/connection_scan_state_test.dart is the pure mapping regression suite; test/floating_monitor_layout_contract_test.dart verifies helper placement and message rendering structure; test/widget_test.dart checks the Connection row uses the advertisement/platform/fallback helper and does not revert to the old generic-name comparison. App Notes record the approved scan-state and device-identity presentation contract.
- **Regression coverage:** nine pure tests cover permission priority, unavailable state, scan error, active scanning, completed not-found, advertised-name precedence, stale platform-name rejection, platform-name fallback and localized fallback after both names are blank. The helpers are deterministic and can be tested without hardware.
- **Test-quality gap:** no dedicated assertion currently combines bluetoothUnavailable=true with a simultaneous errorKey to lock the intended precedence (unavailable wins over error); likewise, the whitespace tests cover an empty/whitespace advertisement and a non-empty fallback, but do not explicitly assert trimming of a non-empty advertised name/platformName. These are small WP1 regression additions, not demonstrated source defects; avoid changing the pure mapping without evidence of an incorrect user state.
- **Evidence alignment:** source and pure helper test SHA values are exactly the same on current main and Validation Only #72 input. The relevant main.dart and widget_test.dart current versions are token-equivalent to that CI input after formatter whitespace/trailing-comma normalization. Validation Only #72 / run 45700008025 / job 139507345524 terminal SUCCESS on the CI input recorded **219/219 Flutter tests PASS**, formatter post-check, analyzer and locked dependency resolution. This is **VERIFIED CI** for the same semantic source/test content, not a test executed locally in this interaction.
- **Finding / disposition:** priority mapping and peripheral-name fallback are coherent with the owner-approved Connection contract and locale source. No broken caller, missing localization key or incorrect state mapping was found. Disposition: **KEEP / VERIFIED**; no code or test change is justified during this file review.
- **Acceptance evidence:** complete helper/caller/test inspection and current-to-CI source identity **PASS — STATIC SOURCE CHECK / VERIFIED CI**. Local Flutter test, formatter and analyzer remain BLOCKED / NOT RUN because the Dart/Flutter toolchain is unavailable. No real scan, OEM screen, BLE/P1, App Build, Firmware or hardware operation was run.
- **Scope:** this register row and record only. No source/test/config/workflow/Firmware/OTA/Firebase/release/device file changed.
- **Next file:** lib/floating_monitor.dart (next inventory path). It is a large formatter-touched Tier 2 App module; review its current architecture, persistence consumers, Flutter/native bridge, callers, tests and exact semantic diff before any extraction or visual change.

### Formatter-only side effect — 12 Dart files — review reconciled (2026-11-28)

Validation Only #72's formatter gate identified 12 existing files requiring the workflow's locked Dart formatter and applied the format-only patch `003bccd6e88b38710557df1d352386665491a254` after source SHA `27ac09c5b77401c37f5fdbfd575001bab5ea9544`. The historical formatting event remains unchanged; formatting itself is not semantic review.

WP10 re-opened all 12 paths at their current live blob SHAs and completed an independent file-level disposition, caller/test and comment review. No semantic change was justified. `lib/main.dart` remains the sole Dashboard/BLE/P1 owner and is intentionally not refactored further in this closure package. `test/widget_test.dart` has 120 test declarations (17 widget + 103 regular), 89 source reads across 45 test bodies, and 10 whitespace-normalized `containsDartFragment` checks; these are structural source contracts, not AST-aware behavior proofs, and their lexical false-positive risk is retained. `lib/usage_statistics.dart` remains statically reviewed; the SQLite migration fixture and 1h/6h/24h runtime profiles were not run. Validation Only #339 confirms all 63 Dart files are formatter-clean (0 changed) on the exact source/test SHA. Formatter output alone is not semantic review.

### WP0 — skill catalogue and mirror audit — 2026-11-26

All 12 canonical skills under `.agents/skills/*/SKILL.md` and all 12 `.github/skills/*/SKILL.md` mirrors were read. Each canonical/mirror pair is byte-identical by Git blob SHA; no skill file was edited.

| Skill | Matching canonical/mirror blob SHA | Disposition |
|---|---|---|
| `ble-p1-protocol-audit` | `264fdb1617770a63899db97575fe83db0fc9f933` | KEEP / VERIFIED |
| `code-review` | `08944ea149006db8a7fa1236fffefb74315080a8` | KEEP / VERIFIED |
| `documentation-memory-governance` | `7ef1d2a0721bec7d1d2b7044cc66a1a9c9c0ff4d` | KEEP / VERIFIED |
| `esp32c3-firmware-safety` | `7052fadd98e7bac0c76974e1c3dcd78e44a12b69` | PROTECTED — NO CHANGE |
| `flutter-app-engineering` | `958129caf70528071827f076678e08802ce3b524` | KEEP / VERIFIED |
| `flutter-quality-and-regression` | `a1a1c57ad01dae50f0de945ce6e6b08a4dbec4e8` | KEEP / VERIFIED |
| `github-actions-triage` | `252cbf1ac50edac89c5fbda7c57ac2261aefdf91` | KEEP / VERIFIED |
| `hardware-power-thermal-analysis` | `bc633e8b2e2e71c1398c12f074075452d62f7d08` | PROTECTED — NO CHANGE |
| `ota-and-release-integrity` | `a58aceff1d2836761f11ff350cd31ff8997ed7bf` | KEEP / VERIFIED |
| `product-design-and-visual-quality` | `6034864cf500da55a658f89e1f9e4c51fc452db8` | KEEP / VERIFIED |
| `repository-forensics` | `a0746adce83ab77428038ff544940a248e55cb44` | KEEP / VERIFIED |
| `technical-research-and-second-opinion` | `4135f29236c469e22743dc827dae86cdb7d278f6` | KEEP / VERIFIED |

The Firmware-safety and hardware/power skills are retained as protected project references but are not being applied to the App work package. The three actively loaded engineering/design skills remain `flutter-app-engineering`, `flutter-quality-and-regression` and `product-design-and-visual-quality`.

### WP1 / WP6 — non-publishing CI workflow and contract-test review — 2026-11-26

- **Guarded Build App:** `.github/workflows/jexfyz-app-build-trigger.yml` blob `28281db3118e36fd1658cdaef2e30c78e6c4977b` is PROTECTED — NO CHANGE. Static review verified the issue-only opened/reopened trigger, owner + exact title + body-token guard, non-cancelling serialized queue, immutable direct action SHAs, checkout credential persistence disabled, mandatory analyzer/Flutter/Android/signing/tag/source-archive/download checks and the single intended APK plus source ZIP. No workflow was invoked and no Build App authorization is implied.
- **Release token caveat:** workflow-level permissions are empty, but `contents: write` is granted at the guarded `build` job level. Explicit `GH_TOKEN` environment wiring occurs only in Release publish/final verification steps; that is not a true step-level permission boundary because Actions can access `github.token` from the context without explicit pass-through. `BUILD_NOTES.md` already records this accurately. The contract test previously overclaimed that the “GitHub write token remains limited” to those two steps; the test is corrected to state that only explicit `GH_TOKEN` env wiring is scoped while the job token remains write-enabled. **Residual risk:** the job-level write permission remains available to all actions/steps in the job. A split read-only build + narrowly write-enabled publish boundary is a separate future hardening decision; the protected Build workflow is not edited here.
- **PR validation:** `.github/workflows/jexfyz-app-pr-validation.yml` blob `175606f80d4f916be919c9b2fd997067288368ff` is KEEP / VERIFIED: pull-request-only, `contents: read`, immutable action SHAs, nested cache disabled, locked dependency resolution, read-only formatter/analyzer/tests and fail-closed summary.
- **Validation Only:** `.github/workflows/jexfyz-app-validation.yml` blob `b6b35f7ce65e30f69124e3e780e0c9c99518a748` had `cache: true` on the SHA-pinned Flutter composite action, enabling its nested mutable `actions/cache@v5` reference. This was inconsistent with both PR validation and the release workflow, which set `cache: false`. Minimal hardening changes only this value to `false`; locked dependencies, read-only formatter check, conditional formatter-only patch/commit guard, analyzer and full Flutter test gates are unchanged.
- **Regression test:** `test/github_actions_workflow_contract_test.dart` previous blob `15b6982588a7e0ce8b6d1e858e6fe3c14f3653af` is upgraded to load both non-publishing workflows and assert that each Flutter setup step keeps `cache: false`; it also makes the job-level-vs-explicit-`GH_TOKEN` permission distinction observable. New source blobs: workflow `c0b75430a406d6756e301065bb727d84e4e0fea7`; test `3adace43dfad6b10aa267f45fbf99d9ccc6ee435`. This is a source-contract check, not an Actions execution.
- **Validation state:** local Flutter/Dart toolchain is unavailable, so local formatter/analyzer/focused/full tests are BLOCKED / NOT RUN. The source push includes `.github/workflows/jexfyz-app-validation.yml` and `test/**`, so confirm the actual live run, source SHA and all result steps after commit. Do not trigger Build App.

### WP0 — `.gitignore` — KEEP / VERIFIED (2026-11-26)

- Source blob: `d5c04d9c03a160f52b101d6c2aa27b7672e78532`.
- The rules separate Dart/Flutter generated output, Android local machine state, IDE files, private signing material/local environment files and OS noise. Canonical project memory, source and tests are not ignored.
- The explicit patterns `.env`, `.env.*`, `android/local.properties`, `android/key.properties`, `*.jks`, `*.keystore` and `*.p12` protect local secrets and signing material.
- The live recursive tree contains no tracked path matching those secret/property patterns. No source or test path is hidden by a broad ignore rule.
- Decision: KEEP unchanged. Static content and recursive-path review only; not a runtime test.

### WP1 / WP6 — Validation Only #74 / #75 closure — 2026-11-26

- **#74:** run `45824943829`, job `139926598155`, source SHA `8e8e5bff2b9ab4c8ada53406b026520b194044f6`, terminal FAILURE. Locked dependencies, formatter-final, analyzer and **220/220 tests** passed. Formatter precheck detected new test formatting; formatter apply/final and patch preview succeeded. The formatter-only commit step correctly refused to push because `main` advanced to `27e02e5` while the job ran. No CI formatter commit was made.
- **Recovery:** exact formatter patch artifact was applied only to `test/github_actions_workflow_contract_test.dart`, then committed as `a7466305d094e975b9f5ef2e1ffc08271bc20c25`. Read-back test blob: `f1707ad29ac572173393f1adb91ce7aa16efb35c`.
- **#75:** run `45825556040`, job `139928665698`, event `push`, exact source SHA `a7466305d094e975b9f5ef2e1ffc08271bc20c25`, terminal SUCCESS. Locked dependencies PASS; read-only formatter precheck PASS; formatter apply SKIPPED; post-format verification PASS; analyzer step SUCCESS; Flutter tests **220/220 PASS**; formatter patch/commit steps SKIPPED because no diff remained. Run and step results were read back from GitHub.
- **Closure:** Validation Only workflow cache hardening and workflow-contract regression/token-scope correction are `UPGRADE — CLOSED / READ-BACK VERIFIED`. No Build App workflow was edited or triggered.
- **Analyzer qualification:** CI analyzer used `--no-fatal-infos`; it completed SUCCESS while printing information-level diagnostics. This is not a claim of zero informational diagnostics.
- **Local validation:** Flutter/Dart/Gradle/ADB are unavailable locally; local format/analyzer/test/Android/device checks are BLOCKED / NOT RUN. Actual visual rendering remains `VISUAL NOT VERIFIED`.

### WP0 — BLE P1 audit skill and Copilot mirror — KEEP / VERIFIED (2026-11-26)

- **Reviewed canonical file:** `.agents/skills/ble-p1-protocol-audit/SKILL.md`, live blob `264fdb1617770a63899db97575fe83db0fc9f933`. The recursive tree records the same Git blob SHA for `.github/skills/ble-p1-protocol-audit/SKILL.md`, confirming a byte-identical mirror.
- **Content decision:** retain. The skill consistently treats BLE/P1 as a single-owner distributed state machine; separates command intent, ACK and authoritative physical telemetry; preserves unknown state through disconnect/unsynchronized periods; and keeps bonded SYNC_READY distinct from official App identity authentication. It requires caller/source/test evidence and regression mapping before protocol claims. No stale project contract or conflicting scope instruction was identified.
- **Scope result:** these are governance/skill files, not an authorization to change BLE UUIDs, P1 framing, commands, retry cadence, security or Firmware. P1 wire protocol and BLE identity/security remain excluded from this App rework. No source, test, workflow or hardware file changed.
- **Validation:** content and path review only; mirror identity is verified by matching Git blob SHA. No runtime/test/formatter/analyzer command is applicable to this documentation disposition.
- **Disposition:** `KEEP / VERIFIED` for both paths. The next unreviewed live inventory path is `.agents/skills/code-review/SKILL.md`.

## WP0 source review — `lib/floating_monitor.dart` — 2026-11-26

- **Reviewed checkpoint:** live `main` source blob `176a21242602eb0db44420d2a9324eebe05e95b5` (1,961 lines); callers in `lib/main.dart` blob `9663736fbe4bd7d251a8b3632b735a9cafb0b4d1`; regression test blob `4784fb775388f226d19fd4acb02beea9f7074d03`; native receiver `MainActivity.kt` blob `cab1cabf10b57a0f5d547fccf85b76b067503c0e`; native service `FloatingMonitorService.kt` blob `8e66da2525b5cc75ef8780c2d480607328492df6`. Latest source-fix commit `9a501fcdac5814abe4e98b229ca157eb771206d9`; Validation Only #73 / run `45717895008` / job `139568563820` completed SUCCESS on that SHA.
- **Boundary finding:** the file combines Floating Monitor models/store/bridge/settings with Settings navigation, shared 360-dp/compact-theme canvas, Lock Voltage row, About, Language, Appearance, Notifications and Bluetooth pages. `main.dart` remains the only BLE/GATT/P1/session owner and publishes the connected, synchronized telemetry projection. `MainActivity.kt` receives the matching `je_x_fyz/floating` MethodChannel; `FloatingMonitorService.kt` owns the foreground overlay/WindowManager/HUD and contains no BLE client.
- **Contract findings:** Flutter Secure Storage key `jexfyz_floating_v1` stores configuration only; native SharedPreferences `jexfyz_floating_native_v1` stores overlay geometry. Native gesture operations persist geometry and Flutter reconciles size/orientation through the 3-second runtime-state poll. The existing v2 B/H/V/A/P/F metric migration and unknown-while-disconnected behavior must remain intact. No concrete persistence corruption was observed.
- **Lifecycle/test follow-up (2026-11-28):** `test/floating_monitor_store_test.dart` now directly covers schema-v2 load/publish, default restoration on read failure, persisted schema/config values, and notifier retention when a write fails (4 tests; Validation Only #220). `test/floating_monitor_bridge_test.dart` covers all seven exposed MethodChannel operations, payload mapping, permission/start/stop behavior, runtime-state result validation and native channel errors (10 tests; Validation Only #223).
- **Disposition:** **UPGRADE APPROVED** under the existing App-only rework plan: separate Settings navigation/shared presentation and AppSettings-backed subpages from Floating Monitor configuration/persistence/bridge/application/presentation. This is a future Eksekusi Code source work package, not a change made or executed in Diskusi. The companion test file remains a separate pending inventory item; local tests, Android/OEM overlay and visual/device acceptance were not performed here.

### WP0 — 00_WORK_STATUS.md — KEEP / VERIFIED (2026-11-26)

- Reviewed the live status marker and status model. It keeps SESSION STATUS, cross-workspace WORK STATUS, WORKSPACE and independent EXTERNAL OPERATION STATUS separate; records Asia/Jakarta timestamps, phase, evidence, blocker and next action; and explicitly identifies itself as event-driven rather than a heartbeat or lock.
- Dynamic status values are intentionally updated per JE X FYZ interaction. No product/source behavior, credential, release or device data belongs in this file. The status schema is consistent with MASTER_PROMPT.md Section 2A.
- **Disposition:** KEEP / VERIFIED. No schema or policy change required.

### WP0 — AGENTS.md — KEEP / VERIFIED (2026-11-26)

- Reviewed the full cross-agent entrypoint. It routes to MASTER_PROMPT.md and SKILLS_INDEX.md, accurately distinguishes Diskusi / Eksekusi Code / Build App, preserves the single-writer rule and protected Firmware/OTA/Firebase/device boundaries, and does not establish a competing operating policy.
- Referenced root authority/index files are present in the live tree. No stale path or conflicting permission instruction was found.
- **Disposition:** KEEP / VERIFIED. Retain as the concise interoperability pointer.

### WP1 — test/device_copy_notification_contract_test.dart — UPGRADE / CLOSED / READ-BACK VERIFIED (2026-11-26)

- Reviewed the complete test file. Its assertions are explicitly source-contract checks for bilingual device copy, notification ID separation, Floating Monitor full-sync gating, deferred OTA messaging and native notification-channel language; they do not claim runtime Android/permission/device coverage.
- The Android location compatibility check covers the private MainActivity.isLocationServiceEnabled() body. The initial assertion verified only that manager.isLocationEnabled appeared after the SDK guard and could pass if the API-28-only property were misplaced inside the legacy else branch.
- Corrected the false-positive by asserting api28Call < legacyBranch, with a nearby comment explaining the API-28 / minSdk 24–27 invariant. The current test blob is e32e17d0be304ae44d04e2bb3409058626734555; current implementation is on MainActivity.kt blob ff5e852bfaf33143fe6565a5fd37a560f8950c90.
- **VERIFIED CI:** Validation Only #77 / run 45830921047 / job 139947149887, exact source/test SHA b1ee13ddc5e2b13c72485a30518c70c06c77c13f, terminal SUCCESS. Locked dependencies PASS; formatter precheck/final PASS (19 files / 0 changed); analyzer step SUCCESS with --no-fatal-infos; Flutter tests 221/221 PASS. Formatter apply, patch upload and formatting commit were SKIPPED.
- **Caller reconciliation:** five Dart call sites exist for isLocationServiceEnabled in lib/main.dart: auto-connect, permission setup, one-shot scan, passive rediscovery and Bluetooth status refresh. The prior checkpoint statements that no Dart caller existed were incorrect; these are active legacy BLE prerequisites/status consumers, although no user-facing incident was reproduced. The API-28 guard's source-contract assertion is covered by the successful #77 run.
- **Evidence limit:** this test is a static source contract. The Validation Only workflow checks Flutter/Dart only; it does not compile Kotlin/Android or prove API 24–27 device behavior. Those remain BLOCKED / NOT RUN in this runtime.
- **Disposition:** UPGRADE / CLOSED / READ-BACK VERIFIED. Preserve the distinction between static source assertions and native runtime validation.


### WP5 — `android/app/build.gradle` — KEEP / VERIFIED (2026-11-26)

- **Reviewed checkpoint:** live `main` configuration blob `075add443ab2cd4ecd58e588124bb7e41f8e8185`; root inventory remains 142 entries / 96 blobs / 46 trees at pre-register checkpoint HEAD `8cc168cd8f781657410c4c6547eb88fdbc1e60de`.
- **Identity/platform contract:** `namespace` and `applicationId` remain `com.horizontalzzz.jexfyz`; `minSdk 24`, `targetSdk 36`, `compileSdk 37`, Java 17 and Kotlin JVM 17 are retained. Flutter versionCode remains sourced from local properties with existing fallback; versionName is unchanged. Build features retain BuildConfig and AIDL.
- **Signing boundary:** release signing values are read only from environment variables; the release variant fails closed when required material/certificate cannot be loaded. Debug embeds an empty official-certificate value; release certificate material is derived from the configured keystore. V1/V2/V3 signing remain enabled, V4 disabled. No secret values or signing material were read or changed.
- **Finding / decision:** the earlier cleanup removed only an obsolete comment and an empty `dependencies {}` block; this review found no further justified source change. Keep the existing identity, signing and SDK contract unchanged.
- **Validation:** content/static review only. No Gradle wrapper, Flutter/Dart or Android SDK is available in this runtime; Kotlin/Android Gradle compilation and SDK/plugin compatibility are BLOCKED / NOT RUN. No APK/package build was invoked.
- **Disposition:** `KEEP / VERIFIED`.

### WP9 — `android/app/google-services.json` — PROTECTED / NO CHANGE (2026-11-26)

- **Metadata checkpoint:** path exists in the live recursive tree as blob `f3ed065a7ee56b2a44f0a943a48fa578ba72e0d7`. Only path/type/blob metadata was used to identify it.
- **Protection decision:** Firebase Android configuration is a protected sensitive configuration path. The file content was deliberately not fetched, printed, parsed, copied, edited or included in diagnostics. No Firebase console, production project, credential, rules or data mutation was performed.
- **Validation:** metadata/path-presence check only. Content validity, project registration and runtime Firebase initialization are expressly not claimed.
- **Disposition:** `PROTECTED — NO CHANGE`; content remains unopened.

### WP4 / WP5 — `android/app/proguard-rules.pro` — KEEP / VERIFIED (2026-11-26)

- **Reviewed checkpoint:** blob `3831429706eafe4bfc354bbaf1f2c005e8c05740`; complete 11-line file reviewed alongside `AndroidManifest.xml` and the live `MainActivity.kt` class/bridge declaration.
- **Role and references:** the rule retains `com.horizontalzzz.jexfyz.MainActivity` and all its members, preserving the manifest launcher entrypoint and Flutter MethodChannel host methods through R8. The manifest explicitly declares the native service components; their component declarations remain part of Android's manifest-based reachability contract.
- **Finding / decision:** the keep rule is narrow to the host Activity and matches the current native entrypoint. Its comments are somewhat repetitive but do not create a correctness or maintenance defect sufficient to justify changing a shrinker rule without an authorized R8 build.
- **Validation:** static rule and manifest cross-reference only. No release variant, R8/resource-shrinking or APK verification was run; those checks require the separately guarded Build App workflow and a fresh authorization.
- **Disposition:** `KEEP / VERIFIED`.

### WP4 — `android/app/src/main/AndroidManifest.xml` — KEEP / VERIFIED (2026-11-26)

- **Reviewed checkpoint:** blob `776a62ae906b63603ecbec1b5b19da4cc91c1ee7`; complete manifest reviewed against live Gradle namespace/application ID, native Activity/service declarations and icon resource path.
- **Permission matrix:** Android 12+ BLE scan/connect permissions are declared, with `neverForLocation` on scan; legacy Bluetooth and location permissions are capped at API 30. Foreground service base, connected-device and special-use permissions, notification permission, Internet and overlay special access are declared consistently with the existing features.
- **Component contract:** `.MainActivity` remains the exported launcher Activity; `.JeForegroundService` is non-exported and declares `connectedDevice`; `.FloatingMonitorService` is non-exported and declares `specialUse` with the required subtype property. The corresponding Kotlin services promote themselves with the matching foreground-service type on API 29+ / API 34+, respectively. Flutter embedding v2 and the VIEW intent query remain present.
- **Resource/identity references:** application label remains JE Cooler; application class placeholder is retained; `@drawable/jexfyzicon` resolves to the tracked `drawable-nodpi/jexfyzicon.png` path. No namespace, package, service ownership or permission broadening was introduced.
- **Finding / decision:** declarations are internally consistent with the inspected native service implementations. Keep the manifest unchanged. This does not prove OEM-specific permission prompts, foreground-service eligibility, notification behavior or overlay behavior on physical devices.
- **Validation:** static XML/source/path review only. Android lint/manifest merge, Gradle compilation, API 24–36 emulator/device behavior and OEM regression remain BLOCKED / NOT RUN; visual acceptance remains VISUAL NOT VERIFIED.
- **Disposition:** `KEEP / VERIFIED`.


### WP0 — Android native Kotlin services and MethodChannel host — KEEP / VERIFIED (2026-11-26)

- Reviewed source blobs: FloatingMonitorService.kt 8e66da2525b5cc75ef8780c2d480607328492df6; JeForegroundService.kt 94b6fed7e4b8d99648eb427a87d10b1700363b35; JexNotificationUtils.kt 95110ac9b466ed7f6fe21d7cfe41386ec974cf23; MainActivity.kt ff5e852bfaf33143fe6565a5fd37a560f8950c90.
- Floating Monitor owns only the special-use foreground overlay, WindowManager attach/detach, Canvas HUD, geometry and gestures. Dart FloatingBridge and MainActivity agree on je_x_fyz/floating and its start/stop/config/data/runtime methods. Telemetry updates only target instance?.applyData(json); they do not start another service. The service has no BluetoothGatt / FlutterBluePlus implementation, stays START_NOT_STICKY, gates attach on overlay permission and connected telemetry, and removes its view/singleton during destruction. Manifest specialUse permission/type match. No service source edit was required.
- JeForegroundService backs an already-active Flutter BLE session only; MainActivity starts/stops it from the Dart session lifecycle. It contains no BLE/GATT client, uses the connected-device foreground type on API 29+ consistent with the Manifest, is not bound and is START_NOT_STICKY. Language updates do not change BLE ownership.
- JexNotificationUtils uses the tracked ic_notification resource and a MainActivity PendingIntent with CLEAR_TOP | SINGLE_TOP; immutable PendingIntent flags are applied on API 23+, above minSdk 24. Shared notification construction is presentation-only.
- MainActivity's four native MethodChannels match Dart callers (battery_temp, floating, security, notifications). The Activity remains the host for system settings, release-certificate comparison, battery temperature, notification permission/result and native support services; no BLE implementation is introduced. showUserNotification returns false when POST_NOTIFICATIONS is missing or posting fails, and true after NotificationManager.notify returns. The API-28 location guard is actively consumed at five Dart call sites as described above.
- Acceptance evidence: complete static file and call-site review; Flutter source contract for Floating overlay ownership passed Validation Only #78; Firmware notification result contract passed Validation Only #79. No Kotlin compile, Android Gradle/Manifest merge, R8 or API/OEM runtime test. Disposition for all four native Kotlin files: KEEP / VERIFIED.

### WP1 — test/floating_monitor_layout_contract_test.dart — UPGRADE / CLOSED / READ-BACK VERIFIED (2026-11-26)

- Reviewed original test blob 4784fb775388f226d19fd4acb02beea9f7074d03; added a Native Floating Monitor remains a presentation-only overlay owner source-contract test in commit b29be367b3d359f1930864c55e73706579330d35; formatter-only follow-up e227a423d3ab1449eeb03474ca45db6f4c257f57; current blob fadfbc9568a9d66e4efd8a67b0aba346688e2478.
- The new test checks no native BLE/GATT client, overlay specialUse manifest permission/type, WindowManager add/remove, instance-only telemetry forwarding, START_NOT_STICKY/destruction cleanup and the Dart/MainActivity MethodChannel contract.
- VERIFIED CI: Validation Only #78 / run 45837090089 / job 139968713612, exact source/test SHA b29be367b3d359f1930864c55e73706579330d35, terminal SUCCESS. Formatter-only test reflow was committed after the run; no semantic change.
- Evidence limit: source-contract + Flutter CI only. No Android compilation, WindowManager/OEM overlay or physical-device visual acceptance. Visual acceptance remains VISUAL NOT VERIFIED.
- Disposition: UPGRADE / CLOSED / READ-BACK VERIFIED.

### WP1 — lib/main.dart — targeted Firmware notification acknowledgement upgrade (whole-file audit remains open)

- Reviewed original source blob 9663736fbe4bd7d251a8b3632b735a9cafb0b4d1; targeted fix commit 80fbb23e887eb4424114169947ac6f441d3dceca; formatter-only follow-up 32f870bccd1935efdaba6073ec46efb3e2b4d4e7; current blob 346ce5ff6cbdbef24afe2a08b25443e560b9c5eb.
- The Firmware update dialog previously ignored the Boolean return from native showNotification and persisted the version cooldown unconditionally. It now invokes invokeMethod<bool> and calls markFirmwareNotified(version) only when the result is exactly true. Missing permission, null/false result or channel exception leaves the version eligible for a later check.
- Regression evidence: test/device_copy_notification_contract_test.dart checks the Dart result guard and native false-on-permission-denied / true-after-notify contract. Current test blob 99f8a920ecb7c6aea743c861eee5724a486a9cfa. Validation Only #79 / run 45838156356 / job 139972413867 terminal SUCCESS on tested commit 80fbb23e887eb4424114169947ac6f441d3dceca; the subsequent 32f870b commit contains formatter reflow only.
- Disposition: this targeted notification path is validated. The full lib/main.dart content/architecture review remains pending; retain it in the seven-file review queue.


### WP0 — Android launcher asset, notification icon and root Gradle configuration — 2026-11-26

#### `android/app/src/main/res/drawable-nodpi/jexfyzicon.png` — PROTECTED / NO CHANGE

- **Blob / identity:** `bad855f23416fd58aff194c30b7f8fd77f260ea8`; it is byte-identical to `assets/jexfyzicon.png` at the same blob SHA. The complete PNG chunk scan shows 1254×1254 pixels, 8-bit truecolor RGB (color type 2), no alpha channel and no `tRNS` transparency chunk. The visible artwork is the existing white JE monogram on an opaque black square.
- **Consumer:** `AndroidManifest.xml` points application icon to `@drawable/jexfyzicon`; Flutter declares the matching `assets/jexfyzicon.png` resource. Workflow audit requires the Android icon path to remain present and rejects the retired reference.
- **Contract discrepancy:** `APP_NOTES.md` and `DESIGN_NOTES.md` describe the supplied brand PNGs as transparent square assets, but this exact shared binary does not encode transparency. The pixel geometry/brand is preserved; this is an image-alpha contract mismatch, not an instruction to redraw or replace the logo.
- **Disposition:** keep the current binary protected and unchanged. A future alpha/background conversion would alter the launcher/Home visual and must be handled as an explicit visual asset decision with screenshot review. No asset was generated, modified, published or replaced in this session.

#### `android/app/src/main/res/drawable/ic_notification.xml` — KEEP / VERIFIED

- **Reviewed blob:** `8f1a4f045f72810f3df421e74233d0c4e84c6c8d`; 24dp × 24dp vector with a single white JE monogram silhouette on a transparent vector canvas.
- **Consumer and tests:** `JexNotificationUtils.kt` uses `setSmallIcon(R.drawable.ic_notification)`; the Widget source-contract test requires this vector, rejects the launcher PNG as a small icon and rejects a large-icon duplicate. This is the correct separation between launcher/Flutter artwork and Android's monochrome/tinted notification small icon.
- **Disposition:** KEEP / VERIFIED. No drawable or notification behavior change.

#### `android/build.gradle` — KEEP / VERIFIED

- **Reviewed blob:** `bfc244a4fbee7d71556449b2f32f67830722011d`; identical at Build #167 source `0dd96228d33b08c66e736ae91a8a6c3e5c3ddb81`.
- Shared repositories remain Google and Maven Central; generated output stays under the Flutter `build` directory; subprojects are evaluated against `:app`; `clean` deletes only generated root build output. Existing spacing/duplicate subproject blocks are valid and do not warrant a cleanup unrelated to behavior.
- Build #167 previously completed Android Gradle successfully with this exact root configuration. No current source edit.

#### `android/gradle.properties` — KEEP / VERIFIED

- **Reviewed blob:** `8ff8f1f512e1a7b1b197fe1d9a84b9777ca7cdd3`; identical at Build #167 source. It pins the 4 GB Gradle JVM heap, AndroidX and Jetifier, and deliberately sets `android.builtInKotlin=false` plus `android.newDsl=false`.
- Android's AGP 9 migration guidance identifies these two false properties as the paired temporary opt-out path for projects not yet migrated to built-in Kotlin. They are consistent with retaining the external `org.jetbrains.kotlin.android` plugin. No property was changed.
- Build #167 previously completed its Android Gradle build with this exact file. Keep unchanged pending a separately measured built-in-Kotlin migration.

#### `android/settings.gradle` — KEEP / VERIFIED WITH KGP MATRIX CAVEAT

- **Reviewed blob:** `1e36982890cf4522836eb05598747b7af5da7b4c`; byte-identical at Build #167 source. Plugin pins: Flutter loader 1.0.0, AGP 9.1.1, Kotlin Gradle Plugin 2.2.20, Google Services 4.4.4; Flutter SDK is resolved from local `android/local.properties`; the project includes only `:app`.
- Current Build App workflow explicitly pins Java 17, Flutter 3.47.2 and Gradle 9.3.1, and creates a local `gradlew` shell shim delegating to that already-installed Gradle; the repository intentionally does not track a binary wrapper. AGP 9.1.1's published minimum/default Gradle is 9.3.1, JDK requirement is 17, and its supported Android API ceiling is 37. The app's compileSdk 37 therefore falls within its declared AGP ceiling.
- **Compatibility caveat:** Kotlin's published fully-supported matrix lists KGP 2.2.20–2.2.21 through AGP 8.11.1, not AGP 9.1.1; the AGP 9.1.1 release notes list KGP 2.2.10 as its default. The KGP/AGP pair is therefore outside the KGP table's fully-supported matrix, although no failure is evidenced. Crucially, Build #167 used this identical `settings.gradle`, `gradle.properties` and root `build.gradle` and completed Android Gradle successfully. The current app-module `android/app/build.gradle` blob has since changed, so Build #167 is historical configuration evidence rather than a current-main compile.
- **Disposition:** KEEP / VERIFIED for the current pinned configuration; carry the KGP/AGP fully-supported-matrix caveat into the separately gated Android toolchain review. No plugin, DSL, Gradle wrapper, signing or build workflow change is made here.

## Current disposition

- **Live inventory closure:** preflight main HEAD `98c4273e688aa4902c9e11a0a1815c5c451826c7`, root tree `251e88b0251efbe90850aea2763591106a520349`, recursive tree **185 entries / 139 blobs / 46 trees**, `truncated=false`. The file inventory has **139 unique rows for 139 live blob paths**; there are no missing, stale or duplicate paths.
- **Review disposition:** every tracked blob has an explicit KEEP / UPGRADE / PROTECTED / BLOCKED / IMMUTABLE decision. All 12 historical formatter-touched Dart files have current-SHA individual reviews; major feature and architecture reviews are recorded in their WP notes. The Dashboard controller remains a large module but its BLE/GATT/P1/session/ACK/telemetry/command ownership is preserved. No additional source refactor is justified inside WP10.
- **Protected items:** preserve the BLE App identity/security blocker, the launcher icon alpha/transparency discrepancy pending owner review, the cooler artwork whose binary bytes were not independently inspected in this workspace, OTA freeze and Firmware/BIN restrictions. No protected asset or executable scope was changed.
- **Current App/test evidence:** Validation Only #339 terminal SUCCESS on exact code/test SHA `c6206989cb0e30c94578c95b4d9c13bde5d36d71` (dependencies PASS; formatter 63/0; analyzer 157 info / 0 warnings / 0 errors; 362/362 tests PASS). The WP10 preflight tree differs from that tree only in 11 Markdown paths, so the full source/test/workflow tree is identical and #339 remains exact-SHA evidence for current code.
- **Current package evidence:** Build App #174 and `jexfyz-latest` are SUCCESS on immutable source `c1408fff0fae10bf6b98237c4485c2c5fb77c368`; this package operation predates WP10. There is no active Actions or external operation.
- **Test/static-analysis limitations:** source-fragment assertions in `test/widget_test.dart` are lexical, not AST-aware. Usage Statistics migration/retention source assertions are not a live SQLite fixture. No 1h/6h/24h performance profile, native overlay runtime or current-main Android/OEM screenshot matrix is claimed.
- **Visual and hardware boundary:** Home locked-card screenshot is reviewed and owner-attributed to the latest App; broader screen coverage remains incomplete. Whole-App outcome remains **VISUAL NOT VERIFIED**. Cooler BLE discovery/session, commands, telemetry, Firmware, thermal/electrical and OTA remain **DEFERRED / NOT TESTED**.
- **Workspace status:** WP0–WP10 owner-approved App rework sequence is complete through **WP10 COMPLETED**. The source/test tree is unchanged by WP10; only project status, register and handover documentation is reconciled. No Build App/APK, Firmware/BIN, P1 wire/security, OTA, Firebase production, signing, Release/tag/asset, flashing or device operation was performed in WP10.
- **Next work:** **NONE within WP0–WP10.** Any new scope requires a separate fresh owner command in the correct workspace.


### WP0 — `APP_BUILD_REPORT.md` — APPEND-ONLY / READ-ONLY / REVIEWED (2026-11-26)

- **Reviewed blob:** `78fd4d18f4d27935d0d7083afb8f818face36145` (706,193 characters). The ledger's latest entry at the top is Build #167 terminal SUCCESS on immutable source `0dd96228d33b08c66e736ae91a8a6c3e5c3ddb81`, Actions run `44510421466`, job `135512909555`; the exact APK and corresponding source ZIP hashes, Release/tag parity and fresh-download evidence are recorded there.
- **Role and evidence boundary:** append-only chronology for guarded App Build attempts, source SHAs, workflows/jobs, gates, artifacts, signatures, Release/tag and checksum verification. Historical ACTIVE/QUEUED entries remain in the file as time-scoped snapshots followed by later terminal records; they are not current process state. Live Actions and Release state must always be reconciled independently.
- **Current package interpretation:** Build #167 remains the latest package in the ledger. It is not a build of the current post-release `main` tree and does not validate subsequent WP1/App source changes. The ledger itself records Android Gradle success with native App JUnit tasks NO-SOURCE, retained PKIX/META-INF signing warnings, and whole-App visual acceptance as VISUAL NOT VERIFIED.
- **Disposition:** preserve exactly as append-only evidence. Do not rewrite, reorder, compact, amend historical entries or append Code-workspace audit notes. New Build attempt evidence belongs only to the separately authorized Build App workspace. No ledger content was changed.
- **Acceptance:** latest terminal ledger entry and chronology were checked against the active workspace checkpoint; no current Build App operation is inferred from old ACTIVE labels. No APK/build/release/test operation was started.

### WP0 — `APP_NOTES.md` — UPGRADE / REVIEWED (2026-11-26)

- **Reviewed blob before reconciliation:** `17e7c81e36c63345bf4efceb002440cba9d397d8`; the full App behavior reference was inspected (605 lines before this update), including its Build #167 package snapshot, product identity, Home, BLE/session/P1, telemetry, command/ACK, Usage Statistics, Floating Monitor, OTA presentation boundary, settings and bilingual localization contracts.
- **Finding:** the 2026-11-16 “Live recovery audit” accurately records a severe corruption state at that historical revision but uses a “current source” heading and old byte counts which can be misread as live. Current `lib/main.dart` is 409,357 bytes / 11,627 lines with a single active `TamperApp`, `DashboardScreen` and `_DashboardScreenState`; the prior repeated-declaration/parser failure is no longer present. The latest Build #167 package remains historical relative to current main.
- **Repair:** added a clearly dated current-main reconciliation at the top of `APP_NOTES.md`, explicitly superseding only the historical corruption status, recording the current source blob, the notification acknowledgement persistence guard and the Validation Only #79 evidence. The old incident details remain intact as historical audit evidence.
- **Evidence limits:** #79 is Flutter/Dart Validation Only on its exact source/test SHA. It does not prove Android/Kotlin compilation, device/OEM behavior or visual acceptance. The whole main.dart architecture/content audit remains pending; this note does not mark that file complete.
- **Disposition:** `UPGRADE / REVIEWED`; no App source, test, workflow, Firmware, OTA, Firebase, signing, asset or Release file changed in this documentation update.

### WP0 — `APP_PREBUILD_AUDIT.md` — UPGRADE / REVIEWED (2026-11-26)

- **Reviewed blob before update:** `602d1455647f64daa92aa64acd52af5647efe8a5`; the full 462-line work package was reviewed, including the active owner request, WP0–WP10 sequence, all screen/motion design criteria, architecture and telemetry ownership map, protected exclusions, recovery proposals, quality gates and retained historical planning.
- **Repair:** updated its active preflight with the owner's full-cycle `Eksekusi Code!` expectation, latest repository checkpoint and current main.dart identity. Replaced the stale register count/next-file pointer with the current live register state. Historical source snapshots and earlier Diskusi-only proposals remain labelled and preserved.
- **Acceptance:** all planned packages remain explicitly IN_PROGRESS until their outcomes are implemented and evidenced; no plan text is used as a substitute for tests, Android compilation, screenshot/device evidence or separate Build App authorization. Visual status remains VISUAL NOT VERIFIED.
- **Disposition:** `UPGRADE / REVIEWED`. No executable source, test, workflow, protected Firmware/OTA, asset, APK, Release or signing content changed.

### WP0 — Immutable archive set — IMMUTABLE / HISTORICAL / REVIEWED (2026-11-26)

- `archive/ARTIFACT_REPO_NOTES_PRE_BIN_ONLY_2026-10-14.md` (`10fab755affdbb8e29727390ad187fcb4bf6817d`, 145 lines): historical artifact-repository direction; retain the owner's BIN-only repository boundary. Never use as current work authorization.
- `archive/CHAT_TRANSFER_PRE_COMPACTION_2026-11-15.md` (`c5bf570e487e805750360215cb75b2c2c6c7fbff`, 723 lines): prior handoff and stale status; retain only as historical record.
- `archive/LEGACY_NOTES_SNAPSHOT_2026-10-14.md` (`65ece82c5e8a07908accb4a81bd4c80e469b55de`, 1,482 lines): historical source/contract snapshots, includes old Firmware revisions and superseded context; never copy forward without live-source verification.
- `archive/LEGACY_TRANSFER_HISTORY_2026-10-14.md` (`0438b7006d437d2c24d9e76d6aca7352ad5b0b2b`, 1,057 lines): historical prompt/transfer chronology; no current authority.
- **Disposition:** all four archives remain byte-untouched and immutable. Their historical status/mode text is never allowed to override `MASTER_PROMPT.md`, current `00_WORK_STATUS.md` or live main.

### WP0 — Flutter usage / test / scan / localization / glyph source set — REVIEWED (2026-11-26)

- `lib/usage_statistics.dart` current blob `6c0bb51f2283e9e0a46851962b951ffd820f6ee9` / 3,640 lines: full store, schema/migration, session coverage, HOT freshness, queue, recorder, analytics, summary, decimation and presentation review completed. The Clear History freshness defect was fixed; see `APP_NOTES.md` and CHANGELOG. `UPGRADE / CLOSED`; no schema-version migration or raw-history rewrite.
- `test/usage_statistics_test.dart` current blob `aa5bc741760fe67dec06d4e4f272ffe4f598332e` / 1,248 lines: complete review; regression coverage added for no-HOT coverage and no synthetic Clear History baseline. #82 225/225 PASS. `UPGRADE / CLOSED`.
- `test/widget_test.dart` current blob `b09f0157776997557e30b2ae1d0a8c7c2bf80845` / 4,066 lines: complete review of Home/control/LED/connection/localization/reduced-motion/Floating Monitor/OTA presentation and widget/source contracts. `KEEP / VERIFIED` by #82 Flutter run; not Android screenshot evidence.
- `test/connection_scan_coordinator_test.dart` `6aa7e823560656d1e2b42b194a8cc7a5e497c3d7` / 246 lines: complete generation/lease/serialization/manual handoff coverage review. `KEEP / VERIFIED`.
- `test/connection_scan_state_test.dart` now includes regression coverage for permission/Bluetooth/error precedence and trimmed advertised/platform display names. Validation Only #166 / run `45956791122` / job `140365017067`, exact SHA `b61614a170e6c741fa0280adcc75cf9e7504d075`, terminal SUCCESS; **262/262 tests PASS**. Disposition: UPGRADE / VERIFIED CI.
- `test/firmware_qc_contract_test.dart` `adf12de873a15d3adef784037633629e9fe4a849` / 918 lines: complete static source-contract review. It checks Firmware source contracts only; it does not compile/test Firmware or prove physical behavior. `KEEP / VERIFIED`.
- `test/firmware_touch_adaptive_sync_test.dart` `01185431ec72dde4c14b5e91de396736220707da` / 72 lines: complete Touch/Adaptive/read-only contract review. `KEEP / VERIFIED`.
- `test/localization_contract_test.dart` `30e87d63efaecedd74abd2a72db7ed813db0e8d4` / 279 lines: complete EN/ID keys, labels, placeholders and token review. `KEEP / VERIFIED`.
- `test/app_protocol_notify_contract_test.dart` `fca6877915b9db3a7911527d987e18976bd6faaa` / 39 lines: P1 protocol token and notification source-contract review. `KEEP / VERIFIED`.
- `test/support/source_contract_helpers.dart` `247a9fd6bd811ac84e9878dd81976488ae232bdb` / 27 lines: whitespace-normalizing source contract helper; `KEEP / VERIFIED`.
- `lib/jex_animated_glyph.dart` `9e4fba0fe15744532cedcaba34645018bb04b451` / 26 lines: stateless Phosphor Icon wrapper and RepaintBoundary, no ticker or animation controller; `KEEP / VERIFIED`.
- **Validation:** Validation Only #82 / run `45858238070` / job `140042152884` terminal SUCCESS on source/test SHA `b5b11ac0f37c201b51f1cfb0e816ee56813f1d1b`; formatter-only result is persisted in current main follow-up `8b5b662725cfcf5b5b084209ed97989361148d13`. Entire Flutter suite 225/225 passed, analyzer/formatter/deps passed.

### WP0 — Security, build, OTA and design policy documents — REVIEWED / NO CHANGE (2026-11-26)

- `BLE_APP_AUTH.md` remains BLOCKED: Just Works + SYNC_READY does not cryptographically establish official App identity. The proposed design requires Firmware command gating, per-install Android Keystore proof, trusted enrollment/backend-signed grant, nonce, device binding, expiry and replay protection. Firmware and backend are outside this execution scope; no static/shared APK secret or first-peer trust workaround is acceptable.
- `BUILD_NOTES.md` and Build #167 were reviewed. Build #167 is the latest released package but targets immutable source `0dd96228d33b08c66e736ae91a8a6c3e5c3ddb81`, not current main. Keep the guarded workflow boundary; no Build App was triggered.
- `CHANGELOG.md` was updated at its head with the Clear History/P1 freshness fix and Validation Only #82 evidence; prior entries were not edited.
- `MASTER_PROMPT.md` contains the full-cycle execution command and separate Build App boundary. `MEMORY_INDEX.md` is being reconciled to the live 96-blob inventory and current checkpoint.
- `OTA_PROTECTION.md` and `OTA_REGRESSION_MEMORY.md` were read; transport/trust/certificates/redirects/image validation/recovery remain protected and unchanged. Historical `setInsecure()` trade-off is retained, not endorsed as a new secure design.
- `PRODUCT_DESIGN_CONSTITUTION.md` and `VISUAL_QUALITY_GATE.md` were reviewed; no new brand, font, palette or Home composition was introduced. Actual screenshot acceptance remains `VISUAL NOT VERIFIED`.
- `VOLTAGE_TRANSITION_MEMORY.md` was reviewed; it records two separate user-reported restarts without a verified cause. Firmware is authoritative; no Firmware claim or change was made.

### WP0 — Binary visual assets — PROTECTED / EVIDENCE LIMITATION (2026-11-26)

- `assets/jexfyzicon.png` is byte-identical to the Android launcher bitmap, 1254×1254 RGB with no alpha/tRNS transparency. This conflicts with the transparent-asset statement in design notes. It is left protected pending owner design decision; no artwork was changed.
- `assets/jexfyzcooler.png` is a 2,130,606-byte PNG in the live tree. This Code workspace could not retrieve its binary bytes for direct visual/integrity inspection. The approved product hero is protected; retain unchanged and mark binary visual review BLOCKED rather than infer transparency, silhouette or image quality.



### WP2 — `lib/app_security.dart`, `lib/main.dart` and `test/app_security_test.dart` — UPGRADE / VERIFIED CI / READ-BACK VERIFIED (2026-11-26)

- **Implementation commit:** `b567cf7f51bb99dbcc874686547409519c2b632d`, parent `04300ac69fa22d15ae7d1337cdfc4d6fc846b4ed`. It adds `lib/app_security.dart` as the sole Dart owner of the existing `je_x_fyz/security` MethodChannel and official-install gate. `main.dart` imports the adapter and calls `isOfficialBuild()`; TamperScreen retains `openDeveloperContact`.
- **Fail-closed contract:** non-Android behavior remains allowed as before. Android returns true only for native Boolean `true`; false, null, invalid/missing result or channel exception returns false. Native `MainActivity.isOfficialBuild()`, debug allowance, release certificate comparison, configured signing identity, channel name/method and manifest are unchanged. This is App package-integrity validation, not BLE peer authentication.
- **Regression:** `test/app_security_test.dart` covers non-Android bypass, true, false, null and PlatformException. Tamper-screen widget test imports the channel from the extracted module.
- **Validation Only #86:** run `45865142367`, terminal FAILURE; locked deps, formatter-final and analyzer succeeded; 220 tests passed / 10 failed. Ten legacy widget tests used the removed channel declaration as the painter block end sentinel; the painter remained present and all new AppSecurity tests passed.
- **Regression repair:** commit `59fb624120b01ba505d23691df0928e55eefed3b` replaces the ten brittle delimiters in `test/widget_test.dart` with the real following class boundary `class TamperApp extends StatelessWidget`. Existing painter assertions remain in force.
- **Validation Only #87:** run `45865736407` / job `140067960188`, exact tested SHA `59fb624120b01ba505d23691df0928e55eefed3b`, terminal SUCCESS. Locked dependencies PASS; formatter apply/post-check PASS; analyzer PASS with 106 info-level diagnostics; Flutter tests **230/230 PASS**. Formatter-only follow-up `16b9f78f384011ca59def5e0ac32bb6bc33e4178` changes only `test/app_security_test.dart` and `test/widget_test.dart`.
- **Read-back blobs:** `lib/app_security.dart` `d068875271d0f0ba29b7e60dfb61b1a79d984e0b`; `lib/main.dart` `80360d5d5576bb6487e36ee05f0cac8c120a1a94`; `test/app_security_test.dart` `8dc3421643be284984015834141fe3bc156a9b27`; `test/widget_test.dart` `d6295320db42f2d3d25862b317cefbc2f4afcd63`. No Kotlin, manifest, workflow, signing material, APK, Release, Firmware, OTA or Firebase file changed.
- **Evidence boundary:** Flutter/Dart Validation Only only. No Kotlin/Android compile, device certificate test, screenshot, OEM or physical-device test. Whole-App visual status remains `VISUAL NOT VERIFIED`.


### WP2 / WP3 — Home Notification and LED presentation module extraction — UPGRADE / VERIFIED CI / READ-BACK VERIFIED (2026-11-27)

- **Home Notification extraction:** commit `ef7186ac2f8350f515d911893556c98f33b2b6bd` created `lib/home_notify.dart` from pure localized Home notification, safety notice, OTA summary, legacy notification relocalization and OTA upload-size mismatch presentation helpers previously at the top of `lib/main.dart`. Dashboard still supplies authoritative state and owns BLE/session/OTA orchestration; the module has no transport/storage/native owner.
- **Home Notification regression adaptation:** commit `57b217470439be86912f3ef0dd3bf15876d04e8a` adds the new module to the existing bilingual literal-phrase localization scan without lowering its threshold. Validation Only #88 failed 229/230 because the scan initially omitted the moved source; #89 / run `45872073369` / job `140089761072` passed **230/230** on that exact source.
- **LED presentation extraction:** commit `461561e24fd25518f06ee51aa86eb1dd341d0967` created `lib/led_controls.dart`, moving the LED preset palette, legacy color labels, mode-ID projection, `LedSyncSnapshot`, phase/cycle math, pixel preview, reduced-motion-aware `JexLedStripPreview` and color picker out of `main.dart`. The full moved block was compared against the pre-extraction source: identical except the color-picker widget class became public for cross-library use; `normalizeLedColor` moved without content change. No BLE/GATT, MethodChannel, command queue, P1 readiness or session-owner code exists in the new LED module.
- **LED regression adaptation:** `test/widget_test.dart` now reads LED preview/picker implementation from `led_controls.dart`; `test/firmware_qc_contract_test.dart` imports only `normalizeLedColor` from that presentation module. Validation Only #90 failed 229/230 because one existing Cancel-copy assertion still read `main.dart`; commit `a91ce73d6e7cafbc5a6b04af95fa9d4455c04407` redirects the same assertion to `ledSource`. No assertion was deleted or weakened.
- **Validation Only #91:** run `45873143183` / job `140093397714`, exact source/test SHA `a91ce73d6e7cafbc5a6b04af95fa9d4455c04407`, terminal SUCCESS. Locked dependency resolution, formatter precheck/post-format, analyzer and **230/230 Flutter tests PASS**. Analyzer emitted 107 information-level diagnostics under `--no-fatal-infos`; formatter apply/commit was skipped because formatting was already clean.
- **Read-back source blobs:** `lib/main.dart` `71b06b5537ef2f36d1355a2767cbad8141a4c874` (9,735 lines); `lib/led_controls.dart` `e795122f61ca31fc814a9b4b04840332a33c980f` (965 lines); `test/widget_test.dart` `bbb327323abb7d782f4fcf3c847e045acc4d1ebd`; `test/firmware_qc_contract_test.dart` `212424531b0ca0e49b4389985187246eb0cb0cb8`; `test/localization_contract_test.dart` `30e87d63efaecedd74abd2a72db7ed813db0e8d4`.
- **Evidence boundary:** #89/#91 are Flutter/Dart hosted CI only. No Kotlin/Android compilation, APK build/sign/release, Android screenshot/OEM/device verification, Firmware/BIN, OTA, Firebase production, flash or physical-device operation. Whole-App visual acceptance remains `VISUAL NOT VERIFIED`.

### WP1 — Connection scan state priority and display-name regression — 2026-11-27

- **Scope:** characterization-only regression coverage for the pure connection-scan presentation mapper; no BLE scanner, permission, transport, connection/session or P1 behavior changed.
- **Gaps closed:** assert that explicit Bluetooth/legacy-location unavailability outranks a simultaneous scan error, and assert that non-empty advertisement/platform display names are trimmed before presentation.
- **Files:** `test/connection_scan_state_test.dart`; source remains unchanged.
- **Acceptance:** Validation Only on the exact commit must pass locked dependency resolution, read-only Dart formatting, Flutter analyzer and the complete Flutter suite. This unit coverage does not prove Android permission behavior or real BLE discovery.
- **CI evidence:** Validation Only #166 / run `45956791122` / job `140365017067`, exact commit `b61614a170e6c741fa0280adcc75cf9e7504d075`, terminal SUCCESS: locked dependency resolution PASS, Dart formatter PASS (37 files / 0 changed), analyzer PASS, full Flutter suite **262/262 PASS**.
- **Disposition:** UPGRADE / VALIDATED / READ-BACK PENDING (the test and plan update are committed; exact final read-back follows).

### WP1 — AppSettings preference-model serialization and fallback tests — 2026-11-27

- **Scope:** pure immutable `AppSettings` value-model characterization only. Storage APIs, secure-storage key names, notifier side effects, KnownCooler identity persistence and firmware-notice persistence are not changed or mocked in this test slice.
- **Coverage:** default language/theme/notification/Auto Connect values; complete JSON round-trip; malformed JSON and non-map roots; unknown enum fallback without discarding valid booleans; wrong-typed/missing booleans restoring safe model defaults; `copyWith` preserving explicit `false` values and unspecified fields; default/light/dark Home-vs-Dashboard palette semantics.
- **Files:** new `test/app_settings_model_test.dart`; no production source changes.
- **Validation Only #167:** run `45957071431` / job `140365909777`, exact SHA `e2504ad49d298f76fb6e2184580716ac2b06fead`. Locked dependency resolution, analyzer and the full Flutter suite **273/273 PASS**; overall workflow **FAIL** because read-only formatter reported `38 files (1 changed)`. Inspection found the new test's 83-character test declaration as the sole line beyond the formatter's 80-column layout; correcting that one declaration before re-run. No production source or storage API changed.
- **Acceptance:** exact-commit Validation Only must pass dependency lock, read-only format, analyzer and the full Flutter suite. This does not close the separate plugin-backed `AppSettingsStore` / `KnownCoolerStore` storage-failure integration gap; keys and failure semantics remain protected.
- **Disposition:** UPGRADE / FIX APPLIED — REVALIDATION PENDING.

### WP1 — Connection scan state priority and display-name regression — CI closure

- Three added pure regression tests verify that Bluetooth/legacy-location unavailability wins over a simultaneous scan error and that valid advertisement/platform names are trimmed before presentation.
- Exact evidence: Validation Only #166 / run `45956791122` / job `140365017067` / source SHA `b61614a170e6c741fa0280adcc75cf9e7504d075`, terminal SUCCESS; locked dependencies, formatter (37/0), analyzer and 262/262 Flutter tests PASS.
- No scanner command, Android permission, BLE connection, GATT, P1, or Dashboard ownership behavior changed.


### WP1 — AppSettingsStore and KnownCoolerStore behavioral tests — VERIFIED CI #187 (2026-11-27)

- Added `test/app_settings_store_test.dart`. Seven Flutter tests exercise persisted-settings load/notifier projection; missing-setting defaults; save/read-back and notifier projection; firmware-notice suppression by exact version; known-cooler identity trimming; blank identity as unknown; and normalized save/blank-save/clear semantics.
- Tests use `FlutterSecureStorage.setMockInitialValues()` from the pinned plugin test API. Production storage code, keys, defaults and persisted schema were not changed. Plugin failure/error injection and real Android secure-storage behavior remain open/not verified.
- Validation Only #187 / run `45968056100` / job `140401426317`, exact SHA `1b6b38bddf902a251a385f48f921dad523ae036b`, terminal SUCCESS: locked dependencies PASS; formatter 42/0; analyzer PASS (109 info-level diagnostics under `--no-fatal-infos`); full suite **280/280 PASS**.

### WP5 — Dashboard Home, Control and Temperature presentation parts — VERIFIED CI #187 (2026-11-27)

- `lib/dashboard_home_tab.dart`, `lib/dashboard_control_tabs.dart` and `lib/dashboard_temperature_tab.dart` are Dart library parts of `main.dart`, extracting Home, Voltage/Control/Adaptive/LED and Temperature widget builders. They reuse enclosing Dashboard state and callbacks.
- Static source review found no additional BLE/GATT client, P1 parser/session, MethodChannel, persistence adapter or independent command owner in these parts. Dashboard remains the sole BLE/GATT/P1/session and authoritative telemetry owner.
- The extraction is included in Validation Only #187 and the 280/280 suite passed. This closes source/test compatibility for the split, not final redesign quality, visual acceptance or device behavior. Complete the full Dashboard owner/content audit and screen-specific design contract review before further decomposition.


## Shared Brain adoption

- `BRAIN_MEMORY.md` pins the global Brain revision and links shared bug, tool/plugin and standards registries.
- `CHAT_TRANSFER_PROMPTS.md` now contains one starter for a single continuing project conversation with Diskusi!/Eksekusi! modes.
- Global and local memory ownership remains distinct; see `MEMORY_INDEX.md` and `BRAIN_MEMORY.md`.


## Shared Brain adoption

- `BRAIN_MEMORY.md` pins the global Brain revision and links its shared bug/tool/standards records.
- One continuing conversation uses Diskusi! and Eksekusi! modes. The single execution task slot lives in the active CHAT_TRANSFER checkpoint.
- The local App/Firmware source, BLE/P1, OTA, product and release contracts remain JE-specific.


## 2026-11-30 — Shared Brain operating-model reconciliation

- Current operating model: one continuing conversation with Diskusi! and Eksekusi! modes; build/QC/release is a task phase, not a separate mode.
- BRAIN_MEMORY.md pins global reusable standards, shared bug/tool registries and cross-project findings.
- The current checkpoint uses one unified execution task slot. Legacy three-workspace descriptions above are dated history only.
- Current global/local memory ownership is documented in MEMORY_INDEX.md and BRAIN_MEMORY.md.


## Tracked-file inventory

| Repository path | Purpose / disposition | State |
|---|---|---|
| [.agents/README.md](../../.agents/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/README.md](../../.agents/skills/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/android-emulator-qa/SKILL.md](../../.agents/skills/android-emulator-qa/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/ble-p1-protocol-audit/SKILL.md](../../.agents/skills/ble-p1-protocol-audit/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/code-review/SKILL.md](../../.agents/skills/code-review/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/documentation-memory-governance/SKILL.md](../../.agents/skills/documentation-memory-governance/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/esp32c3-firmware-safety/SKILL.md](../../.agents/skills/esp32c3-firmware-safety/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/flutter-app-engineering/SKILL.md](../../.agents/skills/flutter-app-engineering/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/flutter-design-polish/SKILL.md](../../.agents/skills/flutter-design-polish/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/flutter-golden-qa/SKILL.md](../../.agents/skills/flutter-golden-qa/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/flutter-quality-and-regression/SKILL.md](../../.agents/skills/flutter-quality-and-regression/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/github-actions-triage/SKILL.md](../../.agents/skills/github-actions-triage/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/hardware-power-thermal-analysis/SKILL.md](../../.agents/skills/hardware-power-thermal-analysis/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/ota-and-release-integrity/SKILL.md](../../.agents/skills/ota-and-release-integrity/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/patrol-native-e2e/SKILL.md](../../.agents/skills/patrol-native-e2e/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/product-design-and-visual-quality/SKILL.md](../../.agents/skills/product-design-and-visual-quality/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/repository-forensics/SKILL.md](../../.agents/skills/repository-forensics/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/repository-hygiene/README.md](../../.agents/skills/repository-hygiene/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/repository-hygiene/SKILL.md](../../.agents/skills/repository-hygiene/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.agents/skills/technical-research-and-second-opinion/SKILL.md](../../.agents/skills/technical-research-and-second-opinion/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/README.md](../../.github/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/README.md](../../.github/skills/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/android-emulator-qa/SKILL.md](../../.github/skills/android-emulator-qa/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/ble-p1-protocol-audit/SKILL.md](../../.github/skills/ble-p1-protocol-audit/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/code-review/SKILL.md](../../.github/skills/code-review/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/documentation-memory-governance/SKILL.md](../../.github/skills/documentation-memory-governance/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/esp32c3-firmware-safety/SKILL.md](../../.github/skills/esp32c3-firmware-safety/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/flutter-app-engineering/SKILL.md](../../.github/skills/flutter-app-engineering/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/flutter-design-polish/SKILL.md](../../.github/skills/flutter-design-polish/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/flutter-golden-qa/SKILL.md](../../.github/skills/flutter-golden-qa/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/flutter-quality-and-regression/SKILL.md](../../.github/skills/flutter-quality-and-regression/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/github-actions-triage/SKILL.md](../../.github/skills/github-actions-triage/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/hardware-power-thermal-analysis/SKILL.md](../../.github/skills/hardware-power-thermal-analysis/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/ota-and-release-integrity/SKILL.md](../../.github/skills/ota-and-release-integrity/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/patrol-native-e2e/SKILL.md](../../.github/skills/patrol-native-e2e/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/product-design-and-visual-quality/SKILL.md](../../.github/skills/product-design-and-visual-quality/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/repository-forensics/SKILL.md](../../.github/skills/repository-forensics/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/repository-hygiene/README.md](../../.github/skills/repository-hygiene/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/repository-hygiene/SKILL.md](../../.github/skills/repository-hygiene/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/skills/technical-research-and-second-opinion/SKILL.md](../../.github/skills/technical-research-and-second-opinion/SKILL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/workflows/README.md](../../.github/workflows/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/workflows/documentation-validation.yml](../../.github/workflows/documentation-validation.yml) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/workflows/jexfyz-app-build-trigger.yml](../../.github/workflows/jexfyz-app-build-trigger.yml) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.github/workflows/jexfyz-app-validation.yml](../../.github/workflows/jexfyz-app-validation.yml) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [.gitignore](../../.gitignore) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [AGENTS.md](../../AGENTS.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [README.md](../../README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/README.md](../../app/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/analysis_options.yaml](../../app/analysis_options.yaml) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/android/app/build.gradle](../../app/android/app/build.gradle) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/android/app/google-services.json](../../app/android/app/google-services.json) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/android/app/proguard-rules.pro](../../app/android/app/proguard-rules.pro) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/android/app/src/main/AndroidManifest.xml](../../app/android/app/src/main/AndroidManifest.xml) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/FloatingMonitorService.kt](../../app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/FloatingMonitorService.kt) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/JeForegroundService.kt](../../app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/JeForegroundService.kt) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/JexNotificationUtils.kt](../../app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/JexNotificationUtils.kt) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/MainActivity.kt](../../app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/MainActivity.kt) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/android/app/src/main/res/drawable-nodpi/jexfyzicon.png](../../app/android/app/src/main/res/drawable-nodpi/jexfyzicon.png) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/android/app/src/main/res/drawable/ic_notification.xml](../../app/android/app/src/main/res/drawable/ic_notification.xml) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/android/build.gradle](../../app/android/build.gradle) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/android/gradle.properties](../../app/android/gradle.properties) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/android/settings.gradle](../../app/android/settings.gradle) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/assets/jexfyzcooler.png](../../app/assets/jexfyzcooler.png) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/assets/jexfyzicon.png](../../app/assets/jexfyzicon.png) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/app_bootstrap.dart](../../app/lib/app_bootstrap.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/app_root.dart](../../app/lib/app_root.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/app_security.dart](../../app/lib/app_security.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/app_settings.dart](../../app/lib/app_settings.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/connection_scan_coordinator.dart](../../app/lib/connection_scan_coordinator.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/connection_scan_state.dart](../../app/lib/connection_scan_state.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/connection_sheet.dart](../../app/lib/connection_sheet.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/dashboard_control_components.dart](../../app/lib/dashboard_control_components.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/dashboard_control_tabs.dart](../../app/lib/dashboard_control_tabs.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/dashboard_display_menu.dart](../../app/lib/dashboard_display_menu.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/dashboard_home_tab.dart](../../app/lib/dashboard_home_tab.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/dashboard_shared_components.dart](../../app/lib/dashboard_shared_components.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/dashboard_temperature_tab.dart](../../app/lib/dashboard_temperature_tab.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/floating_monitor.dart](../../app/lib/floating_monitor.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/floating_monitor_bridge.dart](../../app/lib/floating_monitor_bridge.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/floating_monitor_models.dart](../../app/lib/floating_monitor_models.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/floating_monitor_settings_view.dart](../../app/lib/floating_monitor_settings_view.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/floating_monitor_state.dart](../../app/lib/floating_monitor_state.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/floating_monitor_store.dart](../../app/lib/floating_monitor_store.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/home_notify.dart](../../app/lib/home_notify.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/jex_animated_glyph.dart](../../app/lib/jex_animated_glyph.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/jex_animated_icon.dart](../../app/lib/jex_animated_icon.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/jex_design_tokens.dart](../../app/lib/jex_design_tokens.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/led_controls.dart](../../app/lib/led_controls.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/main.dart](../../app/lib/main.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/p1_ack_waiters.dart](../../app/lib/p1_ack_waiters.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/p1_command_contract.dart](../../app/lib/p1_command_contract.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/p1_frame_decoder.dart](../../app/lib/p1_frame_decoder.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/p1_telemetry_contract.dart](../../app/lib/p1_telemetry_contract.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/settings_pages.dart](../../app/lib/settings_pages.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/lib/usage_statistics.dart](../../app/lib/usage_statistics.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/pubspec.lock](../../app/pubspec.lock) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/pubspec.yaml](../../app/pubspec.yaml) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/app_bootstrap_test.dart](../../app/test/app_bootstrap_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/app_protocol_notify_contract_test.dart](../../app/test/app_protocol_notify_contract_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/app_security_test.dart](../../app/test/app_security_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/app_settings_model_test.dart](../../app/test/app_settings_model_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/app_settings_store_test.dart](../../app/test/app_settings_store_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/connection_scan_coordinator_test.dart](../../app/test/connection_scan_coordinator_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/connection_scan_state_test.dart](../../app/test/connection_scan_state_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/dashboard_battery_telemetry_contract_test.dart](../../app/test/dashboard_battery_telemetry_contract_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/dashboard_control_components_test.dart](../../app/test/dashboard_control_components_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/dashboard_display_menu_test.dart](../../app/test/dashboard_display_menu_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/dashboard_shared_components_test.dart](../../app/test/dashboard_shared_components_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/device_copy_notification_contract_test.dart](../../app/test/device_copy_notification_contract_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/firmware_qc_contract_test.dart](../../app/test/firmware_qc_contract_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/firmware_touch_adaptive_sync_test.dart](../../app/test/firmware_touch_adaptive_sync_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/floating_monitor_accessibility_test.dart](../../app/test/floating_monitor_accessibility_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/floating_monitor_bridge_test.dart](../../app/test/floating_monitor_bridge_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/floating_monitor_layout_contract_test.dart](../../app/test/floating_monitor_layout_contract_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/floating_monitor_store_test.dart](../../app/test/floating_monitor_store_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/github_actions_workflow_contract_test.dart](../../app/test/github_actions_workflow_contract_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/home_notify_ota_copy_test.dart](../../app/test/home_notify_ota_copy_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/jex_design_tokens_test.dart](../../app/test/jex_design_tokens_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/led_controls_accessibility_test.dart](../../app/test/led_controls_accessibility_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/localization_contract_test.dart](../../app/test/localization_contract_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/p1_ack_waiters_test.dart](../../app/test/p1_ack_waiters_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/p1_command_contract_test.dart](../../app/test/p1_command_contract_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/p1_frame_decoder_test.dart](../../app/test/p1_frame_decoder_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/p1_telemetry_contract_test.dart](../../app/test/p1_telemetry_contract_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/settings_pages_accessibility_test.dart](../../app/test/settings_pages_accessibility_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/support/source_contract_helpers.dart](../../app/test/support/source_contract_helpers.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/temperature_accessibility_test.dart](../../app/test/temperature_accessibility_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/usage_statistics_test.dart](../../app/test/usage_statistics_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [app/test/widget_test.dart](../../app/test/widget_test.dart) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [archive/ARTIFACT_REPO_NOTES_PRE_BIN_ONLY_2026-10-14.md](../../archive/ARTIFACT_REPO_NOTES_PRE_BIN_ONLY_2026-10-14.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [archive/CHAT_TRANSFER_PRE_COMPACTION_2026-11-15.md](../../archive/CHAT_TRANSFER_PRE_COMPACTION_2026-11-15.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [archive/LEGACY_NOTES_SNAPSHOT_2026-10-14.md](../../archive/LEGACY_NOTES_SNAPSHOT_2026-10-14.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [archive/LEGACY_TRANSFER_HISTORY_2026-10-14.md](../../archive/LEGACY_TRANSFER_HISTORY_2026-10-14.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [archive/README.md](../../archive/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/README.md](../../brain/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/integration/PARENT_BRAIN.md](../../brain/integration/PARENT_BRAIN.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/integration/README.md](../../brain/integration/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/maps/README.md](../../brain/maps/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/maps/REPOSITORY_GUIDE.md](../../brain/maps/REPOSITORY_GUIDE.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/maps/REPOSITORY_LAYOUT_PROFILE.md](../../brain/maps/REPOSITORY_LAYOUT_PROFILE.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/maps/REPOSITORY_LOAD_MANIFEST.md](../../brain/maps/REPOSITORY_LOAD_MANIFEST.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/maps/REPOSITORY_UPGRADE_PLAN.md](../../brain/maps/REPOSITORY_UPGRADE_PLAN.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/maps/SKILLS_INDEX.md](../../brain/maps/SKILLS_INDEX.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/memory/CHANGELOG.md](../../brain/memory/CHANGELOG.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/memory/HANDOVER.md](../../brain/memory/HANDOVER.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/memory/MEMORY_INDEX.md](../../brain/memory/MEMORY_INDEX.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/memory/PROJECT_STATE.md](../../brain/memory/PROJECT_STATE.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/memory/README.md](../../brain/memory/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/operations/00_WORK_STATUS.md](../../brain/operations/00_WORK_STATUS.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/operations/CHAT_TRANSFER.md](../../brain/operations/CHAT_TRANSFER.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/operations/CHAT_TRANSFER_PROMPTS.md](../../brain/operations/CHAT_TRANSFER_PROMPTS.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/operations/README.md](../../brain/operations/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/operations/SYNC_PROTOCOL.md](../../brain/operations/SYNC_PROTOCOL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/policy/CHAT_RULES.md](../../brain/policy/CHAT_RULES.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/policy/MASTER_POLICY.md](../../brain/policy/MASTER_POLICY.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/policy/OPERATING_MODEL.md](../../brain/policy/OPERATING_MODEL.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/policy/README.md](../../brain/policy/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/registries/README.md](../../brain/registries/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/registries/bugs/README.md](../../brain/registries/bugs/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/registries/problems/README.md](../../brain/registries/problems/README.md) | JE Problem Memory index; one row per distinct problem with current status and canonical record link. | TRACKED |
| [brain/registries/problems/PROBLEM_RECORD_TEMPLATE.md](../../brain/registries/problems/PROBLEM_RECORD_TEMPLATE.md) | Canonical per-problem record schema and lifecycle template. | TRACKED |
| [brain/registries/problems/records/JE-PROBLEM-DEBUG-BUILD-STATUS-ROW-001.md](../../brain/registries/problems/records/JE-PROBLEM-DEBUG-BUILD-STATUS-ROW-001.md) | Confirmed Debug Build preflight task-row parser defect; READY_FOR_REPAIR and linked to its active Code Full task. | TRACKED |
| [brain/registries/decisions/README.md](../../brain/registries/decisions/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/registries/discoveries/README.md](../../brain/registries/discoveries/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/registries/projects/README.md](../../brain/registries/projects/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/registries/standards/README.md](../../brain/registries/standards/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/registries/templates/README.md](../../brain/registries/templates/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [brain/registries/tools/README.md](../../brain/registries/tools/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/README.md](../../docs/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/architecture/FIRMWARE_NOTES.md](../../docs/architecture/FIRMWARE_NOTES.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/architecture/FIRMWARE_TECHNICAL_REFERENCE.md](../../docs/architecture/FIRMWARE_TECHNICAL_REFERENCE.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/architecture/README.md](../../docs/architecture/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md](../../docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/decisions/README.md](../../docs/decisions/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/design/DESIGN_NOTES.md](../../docs/design/DESIGN_NOTES.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/design/PRODUCT_DESIGN_CONSTITUTION.md](../../docs/design/PRODUCT_DESIGN_CONSTITUTION.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/design/README.md](../../docs/design/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/engineering/CODEX_AGENT_TOOLING.md](../../docs/engineering/CODEX_AGENT_TOOLING.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/engineering/README.md](../../docs/engineering/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/glossary/README.md](../../docs/glossary/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/interfaces/BLE_APP_AUTH.md](../../docs/interfaces/BLE_APP_AUTH.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/interfaces/README.md](../../docs/interfaces/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/legal/README.md](../../docs/legal/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/legal/THIRD_PARTY_NOTICES.md](../../docs/legal/THIRD_PARTY_NOTICES.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/product/APP_NOTES.md](../../docs/product/APP_NOTES.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/product/README.md](../../docs/product/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/records/README.md](../../docs/records/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/requirements/README.md](../../docs/requirements/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/research/README.md](../../docs/research/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/safety/OTA_PROTECTION.md](../../docs/safety/OTA_PROTECTION.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/safety/README.md](../../docs/safety/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/templates/README.md](../../docs/templates/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/validation/APP_BUILD_NOTES.md](../../docs/validation/APP_BUILD_NOTES.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/validation/README.md](../../docs/validation/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [docs/validation/VISUAL_QUALITY_GATE.md](../../docs/validation/VISUAL_QUALITY_GATE.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [evidence/README.md](../../evidence/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [evidence/app/APP_BUILD_REPORT.md](../../evidence/app/APP_BUILD_REPORT.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [evidence/app/README.md](../../evidence/app/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [evidence/app/audits/APP_PREBUILD_AUDIT.md](../../evidence/app/audits/APP_PREBUILD_AUDIT.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [evidence/app/audits/README.md](../../evidence/app/audits/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [evidence/firmware/README.md](../../evidence/firmware/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [evidence/firmware/regressions/OTA_REGRESSION_MEMORY.md](../../evidence/firmware/regressions/OTA_REGRESSION_MEMORY.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [evidence/firmware/regressions/README.md](../../evidence/firmware/regressions/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [evidence/firmware/regressions/VOLTAGE_TRANSITION_MEMORY.md](../../evidence/firmware/regressions/VOLTAGE_TRANSITION_MEMORY.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [evidence/hardware/README.md](../../evidence/hardware/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [evidence/repository/README.md](../../evidence/repository/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [firmware/README.md](../../firmware/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [firmware/sketches/JEXFYZ-V7.3/JEXFYZ-V7.3.ino](../../firmware/sketches/JEXFYZ-V7.3/JEXFYZ-V7.3.ino) | Sole active versioned Firmware sketch; folder, basename and FW_VERSION match. | TRACKED |
| [firmware/sketches/JEXFYZ-V7.3/README.md](../../firmware/sketches/JEXFYZ-V7.3/README.md) | Canonical tracked path for the active V7.3 sketch directory. | TRACKED |
| [firmware/sketches/README.md](../../firmware/sketches/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [hardware/README.md](../../hardware/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [hardware/components/README.md](../../hardware/components/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [hardware/datasheets/README.md](../../hardware/datasheets/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [hardware/hydraulic/README.md](../../hardware/hydraulic/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [hardware/interfaces/README.md](../../hardware/interfaces/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [hardware/pinout/README.md](../../hardware/pinout/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [hardware/power/README.md](../../hardware/power/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [hardware/thermal/README.md](../../hardware/thermal/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [scripts/README.md](../../scripts/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [scripts/check_markdown_links.py](../../scripts/check_markdown_links.py) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [scripts/check_repository_inventory.py](../../scripts/check_repository_inventory.py) | Tracked repository file; authoritative content remains at this canonical path. | TRACKED |
| [scripts/check_repository_layout.py](../../scripts/check_repository_layout.py) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [tests/README.md](../../tests/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [tests/app/README.md](../../tests/app/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [tests/firmware/README.md](../../tests/firmware/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [tests/integration/README.md](../../tests/integration/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [tests/repository/README.md](../../tests/repository/README.md) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [tests/repository/test_check_markdown_links.py](../../tests/repository/test_check_markdown_links.py) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [tests/repository/test_check_repository_inventory.py](../../tests/repository/test_check_repository_inventory.py) | Tracked repository file; authoritative content remains at this canonical path. | TRACKED |
| [tests/repository/test_check_repository_layout.py](../../tests/repository/test_check_repository_layout.py) | Canonical tracked path; consult the file for authoritative project content. | TRACKED |
| [tests/repository/test_je_app_workflow_contract.py](../../tests/repository/test_je_app_workflow_contract.py) | Tracked repository file; authoritative content remains at this canonical path. | TRACKED |

| [brain/operations/AI_AGENT_MASTER_PROMPT.md](../../brain/operations/AI_AGENT_MASTER_PROMPT.md) | Local JEXFYZ-App Agent prompt; internal Child roles are repository-bound. | TRACKED |
| [brain/operations/AI_AGENT_SESSION_STATE.md](../../brain/operations/AI_AGENT_SESSION_STATE.md) | Local JEXFYZ-App Agent state/counter; independent from other repositories and ChatGPT. | TRACKED |
