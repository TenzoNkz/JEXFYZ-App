## Latest CODE_FULL recovery — Chat Stuck handoff — 2026-12-07

**Disposition: IN_PROGRESS.** This is the current recovery checkpoint for `JE-APP-FULL-REBUILD-001`; it does not close the Code Full package or assert whole-App acceptance.

- **Canonical live checkpoint:** TenzoNkz/JEXFYZ-App, branch `main`, exact HEAD `9e9f0acc0f4433997d17f780fab5da418f59c8f0`; recursive tree SHA `c560d3daa61fa57745a7634e397b3015ebc2b71e`, 350 entries, `truncated=false`. Last validated App source/test baseline remains ancestor `febcf5cd666c939ac70c922218ae285eab399d43`.
- **Implemented in the current package:** P1 write-session generation fencing across connect/retry/disconnect/dispose; stale queued commands and phone-battery heartbeats are rejected across GATT generations. Regression coverage is in `app/test/p1_command_contract_test.dart`; implementation changes are limited to `app/lib/main.dart`, `app/lib/p1_command_contract.dart` and that test.
- **Exact-SHA Flutter Source Validation:** run `47807576656` / job `146589373668`, SUCCESS on `febcf5cd666c939ac70c922218ae285eab399d43`: locked dependencies PASS; formatter 63 Dart files / 0 changed; analyzer PASS; Flutter tests 368/368 PASS; summary/job SUCCESS.
- **Documentation evidence:** run `47812706913` / job `146606961894`, SUCCESS on checkpoint SHA `9e9f0acc0f4433997d17f780fab5da418f59c8f0`. The current status/checkpoint correction creates a newer Markdown-only commit; the next chat must re-check its triggered Docs run. Source Validation remains on ancestor code SHA `febcf5cd666c939ac70c922218ae285eab399d43`; final closeout still requires both validations on one identical SHA.
- **Validation recovery:** run `47806888867` on `10377197256b1346e1fb4989d10bb9fb7a37bf70` failed only the formatter gate. Dependencies, analyzer and 368/368 tests passed. Canonical formatter output was applied without modifying test assertions; run `47807576656` validates the formatted result.
- **Confirmed in-scope follow-up:** `docs/templates/BUILD_APP_TASK_TEMPLATE.md` duplicates `REPAIR_CYCLES_USED`; `scripts/check_task_slots.py` rejects more than one such field. Repair the template and add a regression assertion in `tests/repository/test_check_task_slots.py`.
- **Protected follow-up:** the generic BLE write error path logs the full command value; OTA sends `PASS:<password>`. Treat this as a potential credential-log exposure. OTA is frozen and excluded from this package; do not change it here. Route a separate security decision through Diskusi before any remediation.
- **Remaining audit:** complete per-path dispositions and requirement-to-test traceability for the 80 approved MODIFY paths, then update this audit with the verified closeout. Native Android/OEM runtime, whole-App visual, BLE/device and physical behavior remain unverified; hosted Flutter CI does not establish those results.
- **Build boundary:** no Build App issue/task, Android package, APK, signing, Release, Firmware compile/flash, BLE device operation or physical test was started. `BUILD_APP_TASK = NONE`.
- **Next:** use the new dedicated Code Full chat with Section 2 of `brain/operations/CHAT_TRANSFER_PROMPTS.md`; repair the template defect, complete the audit, then obtain Docs and Source Validation terminal SUCCESS on the same final SHA before preparing the linked Build App task.

---

## CODE_FULL audit — JE-APP-FULL-REBUILD-001 — baseline 2026-12-07

**Disposition: live 80-path static audit completed; targeted workflow/task-contract hardening prepared for exact-SHA hosted validation.** This report is a source/caller/test review, not a claim of Flutter CI, native Android, whole-App visual, BLE/device or physical acceptance.

- Baseline: TenzoNkz/JEXFYZ-App, main, 02155db09f271cf57a7a7f47e227d5822805d5c4. The live recursive tree contained 350 entries and returned truncated=false. All 80 package-authorized MODIFY paths existed and were fetched from live main.
- Ownership: app/lib/main.dart DashboardScreen remains the only Flutter BLE/GATT/P1/session/command/telemetry owner. Native MainActivity supplies platform bridges and public Android utilities. FloatingMonitorService owns only its WindowManager overlay renderer and receives values through the existing Flutter bridge. Floating Monitor config, model, state, store, bridge and view remain separated.
- Existing P1 regression: P1WriteSessionFence is already owned by Dashboard, captures a session generation before command/heartbeat queueing, rejects stale queued writes after a GATT session change, begins a fresh generation at connect and invalidates on disconnect. Existing regression tests cover reconnect-generation rejection, command ACK mapping and telemetry confirmation. No P1 wire format, UUID, command/ACK vocabulary or readiness gate was changed.
- Protected boundaries: App ID com.horizontalzzz.jexfyz and Android versionName Telegram @horizontalzzz remain unchanged; secure storage keys, Floating Monitor schema v2/channel/method contract, BLE/P1, native service identity, Firmware, OTA and hardware paths are not changed by this package.

### Verified findings and changes

1. Validation Only is already main-only, contents:read, formatter read-only, analyzer and full Flutter suite only. Its path filter already includes app/android, scripts, tests/repository, App Dart/tests/assets and the Build App trigger workflows. No additional path filter edit is needed.
2. Signed Release preflight already validates owner-open issue, exact task ID and source SHA, current main, task slots, source tree, Source Validation and Documentation Validation API run/job provenance, least-privilege job permissions, signer identity and release artifact integrity. A bypass was found: arbitrary Markdown changes could be treated as post-validation metadata. The implementation narrows that exception to MODIFY of only brain/operations/CHAT_TRANSFER.md and brain/operations/00_WORK_STATUS.md, and checks every descendant path from the validated source SHA to current main.
3. Issue body validation had only lexical/structural repository coverage. The same inline Bash parser is now extracted into parse_issue_trigger and directly executed by regression tests against valid, missing, duplicated and malformed marker/task/SHA bodies.
4. Build App WRITE_SCOPE previously accepted arbitrary exact paths outside the intended repair envelope, including documentation, workflows, repository tools/tests and AndroidManifest. The checker now permits App Dart, Flutter test Dart, Kotlin App source/test, and only five individually enumerated Android build files. Existing denials for Firmware, hardware, signing, credentials, dependencies, lockfiles and self-editing release/debug workflows remain.
5. BUILD_APP_TASK_TEMPLATE duplicated REPAIR_CYCLES_USED and used inconsistent “attempt” semantics. It now defines a single counter aligned with preflight: the count equals evidence-backed implementation repair commits in REPAIR_BASE_SHA..Exact source SHA; metadata-only task/status commits and failed attempts with no implementation repair commit are excluded.
6. No existing test or release gate has been removed, weakened or bypassed. Repository regression tests were added for the actual Bash trigger parser, the exact two-file metadata allowlist, the App-only Build App repair path allowlist and one canonical repair-counter template field.

### 80-path inventory and requirement traceability

All listed paths were inspected in the live baseline. “No source edit” means the audit found no evidence-backed defect justifying a broad rewrite; it does not imply device/runtime verification.

#### Native Android source (4)

| Path | Owner and linked contract/tests | Finding / disposition |
|---|---|---|
| app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/FloatingMonitorService.kt | Native WindowManager overlay lifecycle, geometry, drag/resize and telemetry presentation; floating_monitor_bridge_test, floating_monitor_layout_contract_test, device_copy_notification_contract_test, github_actions_workflow_contract_test. | Renderer does not own BLE; no edit; Android/OEM overlay remains NOT VERIFIED. |
| app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/JeForegroundService.kt | Existing connected-device foreground notification lifecycle; AndroidManifest and device_copy_notification_contract_test. | No second BLE client or service-contract change; runtime NOT VERIFIED. |
| app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/JexNotificationUtils.kt | Shared notification construction/content intent; device_copy_notification_contract_test. | Returns to existing Activity; no channel/ID changes. |
| app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/MainActivity.kt | Native MethodChannel host, permissions/settings, phone battery and notifications; main.dart callers, floating bridge and device_copy_notification_contract_test. | No bridge/permission edits; Kotlin/Android execution NOT RUN. |

#### Flutter production source (31)

| Path | State/data owner and main regression trace | Disposition |
|---|---|---|
| app/lib/app_bootstrap.dart | Bootstrap/tamper/cloud ordering; app_bootstrap_test (6). | Existing restore and failure ordering retained. |
| app/lib/app_root.dart | Root MaterialApp/theme/navigation; widget_test and settings/theme coverage. | No competing root/theme owner found. |
| app/lib/app_security.dart | Official-build platform gate; app_security_test (4), widget_test. | Fail-closed behavior retained; no identity bypass. |
| app/lib/app_settings.dart | AppLanguage/theme/value model, secure settings and KnownCooler stores; app_settings_model_test (13), app_settings_store_test (17), localization_contract_test. | Storage identity/schema and defaults retained. |
| app/lib/connection_scan_coordinator.dart | Manual/passive/one-shot scan arbitration; connection_scan_coordinator_test (14). | FIFO, generation invalidation and lifecycle ownership retained. |
| app/lib/connection_scan_state.dart | Connection empty/error/service priority and display name; connection_scan_state_test (16). | Unknown/disconnected copy remains explicit. |
| app/lib/connection_sheet.dart | Manual sheet, Bluetooth permissions and scanner lifecycle; connection state/coordinator tests, device_copy_notification_contract_test, widget_test. | No scan/connect ownership change; physical BLE not tested. |
| app/lib/dashboard_control_components.dart | Shared switches, toggles and Adaptive choices; dashboard_control_components_test (3), widget_test. | Unknown hardware remains disabled; semantics/geometry preserved. |
| app/lib/dashboard_control_tabs.dart | Dashboard tab content/callback composition; widget_test, firmware_qc_contract_test, localization_contract_test. | Callbacks continue to route to Dashboard owner. |
| app/lib/dashboard_display_menu.dart | Disconnected/Adaptive/Lock Voltage precedence and informational lock view; dashboard_display_menu_test (6), widget_test. | No new Connect action or lock bypass. |
| app/lib/dashboard_home_tab.dart | Home content/telemetry rendering; widget_test, dashboard_battery_telemetry_contract_test (2). | Physical metrics remain sourced from Dashboard telemetry. |
| app/lib/dashboard_shared_components.dart | Cards, transitions and section titles; dashboard_shared_components_test (3), jex_design_tokens_test. | Shared visual roles retained. |
| app/lib/dashboard_temperature_tab.dart | Temperature controls and range state; temperature_accessibility_test (4), widget_test. | Limits, endpoints and target geometry preserved. |
| app/lib/floating_monitor.dart | Flutter overlay controller, settings and lifecycle; floating_monitor_layout_contract_test (16), floating_monitor_accessibility_test, widget_test. | Single Flutter lifecycle owner retained; native visual runtime NOT VERIFIED. |
| app/lib/floating_monitor_bridge.dart | je_x_fyz/floating platform channel; floating_monitor_bridge_test (10), workflow contract tests. | Existing methods/payloads/failure semantics retained. |
| app/lib/floating_monitor_models.dart | Config/telemetry/runtime DTO, schema migration; floating_monitor_layout_contract_test, widget_test. | Schema v2 and legacy metric migration retained. |
| app/lib/floating_monitor_settings_view.dart | Stateless overlay setting renderer; floating_monitor_accessibility_test and layout tests. | Presentation only; no new service or BLE owner. |
| app/lib/floating_monitor_state.dart | Process-local overlay configuration/telemetry notifiers; layout tests. | Single state owner retained. |
| app/lib/floating_monitor_store.dart | Secure persisted overlay configuration; floating_monitor_store_test (4), layout tests. | Key/schema and storage failure behavior retained. |
| app/lib/home_notify.dart | Localized safety/device/OTA notification text; app_protocol_notify_contract_test (2), home_notify_ota_copy_test (9), localization/widget tests. | No OTA state-machine change. |
| app/lib/jex_animated_glyph.dart | Compact action glyph; widget_test. | Static action behavior retained. |
| app/lib/jex_animated_icon.dart | Telemetry animation state/ticker/painter; widget_test motion/reduced-motion suite. | Lifecycle/reduced-motion contracts retained. |
| app/lib/jex_design_tokens.dart | Semantic colors, 360-dp canvas, geometry, motion and typography; jex_design_tokens_test (11), shared component/widget tests. | No parallel tokens or palette shift. |
| app/lib/led_controls.dart | LED preview, mode/color selection; led_controls_accessibility_test, widget_test. | Firmware mode IDs and preview state retained. |
| app/lib/main.dart | Sole Dashboard BLE/GATT/P1/session/command/telemetry and OTA coordinator; P1 tests, firmware_qc_contract_test (27), firmware_touch_adaptive_sync_test (3), widget_test (123), usage_statistics_test (31). | Existing P1 generation fence covered by regression. Generic BLE write error output can include raw command text, and OTA has a password-bearing PASS command; logged as a separate security concern, not changed under the frozen OTA boundary. |
| app/lib/p1_ack_waiters.dart | FIFO ACK waiter ownership; p1_ack_waiters_test (6), P1 command tests. | Timeout/cancel/disconnect order retained. |
| app/lib/p1_command_contract.dart | Pure ACK/telemetry/write policy and write-session generation fence; p1_command_contract_test (12). | ACK remains separate from physical output telemetry. |
| app/lib/p1_frame_decoder.dart | P1 newline/SYNC frame parser; p1_frame_decoder_test (8). | Atomic, partial and oversized frame handling retained. |
| app/lib/p1_telemetry_contract.dart | Pure P1 key/value parser; p1_telemetry_contract_test (7), firmware QC and widget tests. | Protocol casing and ACK/telemetry separation retained. |
| app/lib/settings_pages.dart | Settings and preference subpages; settings_pages_accessibility_test, Floating Monitor layout and widget tests. | Theme, locale and navigation contracts retained. |
| app/lib/usage_statistics.dart | Local SQLite recorder, bounded queue, analytics and charts; usage_statistics_test (31), widget/localization tests. | Local schema v2 and retention retained; production SQLite migration/long-run profiles NOT RUN. |

#### Flutter App tests and shared test helpers (32)

| Path | Linked test coverage | Disposition |
|---|---|---|
| app/test/app_bootstrap_test.dart | 6 bootstrap/tamper/cloud failure cases. | Existing cases retained. |
| app/test/app_protocol_notify_contract_test.dart | 2 P1 protocol and stale notice cases. | Retained. |
| app/test/app_security_test.dart | 4 official-build fail-closed cases. | Retained. |
| app/test/app_settings_model_test.dart | 13 model/default/serialization/theme cases. | Retained. |
| app/test/app_settings_store_test.dart | 17 persistence/default/storage failure cases. | Retained. |
| app/test/connection_scan_coordinator_test.dart | 14 scanner arbitration/generation/FIFO cases. | Retained. |
| app/test/connection_scan_state_test.dart | 16 connection state/name/accessibility cases. | Retained. |
| app/test/dashboard_battery_telemetry_contract_test.dart | 2 phone battery source/heartbeat cases. | Retained. |
| app/test/dashboard_control_components_test.dart | 3 control state/geometry/semantics cases. | Retained. |
| app/test/dashboard_display_menu_test.dart | 6 lock precedence, action and viewport/locale/theme cases. | Retained. |
| app/test/dashboard_shared_components_test.dart | 3 shared card/section token cases. | Retained. |
| app/test/device_copy_notification_contract_test.dart | 7 API, notification, overlay/offline and OTA copy cases. | Retained. |
| app/test/firmware_qc_contract_test.dart | 27 static Firmware/App safety, OTA, BLE and telemetry contracts. | Retained; Firmware was read-only. |
| app/test/firmware_touch_adaptive_sync_test.dart | 3 Touch/Adaptive authority and synchronization cases. | Retained. |
| app/test/floating_monitor_accessibility_test.dart | 1 localized slider semantics/viewport/theme case. | Retained. |
| app/test/floating_monitor_bridge_test.dart | 10 method/argument/error/runtime-state cases. | Retained. |
| app/test/floating_monitor_layout_contract_test.dart | 16 ownership, schema, geometry and presentation cases. | Retained; not native screenshot evidence. |
| app/test/floating_monitor_store_test.dart | 4 schema/storage/failure cases. | Retained. |
| app/test/github_actions_workflow_contract_test.dart | 12 Dart workflow/security/release contract cases. | Retained. |
| app/test/home_notify_ota_copy_test.dart | 9 safe OTA result/localization cases. | Retained; no OTA execution. |
| app/test/jex_design_tokens_test.dart | 11 semantic token/geometry/motion cases. | Retained. |
| app/test/led_controls_accessibility_test.dart | 1 localized 48-dp LED action case. | Retained. |
| app/test/localization_contract_test.dart | 10 EN/ID parity, placeholders and safety semantics cases. | Retained. |
| app/test/p1_ack_waiters_test.dart | 6 FIFO/cancel/timeout/disconnect waiter cases. | Retained. |
| app/test/p1_command_contract_test.dart | 12 session fence/command/ACK/telemetry/readiness cases. | Retained. |
| app/test/p1_frame_decoder_test.dart | 8 atomic/split/oversized frame cases. | Retained. |
| app/test/p1_telemetry_contract_test.dart | 7 telemetry parsing/casing/ACK separation cases. | Retained. |
| app/test/settings_pages_accessibility_test.dart | 1 Settings root/subpage locale/theme/width matrix. | Retained; no Android screenshot. |
| app/test/support/source_contract_helpers.dart | Shared lexical source-fragment assertion helper. | Helper only; no standalone test declaration. |
| app/test/temperature_accessibility_test.dart | 4 localized target/range/viewport cases. | Retained. |
| app/test/usage_statistics_test.dart | 31 analytics/freshness/queue/retention/local storage/widget cases. | Retained; fake/injected repository is not a real migration fixture. |
| app/test/widget_test.dart | 123 App/dashboard/motion/localization/telemetry/accessibility regressions. | Retained; widget coverage is not Android/OEM screenshot proof. |

#### Android App build configuration (5)

| Path | Contract | Disposition |
|---|---|---|
| app/android/app/build.gradle | App id/namespace, SDK, version and production signing config. | App id com.horizontalzzz.jexfyz; versionName Telegram @horizontalzzz; minSdk 24, targetSdk 36, compileSdk 37; no changes. |
| app/android/build.gradle | Root Android build plugins/configuration. | No toolchain or dependency changes. |
| app/android/settings.gradle | Flutter/Android plugin management and project inclusion. | No wrapper/plugin changes. |
| app/android/gradle.properties | Gradle runtime/JVM behavior. | No memory/daemon changes. |
| app/android/app/proguard-rules.pro | Native entrypoint/MethodChannel keep rules. | No keep-rule weakening. |

#### Workflow and Code Full repository support (8)

| Path | Contract and tests | Disposition |
|---|---|---|
| .github/workflows/jexfyz-app-validation.yml | Main-only read-only source checks; test_je_app_workflow_contract.py. | Existing path filter already covers repo tests, scripts, app/android and signed/debug workflows; contents:read and no package/release stage. |
| .github/workflows/jexfyz-app-build-trigger.yml | Signed Release owner trigger, exact-SHA preflight, repair scope, signing and asset integrity; test_je_app_workflow_contract.py. | Narrowed metadata descendant allowlist; executable issue-body parser; original signer and Release gates retained. |
| tests/repository/test_je_app_workflow_contract.py | Live workflow source parser/guard/release tests. | Added parser and metadata-allowlist execution regressions. |
| scripts/check_task_slots.py | Exact task/status/SHA/cycle/scope slot validator. | New App-only repair WRITE_SCOPE path allowlist. |
| tests/repository/test_check_task_slots.py | Task-slot schema/continuous mode/scope regression suite. | Positive/negative App repair envelope and one-counter template tests added. |
| docs/templates/BUILD_APP_TASK_TEMPLATE.md | Canonical future Build App task packet. | Duplicate counter field removed; semantics now align with implementation commit counting. |
| docs/validation/APP_BUILD_NOTES.md | DEC-BRAIN-024 workflow and release procedure. | Explicit App-only repair paths and two-file metadata descendant rule added. |
| evidence/app/audits/APP_PREBUILD_AUDIT.md | Full current 80-path source/caller/test/requirements/workflow audit. | This traceability snapshot; hosted exact-SHA validation still pending. |

### Requirement-to-test/evidence matrix

| Requirement | Source of truth | Regression coverage | Evidence boundary |
|---|---|---|---|
| Official-build verification/bootstrap fail-closed | app_security.dart, app_bootstrap.dart, MainActivity.kt | app_security_test, app_bootstrap_test, widget_test | Source and hosted tests only; native verification runtime NOT RUN. |
| One BLE/GATT/session owner and scan arbitration | main.dart, connection_scan_coordinator.dart, connection_sheet.dart | connection_scan_coordinator_test, connection_scan_state_test, widget_test | Static/hosted checks; no physical BLE session. |
| P1 framing, ACK sequencing, session freshness and telemetry authority | p1_frame_decoder, p1_ack_waiters, p1_command_contract, p1_telemetry_contract, main.dart | Four P1 test files, Firmware QC, Touch Adaptive sync | Regression contracts; no hardware BLE validation. |
| Safe control/unknown state, display lock and temperature controls | dashboard controls/tabs/display/home/temperature | dashboard component/menu/temperature tests, widget_test | Widget/source coverage; no physical output validation. |
| Settings persistence, language and theme | app_settings.dart, settings_pages.dart | model/store/accessibility/localization tests | Mocked/unit/widget tests; no user data migration. |
| Floating Monitor schema/channel/ownership/native bridge | Flutter floating modules and Kotlin bridge/service | bridge/store/layout/accessibility/device copy tests | Flutter/static contracts; WindowManager/OEM runtime NOT VERIFIED. |
| Notifications/permissions and API compatibility | home_notify.dart, MainActivity.kt, foreground services | device-copy, localization and widget tests | Static/Flutter coverage; native notification runtime NOT RUN. |
| Usage Statistics data freshness, retention and bounded queue | usage_statistics.dart | usage_statistics_test and widget tests | Fake/injected repository plus source contracts; real SQLite migration and 1h/6h/24h profiling NOT RUN. |
| Visual hierarchy, canvas, locale/theme, accessibility and motion | Dashboard, settings, tokens, controls, icons | widget/token/settings/temperature/LED tests | Whole-App visual acceptance NOT VERIFIED; no source-bound screenshot matrix in this package. |
| Read-only Source Validation | jexfyz-app-validation.yml | test_je_app_workflow_contract.py | Path filter verified statically; exact-SHA hosted run pending. |
| Signed Release task/source/provenance/security | jexfyz-app-build-trigger.yml, task checker and template | Python workflow/task-slot tests and Dart workflow contract tests | Preflight hardening source added; no Build App issue/run was created. |

### Separate risks and explicit non-claims

- BLE App identity remains BLOCKED as recorded in docs/interfaces/BLE_APP_AUTH.md. Bonded Just Works plus SYNC_READY is not proof of official App identity; no backend enrollment or Firmware security change was made.
- OTA remains protected/frozen by docs/safety/OTA_PROTECTION.md. The existing generic BLE write exception log in main.dart includes the raw command string; the OTA password command uses PASS:<password>. This is a separate potential credential-log exposure; no change was made because OTA/security remediation requires separate Diskusi scope and authorization.
- Local Flutter, Dart, Gradle, ADB and emulator execution were not available from this repository interface. Do not claim local formatter/analyzer/Flutter/Android checks; hosted Actions on the final exact SHA are the required validation.
- No current Android/Kotlin runtime, OEM notification/WindowManager, whole-App screenshot matrix, native overlay proof, real SQLite migration fixture or multi-hour statistics profile was observed. Whole-App visual status remains VISUAL NOT VERIFIED.
- No Build App issue or signed workflow was triggered. No APK, Android release package, signing, GitHub Release/tag/asset, Firebase production operation, Firmware compile/BIN/OTA/flash, BLE hardware connection or physical cooler test was performed.


## Historical CODE_FULL checkpoint — WP10 FINAL CLOSURE COMPLETED — 2026-11-29

**Disposition: WP10 COMPLETED.** The owner issued a fresh explicit @Thinking Eksekusi Code! command authorizing exactly this final work package. No next package was started.

- **Canonical live baseline:** TenzoNkz/JEXFYZ-App, branch main; preflight HEAD 98c4273e688aa4902c9e11a0a1815c5c451826c7; recursive tree SHA 251e88b0251efbe90850aea2763591106a520349; 185 entries / 139 blobs / 46 tree entries; truncated=false.
- **Register:** REPOSITORY_UPGRADE_PLAN.md was reconciled to 139 unique rows for 139 live blob paths, with no missing, stale or duplicate paths. All 12 Dart paths touched by the historical formatter patch were independently re-read at current blob SHAs, classified and checked for relevant comments/caller/test contracts.
- **Source/test validation:** Validation Only #339 / run 46127470525 / job 140925152695, exact source/test SHA c6206989cb0e30c94578c95b4d9c13bde5d36d71, terminal SUCCESS — locked dependencies PASS; formatter 63 files / 0 changed; analyzer 157 info / zero warnings/errors; Flutter suite 362/362 PASS. The live WP10 preflight tree compared against #339 differs only in 11 Markdown paths; all App source/test/config/workflow/Gradle/asset blobs are identical. #339 is therefore still exact-source/test evidence for current main.
- **Test review:** test/widget_test.dart is 5,097 lines with 120 test declarations (17 widget + 103 regular), 89 source reads across 45 test bodies and 10 whitespace-normalized containsDartFragment assertions. Those source-fragment checks are lexical structural contracts, not AST-aware or independent runtime behavior proofs; their false-positive limitation remains explicit. No assertion was weakened or removed.
- **Comments and compatibility:** the 12 formatter-touched files were inspected for stale version names, incorrect units/timing, obsolete assumptions and claims that overstate CI/device behavior. No material correction was justified. P1 V3.1/V3.2 handshake and V6.6+ LED_SYNC comments are protocol compatibility milestones; current Firmware reference records V7.2. No Firmware source or compile was performed.
- **Historical validation failures:** Validation Only #337/#338 were formatter-only failures on two WP9 tests; dependency, analyzer and 362/362 tests passed. Exact canonical runner output was applied without assertion changes, then #339 passed all gates on the final SHA. These failed runs remain part of the evidence history.
- **Build App separation:** Build App #174 remains terminal SUCCESS on immutable source c1408fff0fae10bf6b98237c4485c2c5fb77c368; it predates this WP10 closure. No Build App, APK, signing, Release/tag/asset operation was performed during WP10.
- **Residual gates:** local Flutter/Dart/Gradle/ADB/emulator are unavailable, so local checks are BLOCKED / NOT RUN. Android/Kotlin current-main runtime, native Floating Monitor Canvas/WindowManager behavior, whole-App screenshot matrix, SQLite v1→v2 fixture and Usage Statistics 1h/6h/24h profiles remain NOT RUN. Whole-App VISUAL NOT VERIFIED; the Home locked-card capture is reviewed only for that surface.
- **Protected/deferred scope:** BLE identity/security remains blocked/protected. Launcher icon alpha/transparency discrepancy and cooler-art binary not inspected remain protected for owner review. Cooler BLE discovery/session, commands, telemetry, Firmware interaction, thermal/electrical behavior and OTA remain DEFERRED / NOT TESTED. No protected asset or executable source was changed.
- **WP10 scope outcome:** documentation/status/register/handover only. No App source/test/config/workflow, Firmware/BIN, P1 wire/security, OTA, Firebase production, signing material, APK/Release, flashing or device operations changed. Because only Markdown documentation changed and the Validation Only path filter excludes these paths, no new Validation Only run was expected; #339 remains applicable to the identical source/test tree.
- **Next step:** WP0–WP10 sequence has no pending package; WP10 is the final package and is COMPLETED. Any new work requires a fresh owner command in its proper workspace.

---

## Previous CODE_FULL checkpoint — WP9 source/test COMPLETED / Validation Only #339 SUCCESS / Home screenshot subsequently reviewed — 2026-11-28

**Disposition: WP9 source/test implementation and the current-stage Home locked-card screenshot review are COMPLETED.** The owner later accepted Build App #174 and supplied a new Home/Light/disconnected locked-card capture. That evidence closes only the changed Home card screenshot item; it does not constitute the whole-App visual matrix. WP10 is now COMPLETED in the latest checkpoint at the top of this file.

- **Exact validated source/test SHA:** c6206989cb0e30c94578c95b4d9c13bde5d36d71, on main. Production implementation commit 62a89aa3602575062f268c4823a186f034faf9ec; matrix commit 80fb686609ce60112e0e67d185a23488a71bb0df; Home-to-Connection source-contract commit 49bc706986600b52f21666abd57ab71bdb1ca9f2; formatting-only commit c6206989cb0e30c94578c95b4d9c13bde5d36d71.
- **Implementation:** disconnected Dashboard lock card has no Connect/Hubungkan CTA or callback. Home top-left Bluetooth remains the single Home entry point to the existing guarded manual Connection flow. Pointer blocking, semantics exclusion, lock precedence, blur/dim and existing BLE/session ownership are preserved.
- **Regression:** 350/420-dp × EN/ID × Light/Dark matrix for the disconnected lock card; no CTA/action widgets in either language; viewport bounds, semantics and no widget exception. A structural source contract preserves Home button → _showBluetoothMenu → manual coordinator → modal → ConnectionSheetContent → existing scan/connect callbacks and cleanup.
- **Changed paths:** lib/dashboard_display_menu.dart, lib/main.dart, test/dashboard_display_menu_test.dart and test/widget_test.dart. No P1 wire, BLE transport, native renderer, Firmware, OTA, Firebase production, signing or workflow code changed.
- **Validation Only #339:** run 46127470525 / job 140925152695, exact SHA c6206989cb0e30c94578c95b4d9c13bde5d36d71, terminal SUCCESS: locked dependencies PASS; formatter 63 files / 0 changed; analyzer 157 info / 0 warnings / 0 errors; Flutter 362/362 PASS; workflow summary SUCCESS.
- **Validation recovery:** #337 / run 46126865168 and #338 / run 46127149091 failed only formatter checks; dependencies/analyzer and 362/362 tests passed. Exact runner output was applied; #339 verifies final formatted files.
- **Package/visual boundary:** Build App #174 later completed successfully on immutable source c1408fff0fae10bf6b98237c4485c2c5fb77c368. The owner subsequently supplied a 691 × 1536 px Home/Light/disconnected screenshot showing the updated informational lock card without Connect/Hubungkan; the owner labels it as the latest App, but image metadata does not independently identify the APK/source. That changed Home item is SCREENSHOT REVIEWED. No package was built during WP10.
- **Remaining visual limits:** unshown Dashboard tabs, Settings subpages, Usage Statistics, additional dialogs/sheets and Floating Monitor configuration/native overlay remain outside the accepted screenshot set. Do not infer an overall Android/OEM visual PASS from hosted Flutter CI.
- **Deferred hardware:** cooler BLE discovery/session, commands, telemetry, Firmware interaction, thermal/electrical behavior and physical cooler operation remain DEFERRED / NOT TESTED.
- **Disposition follow-up:** the later owner-provided Home locked-card screenshot is recorded in DESIGN_NOTES.md, PROJECT_STATE.md and HANDOVER.md. Unshown surfaces and physical cooler/BLE remain unverified/deferred; WP10 Final Closure is now COMPLETED.

---

## Previous WP9 Settings accessibility checkpoint — Validation Only #329 (before Build #173 owner acceptance) — 2026-11-28

**Disposition: WP9 remains BLOCKED / VISUAL NOT VERIFIED.** The Flutter regression extension is validated, but the package's visual acceptance still requires actual Android/OEM screenshots. This command is limited to WP9; WP10 has not started.

- **App implementation baseline:** `048c22ba4722848b962dc58d5b3e9dc7fe994961` (the only WP9 code addition is a test; no production App source changed).
- **New regression test:** `test/settings_pages_accessibility_test.dart`, final blob `607c82158b78b0c6978f0edaa09a66bd57b028c9`. It checks Settings root plus About, Language, Appearance, Notifications and Bluetooth subpages at 350/420-dp × EN/ID × Light/Dark; verifies localized labels, no layout exceptions and Settings root InkWell hit height >=48 dp. No persistence mutation, permission request, BLE, native method or device operation is invoked.
- **Validated source/test SHA:** `1488577fcb97099bc32a069560cfb373760c2e41`. Validation Only #329 / run 46116428334 / job 140891199755, terminal SUCCESS on exact source/test SHA 1488577fcb97099bc32a069560cfb373760c2e41: locked dependencies PASS; formatter 63 Dart files / 0 changed; analyzer 159 info diagnostics / 0 warnings / 0 errors; full Flutter suite 360/360 PASS; final summary SUCCESS.
- **CI repair:** Validation Only #328 failed only on formatter drift in this new file while dependency resolution, analyzer and 360/360 tests passed. The exact canonical formatter output was applied as a formatting-only commit `1488577fcb97099bc32a069560cfb373760c2e41`; #329 is the successful exact-SHA validation. No assertion was weakened or changed to force green.
- **Tree/register:** 185 recursive entries / 139 blobs / 46 trees, `truncated=false`; REPOSITORY_UPGRADE_PLAN now includes 139 unique live blob paths.
- **Visual boundary:** no actual current-SHA screenshot/golden matrix is available. Existing Build #167 Home capture is historical and incomplete; current Release source `67ff49fdb566a2fa7748e32e5207217c8e4b98b7` predates the validated App source/test SHA. Flutter widget tests and Validation Only are not Android/OEM/native Canvas/WindowManager evidence. Whole-App outcome remains **VISUAL NOT VERIFIED**.
- **Unblock:** actual Android/OEM captures must cover Home, five Dashboard tabs, Connection, Settings/subpages, Usage Statistics, applicable dialogs/sheets and Floating Monitor at applicable viewport/locale/theme/state/accessibility/reduced-motion cases, with exact source SHA and device/density metadata. Native overlay evidence is separate. No WP10 activity is authorized by this command.

---

## Initial WP9 screenshot-matrix blocker — HISTORICAL BEFORE BUILD #173 OWNER ACCEPTANCE — 2026-11-28

**Disposition: BLOCKED. WP9 is not COMPLETED.** This `@Thinking Eksekusi Code!` command selected WP9 only. The package's mandatory acceptance is rendered Android App evidence; the connected repository/CI environment cannot capture or inspect the required device/OEM screenshots, and no such screenshot set was supplied in this execution. No visual PASS or source defect is inferred.

- **Code/test baseline:** exact source/test SHA `048c22ba4722848b962dc58d5b3e9dc7fe994961` is the latest validated App code checkpoint. Validation Only #327 / run `46113283625` / job `140881362489` completed SUCCESS on that exact SHA: locked dependencies PASS; formatter 62 Dart files / 0 changed; analyzer 159 info, 0 warnings and 0 errors; Flutter suite 359/359 PASS. This is Flutter regression/CI evidence, not visual or Android evidence. The 10 commits from that code/test SHA to the current documentation checkpoint `c0fe886c93d3f0de03689a5f922e5fdb181908a4` are documentation-only; no App source or tests changed.
- **Partial widget/accessibility coverage already present:** Home fixed-canvas rendering is exercised at 350/420 dp across English/Indonesian and App theme presets; Temperature accessibility covers 360/420 dp, EN/ID, Light/Dark, endpoint and semantics behavior; LED mode controls cover 350-dp Light/EN and 420-dp Dark/ID; Floating Monitor settings cover 350/420 dp × EN/ID × Light/Dark and localized slider semantics. These tests run inside Flutter's widget test environment. They do not capture the Android system UI, native Canvas/WindowManager overlay, device fonts/insets, or OEM rendering, and they do not constitute the full screen/state screenshot matrix.
- **Visual asset/evidence inventory:** the live recursive tree has 184 entries / 138 blobs / 46 trees, `truncated=false`; its image files are only the approved cooler/logo/icon assets. No screenshot or golden baseline files are present. The one recorded owner screenshot is the historical Build #167 Home image (2026-11-24), English / Light / disconnected, with no exact source SHA, logical dp width, density or text-scale metadata. It is insufficient for the current matrix. The live `jexfyz-latest` release points to source `67ff49fdb566a2fa7748e32e5207217c8e4b98b7`, older than the WP8 validated source/test SHA; it is not current WP9 evidence.
- **Execution environment:** `flutter`, `dart`, `gradle`, `adb` and `emulator` are absent; `ANDROID_HOME` and `ANDROID_SDK_ROOT` are unset. No Android emulator/device screenshot capture is available. The live Validation Only workflow runs locked Flutter dependency resolution, read-only Dart formatting, Flutter analyzer and `flutter test`; it does not run Android/Kotlin rendering tests or take screenshots.
- **WP9 acceptance still required:** actual App captures for Home, all five Dashboard tabs (Voltage, Control, Adaptive, LED, Temperature), Bluetooth Connection, Settings and subpages, Usage Statistics, applicable dialogs/sheets and Floating Monitor. Cover applicable 350/420-dp and narrow supported widths, portrait/constrained height, EN/ID, Light/Dark, connected/disconnected/error/locked states, enlarged text/accessibility and reduced motion. Capture metadata must identify the exact App source SHA, device and Android version, logical viewport dp, physical screenshot dimensions/density, locale, theme, text scale/reduced-motion state and device state. Capture the native Floating Monitor renderer separately from Flutter settings. Do not infer native/OEM behavior from a Flutter widget or golden.
- **No implementation change:** no App source, test, asset, workflow, native code, Firmware, OTA, Firebase, signing, release, APK, flash or physical-device operation was changed or started in WP9. No new Validation Only run was triggered because this evidence-only pass made documentation updates only; #327 remains the latest verified code/test CI result.
- **Unblock condition:** provide/review a coherent actual Android screenshot set generated from App source/test SHA `048c22ba4722848b962dc58d5b3e9dc7fe994961` with the metadata and states above, or arrange an explicitly authorized owner-side test deployment that can produce that exact-SHA evidence. A package from an older Release does not qualify. After evidence is available, a fresh `@Thinking Eksekusi Code!` command is required to resume WP9. WP10 has not started and remains behind WP9.

---

## Latest CODE_FULL checkpoint — WP8 Floating Monitor boundary COMPLETED / Validation Only #327 SUCCESS — 2026-11-28

**WP8 is COMPLETED.** The fresh 2026-11-28 `@Thinking Eksekusi Code!` command authorized only this boundary extraction. No WP9 work was started.

- Extracted immutable config/telemetry/runtime models, process-local notifier state, secure persistence, typed native MethodChannel bridge and stateless Flutter Settings renderer into `floating_monitor_models.dart`, `floating_monitor_state.dart`, `floating_monitor_store.dart`, `floating_monitor_bridge.dart` and `floating_monitor_settings_view.dart`. The original `floating_monitor.dart` remains the permission/lifecycle controller. AppBootstrap explicitly publishes restored config; Dashboard captures selected language in authoritative telemetry snapshots and remains sole BLE/GATT/P1/session/telemetry/command owner.
- Preserved config schema v2 and v1 metric migration, secure/native storage identities, six metric IDs, size/opacity ranges/defaults, channel/method names and native JSON compatibility. Runtime diagnostics are projected through a typed DTO accepting both current and legacy key names. Store no longer owns UI notifiers; bridge does not own BLE or persistence; stateless view does not own storage/channel/lifecycle.
- Native `FloatingMonitorService.kt`, `MainActivity.kt` and AndroidManifest are unchanged. Native Canvas/WindowManager is still a separate renderer. No service restart/reattach/recovery behavior changed.
- **Validation Only #327** / run `46113283625` / job `140881362489`, exact source/test SHA `048c22ba4722848b962dc58d5b3e9dc7fe994961`, terminal SUCCESS: dependencies PASS; formatter 62 files / 0 changed; analyzer PASS (159 info, zero warning/error); full Flutter suite 359/359 PASS; summary SUCCESS.
- Earlier CI failures #324–#326 were repaired without weakening gates: restored the parent library services import needed by a Notifications part; removed accidentally captured formatter diagnostic footer lines; migrated a locale source-contract assertion to Dashboard's actual owner. Final #327 validates the repaired state.
- Live tree at validation: 184 recursive entries / 138 blobs / 46 trees, `truncated=false`; the register is being closed to 138 unique tracked paths. Local Flutter/Dart/Gradle/ADB BLOCKED / NOT RUN. No Android/Kotlin build, native overlay runtime, physical device or Android/OEM screenshot; Whole-App visual remains **VISUAL NOT VERIFIED**. No App package was built.
- **Next pending WP9 — visual/regression evidence — WAITING_OWNER:** screen/state/accessibility visual evidence only after a new explicit owner command; no WP9 scope is started here.

---

## Latest CODE_FULL checkpoint — WP7 Usage Statistics static audit COMPLETED — 2026-11-28

**WP7 is COMPLETED as a read-only source/test audit.** The fresh 2026-11-28 `@Thinking Eksekusi Code!` command authorized this one WP. No App source, test, schema, workflow, Firmware or runtime behavior was changed.

- Live source/test blobs: `lib/usage_statistics.dart` `3ec69d21305226bf06983b86dc4ef6b330dd4163`; `test/usage_statistics_test.dart` `ca3ba978d750bd9c33fe5584e9ae2d24f981640f`; Dashboard caller `lib/main.dart` `68c3d2b0dc5307ea5c9496d67a9c8851a49846f3`. The source and test blobs exactly match the blobs validated by Validation Only #303 on `6bdb6cc6d712120bb7afa1bd3d4ba4f31e733a0d`.
- Static review confirms schema v2 and v1→v2 sparse-sample migration; 30-day retention with independent pre-cutoff Battery/HOT baselines; raw 1-Hz sensor observations; synchronized cooler-scoped sessions; HOT-only P1 coverage/freshness; explicit null gaps; session-safe, gap-safe 1,600-point render decimation; and 64+8+1 bounded FIFO writer admission. Clear History does not seed cached temperatures or HOT freshness.
- Reviewed 29 Usage Statistics tests: pure analytics, HOT freshness, time weighting, session/gap behavior, gap-heavy decimation, queue pressure/admission, source-contract checks and page/widget cases. Migration/retention tests inspect source contracts; they are not a live sqflite upgrade fixture.
- **Validation Only #303** / run `46107526220` / job `140863506688`, exact source/test SHA `6bdb6cc6d712120bb7afa1bd3d4ba4f31e733a0d`, terminal SUCCESS: locked dependencies PASS; formatter 57 files / 0 changed; analyzer 159 info diagnostics, zero warnings/errors; full Flutter suite 358/358 PASS. Current main after this test SHA contains documentation-only commits; the relevant source/test/workflow blob SHAs are identical. No CI run is triggered by these documentation-only paths.
- Local Flutter/Dart/Gradle/ADB are unavailable: local focused/full tests, formatter, analyzer and Android/Kotlin build BLOCKED / NOT RUN. SQLite v1→v2 runtime fixture, 1h/6h/24h profiles, sustained writer-pressure/long-session tests and Android/OEM screenshots/device behavior NOT RUN. Whole-App visual remains **VISUAL NOT VERIFIED**.
- A future profile should measure summary recomputation per one-second chart batch, SQLite write throughput/growth, queue rejection/backlog and frame time before any optimization. State-event timestamps are assigned inside the serial write callback, unlike pre-enqueue temperature receipt timestamps; possible timestamp drift under backlog is recorded as unmeasured, not a confirmed defect.
- No source/test/Firmware/OTA/Firebase/build/release/signing/device change. No App package was built.

**Next pending WP: WP8 — Floating Monitor configuration/persistence, Dart bridge/state projection and stateless Flutter presentation versus native Canvas/WindowManager contract. Status: WAITING_OWNER; do not start until a fresh explicit `@Thinking Eksekusi Code!` command.**

---

## Latest CODE_FULL checkpoint — WP4 shared Dashboard switch row accepted / Validation Only #274 SUCCESS — 2026-11-28

- Verified App source/test SHA: cc25bd259339d23597cb28fe5636929dc8664176. Validation Only #274 / run 46076998762 / job 140766970296, push-triggered terminal SUCCESS: dependencies PASS; Dart formatter 55 files / 0 changed; analyzer 139 info diagnostics, zero warnings/errors; Flutter suite 347/347 PASS; summary SUCCESS.
- WP4 shared control-row extraction: JexDashboardSwitchRow renders Fan/Peltier/Adaptive/LED power rows from supplied values, state-known flag, localization, animation state and guarded callback. Dashboard remains the adapter and retains command/session authority. No BLE/P1/GATT, wire, scanner or OTA change.
- Semantic tokens added at existing component-specific values: icon 42 dp; row horizontal/vertical inset 12/7 dp; icon-label, subtitle-top and state gaps 12/2/8 dp; type 13/10.5/10 sp; row/icon radii 18/14 dp. Theme fill/border logic, confirmed-state animation gate, localized ON/OFF, unknown-state fallback and 54×48 dp toggle hit target preserved.
- Tests: 11 exact role-value assertions plus rendered widget test verifying natural 64-dp height with 62-dp minimum constraint, icon geometry, type sizes, Tristate ON/enabled state, tap action and callback. Existing source contracts in widget/Firmware-QC tests were migrated to the extracted widget and language input; no Firmware source/config/BIN change.
- Direct-main commit chain for this WP4 slice: source 85f88f5016dbc5e1d601a358dfb67e018084ab88; test-contract maintenance fcbf2e837a1ef1cd34c12d8c3bb1594b05fc3b89; formatter-output cleanup 5b1820fc0ed9f7e92f73c9e79825b80e05eae031; rendered-height/semantics fix 3139c1caada13dbec72090725821e83fcafb1f59; Tristate API correction cc25bd259339d23597cb28fe5636929dc8664176. Startup session checkpoint remains 8459a3d097f72a519d225116d9448b940a053f8c.
- CI recovery history retained: #270 had five legacy source-contract/fixture assertions failing (342 passed); #271 failed because formatter stdout was inadvertently captured as Dart source; #272 found extra trailing newlines plus 64-dp actual vs 62-dp minimum assertion (346 passed); #273 found nonexistent SemanticsFlags.hasToggledState (346 passed). Root causes corrected without weakening gates. Final #274: 347/347 PASS.
- WP0 full static audit of lib/main.dart recorded at blob c2821452079e798bfaaac99acb82af1f6e127c86 (4,567 lines). Dashboard remains sole BLE/GATT/P1/frame/SYNC/SYNC_READY/ACK/telemetry/session/serialized-command owner. Scan generation fencing, manual/passive arbitration, reconnect/disposal, atomic snapshot and ACK-vs-telemetry confirmation inspected. OTA/Firebase source protected and untouched; Dashboard decomposition remains open.
- Live inventory: 177 recursive entries / 131 tracked blobs, truncated=false. Register reconciled to 131 unique tracked-path dispositions, including test/dashboard_shared_components_test.dart and the new test/dashboard_control_components_test.dart.
- Remaining quality limits: local Flutter/Dart/Gradle/ADB unavailable (local formatter/analyzer/tests/Gradle BLOCKED / NOT RUN); no App package or Android/Kotlin build; no Android/OEM screenshot or physical-device test. VISUAL NOT VERIFIED. Usage Statistics SQLite migration fixture and 1h/6h/24h profiles NOT RUN. Existing widget_test.dart source-fragment assertions are lexical, not AST/comment-aware; broader brittleness review OPEN.
- Next dependency-ordered UI slice: WP5 Temperature presentation. Audit lib/dashboard_temperature_tab.dart and test/temperature_accessibility_test.dart, preserving Hotside 40–50°C, 5V 20–30°C ceiling, 12V 30–40°C floor, read-only 9V zone, Adaptive/transition and connection locks, cross-zone boundary guards, localized +/- semantics and 48×48-dp actions. No range/command/session, palette, font, fixed-canvas or DPI change. Expand viewport/theme/localization/accessibility checks; no VISUAL PASS without real Android/OEM renders.


## Owner-requested full App rework + premium UI redesign — 2026-11-26

**Authorization and execution mode.** The owner authorizes incremental App-only source, test, documentation, configuration and static-audit work in CODE_FULL through WP0–WP10. ChatGPT/Codex is the sole author and reviewer; changes are committed directly to `main` after exact HEAD/blob preflight and complete diff review. Each package requires appropriate focused/full checks and Validation Only evidence on the exact SHA before dependent work proceeds. This is not a big-bang rewrite and is not Build App authorization.

### Architecture and ownership invariants

- Progress from the oversized Dashboard/entry source toward explicit App bootstrap/root, shared semantic design system, pure device-session/P1 contracts, feature-screen presentation and persistence boundaries. Move one coherent responsibility at a time after inspecting all callers, state mutation, side effects and tests.
- `DashboardScreen` remains the single BLE/GATT/P1/session/ACK/telemetry/command authority. Preserve P1 UUIDs, frame boundaries, command vocabulary, SYNC/SYNC_READY gates, serialized writes, scanner ownership/generation invalidation, reconnect/disposal and the distinction between command ACK and telemetry-confirmed physical state.
- Extracted presentation receives immutable values and existing guarded callbacks. It must not initiate radio work, send P1 writes, infer hardware state from ACK, persist device state or create a second BLE owner.
- Native `FloatingMonitorService` Canvas/WindowManager is a separate renderer, not a Flutter widget tree or BLE owner. Same-session recovery after unexpected native service death remains a product decision; do not add retries/backoff/reattach policy before the owner decides.

### WP0–WP10 dependency order

1. **WP0 — Live baseline and file disposition.** Reconcile status, current main HEAD, full recursive tree and `truncated`; compare every tracked path with the register; record current behavior/test baseline; independently review formatter-touched Dart files; distinguish source review, test execution and visual evidence.
2. **WP1 — App preferences and persistence.** Preserve AppSettings/KnownCooler/FloatingStore keys, defaults, JSON/schema and error semantics. Add failure-injection tests only to characterize existing behavior. No app/storage identity or schema migration without an explicit migration decision.
3. **WP2 — Bootstrap, app root and Settings presentation.** Preserve official-build gate, ordered startup, Firebase best-effort/App Check sequencing, orientation and root launch. Settings extraction is presentation/navigation only; preference writes continue through canonical stores.
4. **WP3 — Device-session and P1 boundaries.** Keep BLE radio/GATT/session in Dashboard. Pure frame decoder, command classification and ACK-waiter lifecycle must remain transport-free. ACK is never physical-state proof.
5. **WP4 — Semantic design system.** Build on existing JE X FYZ brand, approved artwork/assets, Phosphor family, palette and typography. Define semantic surface/foreground/outline/accent/status roles, type, spacing, shape and control geometry. Share tokens by proven component role, not similar numeric sizes.
6. **WP5 — Dashboard feature presentation.** Refine Home, Voltage, Control, Adaptive, LED and Temperature independently while preserving each task identity, seven Home metric rows, approved cooler hero/artwork, 360-dp composition and DPI/fixed-canvas scaling. Extract presentation-only widgets only when geometry, semantics and callback ownership are genuinely common.
7. **WP6 — Connection, Settings and transient UI.** Refine Bluetooth Connection, Settings/subpages, dialogs/sheets and Floating Monitor configuration. Preserve permission/state/error precedence, scan ownership, focus and screen-reader semantics. New/changed controls target 48×48 dp; documented Connection controls remain at 40–42 dp and must not shrink.
8. **WP7 — Usage Statistics.** Preserve schema v2 and v1→v2 migration, 30-day retention, raw 1-Hz samples, session/timestamp semantics, HOT-only freshness, explicit null gaps, gap-safe decimation and bounded 64+8+1 queue. Profile 1h/6h/24h before optimization; no raw history to Firebase.
9. **WP8 — Floating Monitor boundary.** Separate configuration/persistence, Dart bridge/state projection and stateless Flutter presentation from native Canvas/WindowManager through value/method contracts. Native service lifecycle recovery remains frozen pending a product decision.
10. **WP9 — Visual/regression evidence.** Exercise relevant 350/420-dp widths and narrow supported widths, portrait/constrained height, EN/ID, Light/Dark, connected/disconnected/error/locked, enlarged text/accessibility and reduced motion. Widget/golden/CI evidence is not Android/OEM screenshot evidence. No VISUAL PASS without real rendered evidence.
11. **WP10 — Final closure.** Reconcile all live file dispositions, comments, formatter deltas, tests, full diffs, commits, exact-SHA Validation Only, residual risks, platform evidence and durable handoff.

### Design direction and protected scope

- **Quiet Luxury / Precision Instrument:** hierarchy, typography, proportion, spacing, tactile controls and restrained purposeful motion; no generic dashboard/card templates, decorative glow/gradient stacks or default visual effects.
- Preserve brand, fonts, assets, palette semantics, approved Home composition, seven metric rows, 360-dp canvas and scaling formula. Composition/token change requires recorded evidence, alternatives and accessibility/localization impact.
- Preserve English/Indonesian, semantic Light/Dark behavior, meaningful contrast, focus and screen-reader semantics. No new state-management/navigation/animation package without a separate compatibility/value case.
- Excluded: Build App/APK/sign/release/tag/asset operation, Firmware/BIN, P1 wire change, BLE identity/security implementation, OTA transport/certificate/image-authentication/recovery, Firebase production/backend mutation, signing secrets/keystores, flashing and physical device operation. Firmware Update UI is presentation-only. Functional Firmware editing requires a separate explicit Firmware-source scope and safety skill.

### Current checkpoint

The Dashboard remains the sole BLE/GATT/P1/session/ACK/telemetry/command owner; the single BLE/session authority and protected P1 contracts remain unchanged. WP10 Final Closure is COMPLETED against the live 139/139-path register. The latest exact App source/test result remains Validation Only #339 on c6206989cb0e30c94578c95b4d9c13bde5d36d71 (362/362); the subsequent WP10 preflight tree differs only in Markdown docs. The 12 formatter-touched Dart files were independently re-reviewed. Whole-App visual status remains VISUAL NOT VERIFIED; Usage Statistics SQLite migration fixture and 1h/6h/24h profiles, Android/OEM/native overlay runtime and physical cooler/BLE behavior remain NOT RUN / DEFERRED / NOT TESTED. DESIGN_NOTES.md → “Full App visual redesign brief — owner request 2026-11-26” remains the visual design authority.

---

## HISTORICAL — CODE_FULL checkpoint after Validation Only #223 (superseded by #247)

- Latest validated App test source: `1cd1843a5fe0b635601b895276e15286919075fa`; recursive main tree 168 entries / 122 blobs / 46 trees, `truncated=false`; path inventory completeness remains distinct from content/architecture review.
- Validation Only #223: run `46042517291` / job `140653549455`, exact test source SHA `1cd1843a5fe0b635601b895276e15286919075fa`, terminal SUCCESS — dependencies PASS; formatter **46 files / 0 changed**; analyzer PASS (`--no-fatal-infos`, 129 info-level diagnostics, zero warnings/errors); full Flutter suite **306/306 PASS**. FloatingStore storage-only tests were previously green on #220 / run `46041661617`, exact SHA `975ec00f06ed69563985e3bbb81b0cd02cebba23`.
- WP4 Batch 1: `JexShapeTokens.compactControlRadius = 11.0` continues to name the matching Lock Voltage/LED compact-control corner role; existing dimensions/padding are preserved.
- WP4 Batch 2: `JexStatisticsTypographyTokens.axisLabel = 10.0` names the feature-specific Statistics chart axis typography shared by the Y-axis tick labels and the two X-axis time endpoints. Source-contract tests check the token value and exactly three painter uses. A formatter-only assertion-layout correction was committed in `test/usage_statistics_test.dart` before #213; no chart geometry, tick calculation, localization, data or persistence behavior changed.
- WP4 cross-route audit: shared layout, semantic color, typography and shape foundations exist across Dashboard, Settings, Statistics, LED and Floating Monitor. Search results show other similar numeric sizes, but their consumers occupy different component roles; no further global typography token is justified from those matches alone. Preserve chart plot geometry, 360-dp canvas/DPI compensation, device thresholds and status colors as domain-specific contracts.
- Next bounded work: continue route/consumer role classification and the Dashboard `main.dart` ownership/content audit. Any new token or extraction must have a proven semantic role, caller map, focused regression and exact-source validation.
- Floating Monitor test follow-up: `test/floating_monitor_store_test.dart` adds four FloatingStore schema-v2 load/save/error tests; `test/floating_monitor_bridge_test.dart` adds ten MethodChannel tests for permission, start/stop, configuration/telemetry payloads, runtime state and error handling. The tests cover the Dart persistence/bridge contract only; Kotlin service, Android permission UI, WindowManager/Canvas and actual overlay behavior were not exercised. Same-session recovery after unexpected native service death remains a product decision; do not invent an automatic retry policy before that decision.
- Still open: full Dashboard `main.dart` content/ownership audit; remaining large-module reviews; WP5 screen refinement and screenshot/design acceptance; WP6 Connection/Settings/dialogs; WP7 Usage Statistics performance/architecture; WP8 Floating Monitor lifecycle recovery decision, native/Android integration and screenshot/device acceptance; WP9 screenshots/goldens/integration/platform evidence; WP10 final file/diff/governance closure.
- Evidence boundary: local Flutter/Dart/Gradle/ADB unavailable. Android/Kotlin compile, actual screenshots/OEM/device behavior, SQLite v1→v2 runtime fixture and 1h/6h/24h profile remain NOT RUN. Whole-App visual outcome **VISUAL NOT VERIFIED**. Build #167 remains latest published package on immutable source `0dd96228d33b08c66e736ae91a8a6c3e5c3ddb81`; current main is not packaged. No Build App/APK/sign/release, Firmware/BIN/OTA/Firebase production/device operation occurred.
---

## HISTORICAL — CODE_FULL checkpoint after Validation Only #198 (superseded by #205)

- Validated App source: 727f30a0f0cb6bbb14921b4a9ded77b668cc0183; source root tree 2408f2e0c1f0a430ec6d548081fd209c86452a3c; 166 entries / 120 blobs / 46 trees, truncated=false; canonical file register now covers 120/120 unique tracked paths with no duplicate rows.
- Validation Only #198: run 45986589466 / job 140463697552, exact SHA above, terminal SUCCESS — locked dependencies PASS; read-only formatter PASS (44 files / 0 changed); analyzer PASS (121 information-level diagnostics, zero warnings/errors under --no-fatal-infos); full Flutter tests 281/281 PASS.
- WP1 storage regression: 14 plugin-mock tests for AppSettingsStore and KnownCoolerStore are validated (seven normal-path plus seven test-only failure-injection cases) by Validation Only #217. Production persistence keys/defaults/schema unchanged. Real Android secure-storage behavior remains unverified.
- WP2/WP3: ordered bootstrap, App root and Settings presentation remain separated. P1 frame decoding, pure command classification and per-item FIFO ACK waiters remain separate pure modules. Dashboard remains the sole BLE/GATT/P1/session/telemetry/command authority.
- WP5 Batch 1: lib/dashboard_shared_components.dart owns reusable Dashboard Card and section heading presentation. Twelve Card and seven heading usages moved from Dashboard state to Control/Temperature presentation parts. Widget contract test verifies established geometry, semantic colors, border/shadow and typography.
- WP5 Batch 2: lib/dashboard_control_components.dart owns the state-bound presentation extension for _switchRow, _jexToggle and _smoothList. Control/Temperature callsites use it; widget and Firmware QC source-contract tests were updated to inspect the moved helpers. No device/session/command/protocol owner moved.
- Still open: full Dashboard/main.dart ownership/content audit and remaining large-module review; remaining WP4 route-token audit; WP5 Home/Control/Adaptive/LED/Temperature refinement and screenshot/design review; WP6 Connection/Settings/dialogs; WP7 Usage Statistics; WP8 Floating Monitor Flutter/native split; WP9 screenshots/goldens/integration/Android/OEM evidence; WP10 final register/diff/governance closure.
- Evidence boundary: local Flutter/Dart/Gradle/ADB unavailable. Android/Kotlin build, actual screenshots/OEM/device behavior, SQLite v1→v2 runtime fixture and 1h/6h/24h performance profile NOT RUN. Whole-App visual outcome VISUAL NOT VERIFIED. Build #167 remains latest published package on older immutable source 0dd96228d33b08c66e736ae91a8a6c3e5c3ddb81; current main is un-packaged. No Build App/APK/sign/release or Firmware/BIN/OTA/Firebase production/device operation occurred.
---

## Prepared grouped execution plan — Diskusi only — 2026-11-25

**Disposition: READY FOR OWNER SCHEDULING / NOT IMPLEMENTED / NOT AUTHORIZED.** The owner asked for discretionary action in Diskusi. This section turns the verified gaps into bounded work packages; it does not authorize source changes, test execution, App Build, Firmware, Firebase, OTA, flashing or device work.

### WP0 — Capture a reproducible Build #167 baseline

- Do not rebuild #167 just to obtain screenshots. Use the existing installed Build #167 APK as the comparison baseline where available.
- Capture actual Android screenshots and record device model, Android version, logical dp size, density/DPI, orientation, text scale, locale, theme, reduced-motion preference, connected/disconnected/error state and exact installed App/build provenance where known.
- Cover Home and all major App surfaces: Voltage/Control/Adaptive/LED/Temperature; Bluetooth Connection; Settings/subpages; Usage Statistics; dialogs/sheets; Firmware Update presentation; and the native Floating Monitor separately.
- If exact installed source provenance or a matrix dimension is unavailable, preserve that limitation in the review record. Do not mark whole-App VISUAL PASS from the existing single Home / EN / Light / disconnected screenshot.

### WP1 — Test foundation and motion/Home correction

**Likely touchpoints:** `lib/main.dart`, `lib/jex_animated_glyph.dart`, `test/widget_test.dart`, with canonical references in `DESIGN_NOTES.md`.

- Establish a shared JE motion contract using existing Flutter APIs; no animation package is justified.
- Explicitly read platform reduced-motion preference through the current Flutter API and stop/replace nonessential repeating loops with stable visuals. Do not rely on shortening an infinite controller duration and do not globally override controller behavior used by scroll/physics.
- **COMPLETED sub-item (2026-11-26):** the 12 `JexAnimatedIcon.glyph` production call sites now use the existing stateless `JexAnimatedGlyph`; the obsolete stateful glyph constructor/branch was removed and a widget-render regression was added. Validation Only #58 passed formatter, analyzer and 213/213 Flutter tests. See the CODE_FULL increment above and `DESIGN_NOTES.md`. No performance claim is made without a device profile.
- **COMPLETED sub-item (2026-11-26, source commit `94cddc93ebee26b3edc35f4ae5e567b886a3ffe5`; formatter-only follow-up `2fab1f1313d22152fdafbc78131b07c3deae7fb7`):** the LED preview now keeps its left/right arrows outside the per-frame `AnimatedBuilder` and passes the invariant mode label through `AnimatedBuilder.child`. The phase-driven builder continues to calculate the LED levels/colours from the anchored `Stopwatch` clock. A widget regression checks stable mode-label/arrow widget identity across a 120-ms tick and that a mode-name update is reflected. Validation Only #63 / run `45688790870` / job `139468394666` completed SUCCESS on source `94cddc…`; formatter initially changed only `lib/main.dart` and `test/widget_test.dart`, then the post-format check was clean (19 files / 0 changed), analyzer succeeded and the full Flutter suite passed **216/216**. The hosted run's `head_sha` is `94cddc…`; its formatter-only commit is `2fab1f1…`, and the current source tree includes that formatting follow-up. This is structural regression/CI evidence, not a measured FPS, jank or memory improvement.
- **COMPLETED in CODE_FULL WP1 (2026-11-26):** connected Battery/Hotside/Voltage indicators now avoid autonomous idle loops while retaining their existing measured-level and warning transitions; thresholds and telemetry values are unchanged.
- Keep Fan rotation/coast bound to confirmed state and Voltage/PWM; keep LED preview synchronized to the Firmware phase; preserve Peltier gating. **LED subtree isolation is now completed**: static arrows sit outside the ticker-driven `AnimatedBuilder`, while the static mode label is passed through `AnimatedBuilder.child`; only phase-driven LED columns/paint are rebuilt. Preserve the existing `Stopwatch` phase clock/anchor and `ledSyncRevision` re-anchor contract.
- **COMPLETED in CODE_FULL WP1 (2026-11-26):** disconnected Home Notification is neutral/informational and the submenu lock panel exposes Connect through the existing Bluetooth sheet/controller; no new BLE owner or P1 bypass was added.
- **COMPLETED source/test/hosted validation (2026-11-26):** numeric LED phase wraparound and `ledSyncRevision` re-anchor/reduced-motion clock-preservation regressions passed Validation Only #67 (219/219 tests, analyzer and formatter gates PASS). Existing reduced-motion on/off, controller disposal, Fan OFF coast and 360-dp/45-dp/asset/theme/language contracts remain in force. Android visual/device acceptance remains separately unverified.

### WP2 — Controls, Connection and Settings coherence

**Likely touchpoints:** `lib/main.dart`, `lib/floating_monitor.dart`, `lib/app_settings.dart`, existing connection/localization/widget tests.

- Apply the shared visual/motion rules to Voltage, Control, Adaptive, LED and Temperature; use one restrained keyed tab transition while preserving selection, scroll state and stable control ownership.
- Normalize pressed, focused, pending, acknowledged, telemetry-confirmed, disabled, locked and error states. A command ACK must never paint a physical output as confirmed before authoritative telemetry.
- Clarify Bluetooth permission, adapter, scan, discovery, connect, P1 sync-ready and failure states; animate only genuine transitions.
- Preserve passive Auto Connect behavior, serialized scan ownership, stale-attempt invalidation, saved device identity, settings keys/defaults, EN/ID and 360-dp canvas/DPI behavior.
- Keep existing compact Connection controls at their recorded 40–42 dp legacy dimensions; do not shrink them. Newly introduced/materially changed controls should aim for 48 × 48 dp.
- **Exit criteria:** state-matrix/widget tests for disconnected/scanning/connecting/syncing/ready/failure, pending-vs-ACK-vs-telemetry, all five tabs and lifecycle; no new BLE owner; EN/ID, Light/Dark and fixed-canvas regression tests remain green.

### WP3 — Screenshot/golden and App-flow automation

**Likely touchpoints:** new `integration_test/` and golden test assets under `test/`, with no new third-party package presumed.

- Add stable golden coverage for selected Flutter components/screens after their layout contracts are settled. Freeze or disable animation and inject deterministic telemetry; avoid brittle full-screen goldens for volatile regions.
- Add `integration_test` flows for App navigation, Settings persistence, local Usage Statistics flows and other paths that can be tested without real hardware. Use controlled fakes at an existing injection boundary; do not refactor BLE ownership solely to make a test harness easy.
- Keep real BLE/P1, Android permission dialogs, native notification/overlay and physical cooler behavior as emulator/physical-device acceptance where widget/integration tests cannot prove the platform behavior.
- Consider Patrol only if a concrete native system-UI test is needed. Do not add it pre-emptively.
- **Exit criteria:** repeatable tests on the selected emulator profile, deterministic screenshots, documented test source SHA and separate actual Android visual evidence. Golden pass is not a physical-device visual pass.

### WP4 — Usage Statistics and native Floating Monitor performance

**Likely touchpoints:** `lib/usage_statistics.dart`, `test/usage_statistics_test.dart`, `android/app/src/main/kotlin/com/horizontalzzz/jexfyz/FloatingMonitorService.kt`, `MainActivity.kt` and separate native/device evidence.

- First profile current Usage Statistics at representative 1h/6h/24h session sizes. Record summary-flush CPU time, UI/raster frame time, peak memory, SQLite size, query duration and dropped/rejected writes.
- Only if measured cost warrants it, consider incremental aggregates/windowed snapshot loads/batching; preserve schema v2, v1→v2 migration, 30-day retention, raw 1-Hz samples, timestamp weighting, session boundaries, HOT-only P1 freshness, explicit null gaps, gap-safe decimation and bounded 64 + 8 + 1 writer capacity.
- Treat Floating Monitor as native Canvas/WindowManager, not Flutter route UI. Measure draw/drag/resize/attach/detach and OEM behavior on real Android devices; do not move BLE/GATT into the service.
- **Exit criteria:** profile report before/after for any optimization; no change to stored data semantics or telemetry owner; physical Android evidence for native overlay behavior. Do not claim native JUnit coverage unless tests actually execute (Build #167's Android App JUnit task was NO-SOURCE).

### Read-only Floating Monitor source audit — 2026-11-26 (Diskusi)

- **Current source identity:** main HEAD `22b02bc3c5dab2e3ed53efa47cf6bcb77a1ed690`. Reviewed blobs: `lib/floating_monitor.dart` `176a21242602eb0db44420d2a9324eebe05e95b5`; `MainActivity.kt` `cab1cabf10b57a0f5d547fccf85b76b067503c0e`; `FloatingMonitorService.kt` `8e66da2525b5cc75ef8780c2d480607328492df6`; `test/floating_monitor_layout_contract_test.dart` `4784fb775388f226d19fd4acb02beea9f7074d03`.
- **Ownership confirmed by static source:** DashboardScreen constructs FloatingTelemetry from Flutter session state and publishes it through FloatingBridge. MainActivity owns the `je_x_fyz/floating` MethodChannel host route. FloatingMonitorService owns only foreground-service and WindowManager/Canvas overlay behavior; no BLE/GATT client exists there. Flutter configuration is persisted under FlutterSecureStorage key `jexfyz_floating_v1`; native drag position, size and orientation are stored separately in SharedPreferences `jexfyz_floating_native_v1`.
- **Lifecycle reliability risk — source-derived, not runtime reproduced:** FloatingMonitorService returns `START_NOT_STICKY`. The three-second runtime health timer is owned by FloatingSettingsPage and is canceled when that page is disposed or the App leaves the resumed lifecycle state. Dashboard's `_floatingStartAttemptedForSession` prevents another start attempt after the first attempt; it is reset on App resume and BLE disconnect, not on an independently observed service death. While the same BLE session remains active, the telemetry publisher forwards `updateFloatingData`; the native data path does not start a missing service. Consequently an unexpected service termination while the Dashboard remains active and Floating Settings is not mounted may leave the overlay absent until a later resume/session reset or Settings re-entry. Treat this as a **HYPOTHESIS / reliability gap to decide**, not a confirmed device bug.
- **Test coverage gap — static inventory:** current tree contains 12 Dart test files. They cover config normalization and schema-v1 metric migration, state presentation, selected source/layout contracts, and post-start telemetry replay. No direct mocked MethodChannel test for FloatingBridge or direct FlutterSecureStorage round-trip/failure test for FloatingStore was found. Existing source-contract checks do not prove permission behavior, WindowManager attachment or service restart behavior.
- **Validation boundary:** this was a Diskusi-only STATIC SOURCE CHECK. No source/test/config/workflow edit, test, formatter, analyzer, Android build, Actions, release or physical-device validation was performed. App/OEM runtime behavior remains UNVERIFIED. This entry does not close a WP0 disposition or authorize WP8 implementation.
- **Decision needed before any handoff:** decide whether same-session automatic overlay recovery is a required product contract. If yes, specify the one health-monitor owner, retry/backoff and user-visible failure behavior, plus channel/storage tests and Android service-kill/reattach acceptance before separately authorizing Eksekusi Code.

### WP5 — Toolchain/dependency migration (separate batch)

- Handle Flutter/Dart/Material UI, AGP/Gradle/Kotlin, Firebase/App Check, SQLite and packages as one explicit compatibility matrix but in small independently validated steps.
- Restore a checked-in Gradle Wrapper with a verified distribution URL and checksum before relying on the wrapper as project infrastructure; reconcile this with the current Build App workflow, which has its own wrapper/setup behavior.
- Re-resolve current stable versions with Context7 and official release notes immediately before implementation. Do not reuse a version list as timeless truth.
- Move `sqflite` and its platform companions together with migration/retention fixtures. Keep the `flutter_blue_plus` update gated on confirmed commercial-license entitlement. Do not update already-current packages without a demonstrated reason.
- Keep Android `versionName "Telegram @horizontalzzz"`, application identity, target/min SDK and signing/release gates unchanged unless separately approved.
- **Exit criteria:** dependency lock stable, format/analyze/tests pass, v1→v2 and existing-install data tests pass, Build App workflow is separately proven by the authorized Build App workspace. No OTA/Firmware changes.

### WP6 — CI and repository governance (separate owner decision)

- Exercise the read-only PR validation workflow using a normal owner-approved PR before considering required status checks or a reviewed-PR-only workflow.
- Decide separately whether the project should move away from its current direct-main workflow. No branch protection/ruleset or merge-policy change is implied here.
- Only after PR validation is observed, consider controlled Dependabot for pub/Gradle/GitHub Actions with human review and no auto-merge.
- Treat the current Build App job-wide `contents: write` ceiling as a separate security-hardening item. A split read-only build/sign stage plus minimal write-enabled publish stage needs an explicit design and a separately authorized regression/build proof.

### WP7 — Separate security architecture tracks; not UI scope

- **BLE App identity:** design trusted enrollment, per-install keys, challenge-response, key rotation/revocation, ownership transfer and recovery across App/Firmware/backend. `SYNC_READY` plus Just Works bonding is not official-App identity. Requires separate explicit authorization and cross-component verification.
- **OTA server identity:** design certificate/CA identity validation, time/bootstrap assumptions and failure/recovery behavior around the current `setInsecure()` trade-off. Keep existing allowlist, redirect/status/size/image checks, safe-output sequence and recovery semantics. OTA stays protected/frozen until a demonstrated defect and separate owner authorization.
- Never fold either track into UI/motion, generic dependency upgrades or an App Build task.

### Cross-package release gates

- Keep formatter, analyzer and full Flutter tests separate from visual acceptance; Validation Only #56's 212/212 PASS is a historical source-SHA-specific result, not a claim for new changes.
- Use exact evidence labels: STATIC SOURCE CHECK, TESTED, VERIFIED CI, SCREENSHOT REVIEWED, DEVICE VERIFIED, VISUAL NOT VERIFIED.
- No Build App run or Release unless the owner separately authorizes `Eksekusi Build App!` after scoped source work and required checks. Build #167 remains the latest published package at this checkpoint.
- No source implementation or test/build/device operation is authorized by this plan. Implementation is deferred until the owner chooses the grouped execution batch and opens the separate `Eksekusi Code!` workspace.

---

## HISTORICAL / SUPERSEDED — pre-Build #167 packaging audit (2026-11-19)


This assessment reflects the Home cooler-artwork enlargement completed after the Build #166 package. It is a source/test improvement on main, not an APK release.

## Current package and validated source

- **Latest published package:** Build #166 / run `44505634022` / job `135496368532` / Issue #43 / immutable source `2ca2235a8e238bb9ca58c11ec878bbfc3f6d25fe`, terminal SUCCESS. Release ID `403010611` / tag `jexfyz-latest`; tag, Release, APK and corresponding source ZIP all match that SHA. Exactly one APK and one source ZIP; fresh downloads, checksums, ZIP integrity, V1/V2/V3 signature and pinned signer passed.
- **New Home sizing source:** `lib/main.dart` increases the cooler column from flex 13 to flex 14 and applies a uniform `Transform.scale(scale: 1.08)` anchored at `Alignment.centerRight`. The image still uses `BoxFit.contain`, original asset `assets/jexfyzcooler.png`, computed `imageHeight`, and the same 360-dp master canvas. Seven metric rows remain 45 dp; Home header, NOTIFY slot, tabs, themes, localization and BLE/telemetry state are unchanged.
- **Regression test:** `test/widget_test.dart` now checks the image path/height, flex 14, scale 1.08, centered-right alignment, `BoxFit.contain`, rejects `BoxFit.cover`, and retains the seven-row 45-dp invariant.
- **Design contract:** `DESIGN_NOTES.md` records the owner screenshot correction, preserved transparency/aspect-ratio contract, protected Home structure, and required visual acceptance matrix.

## Latest hosted Validation Only evidence

- **Validation Only #48:** run `44508252306` / job `135505409417`, source SHA `53852b57fc6cb542a88f16d8863cc12a93c3ac80`, terminal SUCCESS.
- Flutter 3.47.2 / Dart 3.13.2.
- Locked dependencies PASS.
- Read-only Dart formatter PASS; 18 files checked, 0 changes. Formatter apply and formatter commit SKIPPED.
- Analyzer PASS with 107 info-level diagnostics, zero warnings and zero errors.
- Flutter tests **205/205 PASS**, including the new Home cooler sizing regression contract and the existing seven-row height invariant.
- This establishes hosted Flutter source/test validation for the new sizing change. It is **not** an Android APK build, signing/release check, actual device screenshot or OEM visual acceptance.

## Relevant source and current main state

- Main HEAD at Validation Only #48 checkout: `53852b57fc6cb542a88f16d8863cc12a93c3ac80`; recursive tree 140 entries / 94 blobs / 46 trees / `truncated=false`.
- Live `lib/main.dart` blob: `801341d383fd57c68acba1b466da733ea22e335a`.
- Live `test/widget_test.dart` blob: `12bf6f20356796f158dfab9c72092579bace8f2f`.
- Live `DESIGN_NOTES.md` blob: `89a267cb225cebe897a403afcdce21b87cb9ac64`.
- New cooler photo remains `assets/jexfyzcooler.png`, blob `827289e130eda890d853f347b8c6aef4e90c5fee`, registered in `pubspec.yaml`. Actual PNG pixel/alpha inspection and full screenshot acceptance remain **VISUAL NOT VERIFIED**.

## Readiness and next authorization

- **SOURCE / HOSTED VALIDATION: PASS.** No analyzer/test/formatter gate remains open for the current sizing patch.
- **LATEST APK STILL BUILD #166:** Build #166's immutable source `2ca2235a8e238bb9ca58c11ec878bbfc3f6d25fe` predates the Home flex/scale change, so the published APK does not yet contain the larger cooler presentation.
- **APP BUILD AUTHORIZATION: NOT GRANTED BY THIS EKSEKUSI FULL interaction.** Do not trigger a build from this mode. A fresh explicit `Eksekusi Build App!` command is required before one new guarded package/release attempt. Then repeat the live pre-trigger checks, use a fresh owner-authored issue with the exact existing title/token, and do not reuse Issue #43.
- **Visual outcome remains VISUAL NOT VERIFIED** until actual post-change Android screenshots are inspected at 350-dp/420-dp, English/Indonesian, Light/Dark, portrait and constrained-height states. Check full silhouette/no crop, balance against the metric column, label clearance, NOTIFY gap and safe margins. A passing test suite is not a visual pass.
- No Firmware/BIN, Firebase, OTA, flashing, physical BLE/RF, thermal/electrical or device operation was performed or authorized.

### WP0 — `APP_PREBUILD_AUDIT.md` — UPGRADE / REVIEWED (2026-11-26)

- **Reviewed blob:** `602d1455647f64daa92aa64acd52af5647efe8a5`. The active owner-approved WP0–WP10 package, protected exclusions, proposed target architecture/data flow, Quiet Luxury / Precision Instrument design direction, all screen contracts, motion rules, dependency order, acceptance/stop gates, native Floating Monitor recovery proposal, Build #167 boundary, and historical Diskusi/second-opinion planning sections were inspected.
- **Current-state correction:** the opening status had a stale 63/96 count and directed the next review to `APP_BUILD_REPORT.md`. The live register now records 67/96 after the ledger and App behavior reference were reviewed. This audit document is the current path being closed; the next sorted pending file is the first immutable archive.
- **Implementation status:** WP0 remains incomplete; seven formatter-touched Dart/test files still need whole-file reviews, and `main.dart` remains the primary architectural concentration. WP2–WP10 are not marked complete merely because a plan exists. The existing staged sequence and safety gates remain authoritative.
- **Design/evidence decision:** keep the existing assets/font/palette/Home composition and 360-dp contracts protected absent evidence and explicit design review. Actual screenshots and Android/OEM/native evidence are still required; `VISUAL NOT VERIFIED` remains the correct whole-App status. Profiling is required before Usage Statistics/native overlay optimization.
- **Disposition:** `UPGRADE / REVIEWED`; this file's active count/checkpoint text is reconciled below. No source, tests, workflows, Firmware, OTA, Firebase, signing, assets or release artifacts were modified.


### Latest CODE_FULL implementation checkpoint — passive BLE rediscovery + AppSecurity extraction — 2026-11-26

- **WP1 passive rediscovery correction:** `_startDisconnectRediscovery()` consumes the asynchronous `_connect(result.device)` failure path and logs the failure. Manual connection flow, scan-generation fences, GATT ownership, P1 and command semantics are unchanged. Regression passed Validation Only #85 (226/226).
- **WP2 App security adapter:** `lib/app_security.dart` owns the existing `je_x_fyz/security` channel and fail-closed official-build decision. Android accepts only Boolean true; false/null/channel errors deny; non-Android behavior remains unchanged. `main.dart` calls the adapter; the Tamper contact action retains its existing method. Kotlin certificate/signing implementation was untouched.
- **Validation Only #86:** 220 passed / 10 failed because ten widget source-contract tests used the removed channel declaration as the painter end sentinel. The painter remained. #87 updates those boundaries to the actual following `TamperApp` class; all 230 tests pass.
- **Validation Only #87:** run `45865736407` / job `140067960188`, tested SHA `59fb624120b01ba505d23691df0928e55eefed3b`, terminal SUCCESS: locked deps, formatter/post-format, analyzer (106 info-level) and **230/230 Flutter tests** PASS. Formatter-only follow-up is `16b9f78f384011ca59def5e0ac32bb6bc33e4178`.
- **Not complete:** full `main.dart` audit/state extraction and screen redesign remain open. No Android/Kotlin build, screenshot/OEM/device, SQLite upgrade fixture or performance soak was run.


## CODE_FULL implementation checkpoint — App bootstrap + Settings presentation extraction — 2026-11-27

- **Current main source checkpoint:** `4c5feb51c8777b0576d0ac11f3fafb921db91b38`; root tree `a7474fc394c6b070de0195e82b53127a63e0bf38`; 150 entries / 104 blobs / 46 trees; `truncated=false`. The live file register is being reconciled to all 104 blobs.
- **WP2 bootstrap:** new `lib/app_bootstrap.dart` (105 lines) takes ordered startup from `main.dart`: verify official installation, load local App/KnownCooler/Floating preferences, initialize Firebase best-effort, attempt App Check after Firebase, set portrait orientation and launch the existing tamper/official root. Five regression tests cover gate, sequence and failures. Android verifier/signing implementation was untouched.
- **WP2 Settings:** `lib/settings_pages.dart` (762 lines) is a Dart part of `floating_monitor.dart` and now owns Settings root/subpages, Lock Voltage presentation and About. About 755 lines moved. FloatingConfig/secure storage, MethodChannel bridge, permission lifecycle, native service, native renderer and telemetry projection remain in the original library; BLE/GATT was not moved.
- **Dashboard boundary:** `lib/main.dart` is now 6,682 lines; Dashboard remains the single BLE/GATT/P1 owner. App composition/root and session extraction remain open WP2/WP3 work; no wire protocol or runtime session behavior changed in these extractions.
- **Validation Only intermediate outcomes:** #112/#113 failed only the formatter gate while analyzer and 239/239 Flutter tests passed; #114 was cancelled when main advanced. #115 failed formatter and one stale Lock Voltage source assertion (238/239); its test now reads the extracted module. #116 passed locked dependencies, analyzer and 239/239 tests but formatter still failed on bootstrap test formatting/whitespace. #117 was superseded. Run #118 / job `140245350553` checks exact source SHA `4c5feb51c8777b0576d0ac11f3fafb921db91b38`; terminal result pending.
- **Evidence boundaries:** local Flutter/Dart/Gradle/ADB unavailable; Android/Kotlin compile not run; actual Android screenshots, OEM/device behavior, SQLite v1→v2 fixture, and 1h/6h/24h performance profile remain NOT RUN. Whole-App visual status remains VISUAL NOT VERIFIED. No Build App, APK, signing, Release, Firmware/BIN, Firebase production, OTA, flashing or device operation.
