# JE X FYZ — Handover

> **Current disposition:** The signed-release task `JE-APP-REPAIR-TO-RELEASE-001` is COMPLETED and its active slot is `BUILD_APP_TASK = NONE`; issue #61/run `47885089634` verified the existing Release and both downloaded assets. Owner has reprioritized Firmware: active Code Work Package `JE-FW-PELTIER-SOFTSTART-EMI-MITIGATION-001`, READY_FOR_EXECUTION_COMMAND, with problem `JE-PROBLEM-FIRMWARE-PELTIER-SOFTSTART-GHOST-TOUCH-001`. The App icon task is deferred, not cancelled.

## Current checkpoint

| Topic | Current record |
|---|---|
| Owner decision | DEC-BRAIN-024 plus owner clarification (2026-12-07): after Code Full handoff, Build App receives Code Full-equivalent self-repair across the fixed App-delivery domain `APP_REPAIR_DOMAIN_V2`, including its own build/validation workflow, tests, Android config and evidenced dependency/toolchain causes. Exact-SHA validation, fresh owner issue, release/security guards and protected exclusions remain mandatory. |
| Active Code task | `JE-FW-PELTIER-SOFTSTART-EMI-MITIGATION-001` — READY_FOR_EXECUTION_COMMAND. Create V7.3 with a ~12 s bounded Peltier average-duty ramp, max +1 duty count per 47 ms and no catch-up after loop stalls. Add a host C++ test of actual extracted helpers, update Flutter Firmware source contracts, trigger read-only validation on `firmware/**`, and update source reference docs. Code Full does not ArduinoDroid-flash, build/publish BIN, OTA or operate hardware. Exact paths/invariants are in `brain/operations/CHAT_TRANSFER.md`. |
| Build App task | Active slot: `NONE`. Historical task `JE-APP-REPAIR-TO-RELEASE-001` — COMPLETED. Owner issue #61 / signed workflow run `47885089634`; preflight/build/publish jobs `146859907094`, `146860137112`, `146866947071` all SUCCESS. Existing `jexfyz-latest` and downloaded APK/source ZIP were verified. Do not reuse issues #55–#61. No App Build task is linked to the Firmware-only work. |
| Normal release path | Existing `.github/workflows/jexfyz-app-build-trigger.yml` → official signer checks → APK + corresponding source ZIP → existing GitHub Release/tag `jexfyz-latest` → download and byte verification. Debug APK is not a mandatory stage. |
| Repair policy | For the DEC-BRAIN-024 signed-release task only, Build App will use `WRITE_SCOPE=APP_REPAIR_DOMAIN_V2`: a fixed, independently enforced domain covering App code/tests, Android/native build, evidence-backed dependencies/toolchain, signed Build App + Source Validation workflows, repository scripts/tests, Build App docs and limited task metadata. Each fix needs real failed-step evidence, task marker, monotonic count, full domain-diff validation, exact-SHA Source Validation SUCCESS and a fresh owner-authored issue. Continue to verified Release/assets or genuine protected/external blocker; no blind retries. `WRITE_SCOPE=NONE` and historical task scopes remain unchanged. |
| New Firmware problem | `JE-PROBLEM-FIRMWARE-PELTIER-SOFTSTART-GHOST-TOUCH-001` — READY_FOR_REPAIR. Owner reports ghost touch during Peltier soft-start. V7.2 source proves 20 kHz / 8-bit, 5 s elapsed-duty ramp and no VBUS/current sensor; coupling/root cause is not confirmed. Proposed firmware mitigation only slows average duty slew. |
| Prior Code successor | `JE-DEBUG-STATUS-ROW-CONTRACT-TEST-001` is superseded by `JE-APP-FULL-REBUILD-001`; commit `6be9fe91740f928c31bcfbe2e5fbe38e990222f2` and Documentation Validation `47776747807 / 146485721618` remain immutable evidence. |
| Prior Build task | `JE-DEBUG-APK-LATEST-003` remains terminal BLOCKED. Run `47701429020` / job `146246137307` failed step 3 due malformed status row; steps 4–17 skipped, zero artifacts. Issue #54 is consumed; issues #52/#53 also consumed. Never retry/reuse. |
| Source baseline evidence | Signed Release's validated implementation baseline `74e4c10dbb160de6817e6ba8e4fe81b6dab5eb97`; Docs run/job `47883997402 / 146856011736`, Source run/job `47883997632 / 146856036977`, both SUCCESS on that exact SHA (Flutter 3.47.2 / Dart 3.13.2, formatter 63/0 changed, analyzer 158 info / 0 warnings/errors, tests 368/368). App code/test paths are unchanged through live main `1e382be01dbbd7b928bf124b49bf13932b46481e`. The new icon Code WP is NOT YET VALIDATED. |
| Product blockers | BLE App identity authorization is NOT IMPLEMENTED; OTA certificate verification/Secure Boot/eFuse/anti-rollback remain unresolved/unverified. Whole-App/OEM/native overlay visual evidence remains VISUAL NOT VERIFIED. Actual BLE/cooler, Firmware and physical bench remain WAITING_OWNER. |
| Exclusions | No dependencies/lockfile, app identity, approved assets/binaries, Firebase config/secrets, signing material, BLE/P1 security/protocol, OTA, Firmware, physical, Play Store/Firebase/AAB or workflow permission escalation changes. Existing signer and release path are preserved. |

## Latest Diskusi revalidation — 2026-12-07

- The active Code Full package was rechecked against live `main`: recursive tree is complete (`truncated=false`, 350 entries), all 80 unique implementation paths in the task exist, and the package remains `READY_FOR_EXECUTION_COMMAND`.
- Active delivery problem `JE-PROBLEM-APP-DELIVERY-SOURCE-VALIDATION-TRIGGER-001` remains `READY_FOR_REPAIR` under that package. The separate Debug-only status-row problem remains outside this signed Release handoff and is not declared resolved.
- No new package or Build App task is required. Continue with `JE-APP-FULL-REBUILD-001` in the existing Code Full conversation; create the linked Build App task only after both exact-SHA validations succeed.

## Latest Build App failure and owner-authorized repair-domain expansion — 2026-12-07

- Run 47823795149 / preflight job 146644760930 / step 3 failed on consumed issue #55 because the Release workflow's backtick regex variable is over-escaped. Build and publish jobs were skipped; no signing or APK/artifact/release mutation occurred.
- Issue #55 is consumed. The existing Build App task remains paused; its previous App-only WRITE_SCOPE is retained until checker/workflow V2 enforcement and same-SHA validation complete. Repair count remains 0, retry NO and failure NONE.
- Owner now authorizes Code Full-equivalent self-repair for Build App within fixed `APP_REPAIR_DOMAIN_V2`, including signed workflow self-repair and evidenced App build/tooling causes. This is an authorization design, not yet operational access; the current checker/workflow do not enforce V2 until the active Code WP passes CI.
- Active problem `JE-PROBLEM-BUILD-APP-REPAIR-DOMAIN-TOO-NARROW-001` records the former narrow permission; parser defect stays separately tracked in `JE-PROBLEM-APP-SIGNED-RELEASE-BACKTICK-ESCAPE-001`.
- Expanded Code WP `JE-APP-BUILD-PREFLIGHT-BACKTICK-ESCAPE-001` authorizes only its nine exact MODIFY paths in the active checkpoint. It implements and tests identical domain semantics in `scripts/check_task_slots.py` and the signed workflow, while preserving all owner/source-validation/least-privilege/signing/release gates.
- After Documentation Validation and Source Validation reach terminal SUCCESS on the same final SHA, Code Full updates the existing Build App task (no duplicate): refresh SHA/tree/run/job provenance and REPAIR_BASE_SHA; migrate WRITE_SCOPE to `APP_REPAIR_DOMAIN_V2`; retain repair count 0, retry NO and failure NONE. Only Build App chat may create the fresh trigger issue. Never reuse #55 or #52/#53/#54.

## Immediate next action

Start the existing dedicated JE `Eksekusi Code Full!` conversation using the full starter in `brain/operations/CHAT_TRANSFER_PROMPTS.md`. Consume the expanded READY package `JE-APP-BUILD-PREFLIGHT-BACKTICK-ESCAPE-001`. Implement parser fix plus checker/workflow V2 contract, run repository tests, and reach same-SHA Documentation + Source Validation SUCCESS; then migrate the existing Build App task and hand off to Build App.

## Historical records

- The former Parent package `BRAIN-JE-FULL-APP-REBUILD-001` is superseded for future JE execution by DEC-BRAIN-024. Parent Eksekusi remains its own separate counter/chat and is no longer the future JE App implementation/build route.
- Preserve Parent takeover DEC-BRAIN-023 / BRAIN-JE-LOGOS-CLEAR-001 history and consumed JE issues/tasks as immutable evidence.
- LOGOS S10 remains read-only and is not part of this JE work order.


## Documentation Validation regression — completed Build App slot — 2026-12-08

- Run `47892685701` / job `146886893449` failed three live-state tests after a completed Release task was represented as `COMPLETED` in the active `BUILD_APP_TASK` row.
- The checker already supports `BUILD_APP_TASK = NONE` with exactly one explicit `### BUILD_APP_TASK — NONE` checkpoint placeholder. Diskusi has set the slot to NONE and retained the finished Release task packet as COMPLETED history.
- New problem record: `JE-PROBLEM-BUILD-APP-TASK-COMPLETION-SLOT-001`.
- The stale `test_live_signed_release_status_row_is_accepted_by_the_signed_workflow_parser` currently parses the live row unconditionally and expects the old task ID. The current Code WP allows MODIFY to `tests/repository/test_je_app_workflow_contract.py` to branch on a canonical NONE slot while its existing fixture tests continue to prove READY/IN_PROGRESS parser acceptance and malformed/NONE trigger rejection.
- No checker, parser, workflow, security or build gate change is authorized by this correction. The regression remains OPEN until Code Full's exact-SHA Documentation + Source Validation succeeds.

## Latest Diskusi handover — Home status icon quality — 2026-12-08

- Owner supplied a screenshot from the newly installed JE X FYZ App and reported a small defect in the Voltage icon, asking for all Home icons to be checked for errors and unsmooth motion.
- Source inspection at JE main `1e382be01dbbd7b928bf124b49bf13932b46481e` found Home metric glyphs render at 26 logical pixels inside 38 logical-pixel containers. The Voltage painter stacks a shifted shadow, translucent fill, white outline, accent outline, clipped inner core, glow and animated edge pulses; this makes small-size overdraw a plausible cause, not a confirmed runtime diagnosis.
- The owner-visible Home audit covers Bluetooth, Settings, Battery, Hotside, Voltage (5V/9V/12V accents), Adaptive, Peltier, Fan and Fan Speed. No issue is presumed in the other icons until the audit/goldens establish it.
- Problem record `JE-PROBLEM-HOME-STATUS-ICONS-VOLTAGE-RENDERING-001` and index row are committed; status READY_FOR_REPAIR, root cause HYPOTHESIS.
- Code Work Package `JE-APP-HOME-ICON-QUALITY-001` is READY_FOR_EXECUTION_COMMAND. Allowed paths: MODIFY `app/lib/jex_animated_icon.dart`; conditionally MODIFY `app/lib/jex_animated_glyph.dart` and `app/lib/dashboard_home_tab.dart` for confirmed presentation issues only; ADD `app/test/jex_animated_icon_test.dart` and dark/light Home icon golden files. Acceptance includes real compact-size goldens, known/unknown and on/off state rendering, reduced motion/disconnect policy, phase-continuous transitions, no clipping and same-exact-SHA Documentation + Flutter Source Validation SUCCESS.
- Protected: no dashboard BLE/GATT/P1/session/ACK/telemetry state owner, persisted schemas, Firmware, OTA/security, dependencies, app identity/version, signing or release workflow changes. No device or physical actions.
- The signed Build App task is already COMPLETED under issue #61/run `47885089634`. The new icon refinement has not yet been implemented or built.
- Immediate next action: consume `JE-APP-HOME-ICON-QUALITY-001` in the existing dedicated Eksekusi Code Full conversation. After exact-SHA Docs + Source closeout, prepare a new linked Build App task for the installed release update.

## Latest Diskusi handover — Firmware Peltier soft-start mitigation — 2026-12-08

- Owner requested Firmware-only mitigation after reporting phone ghost touch during Peltier soft-start. The matching problem record is `JE-PROBLEM-FIRMWARE-PELTIER-SOFTSTART-GHOST-TOUCH-001`, READY_FOR_REPAIR.
- Active Firmware source at intake: `firmware/sketches/JEXFYZ-V7.2/JEXFYZ-V7.2.ino`, source blob `842e2a3952739001b232a3d9e327c592ff9a6b5a`, `FW_VERSION="V7.2"`. PWM is 20 kHz / 8-bit. Soft-start is five seconds with elapsed-time-derived duty, so a delayed main-loop iteration can advance multiple counts. The source has no VBUS/current sensor or closed-loop current feedback.
- Code Work Package `JE-FW-PELTIER-SOFTSTART-EMI-MITIGATION-001` is READY_FOR_EXECUTION_COMMAND. It authorizes V7.3 source rename/version, a nominal 12-second average-duty ramp with a maximum single duty-count increment per 47 ms, a wrap-safe/no-catch-up helper, host C++ tests of the actual extracted helper code, Flutter Firmware source-contract updates, read-only Source Validation filter coverage for `firmware/**`, and the exact Firmware technical-reference updates listed in the active checkpoint.
- The proposed ramp profile is a mitigation of average load slew only. It does not reduce the 20 kHz switching-edge amplitude, provide measured current limiting, or guarantee ghost-touch elimination. Treat conducted/common-mode/radiated coupling as unresolved until physical tests are performed.
- Preserve Peltier OFF/NTC/Hotside/OTA priority, 200 ms selector deadtime, 1,000 ms guard, pause-at-zero only for an interrupted active ramp, fresh ramp after guard, completed-ramp full-duty continuity, Fan handoff and BLE/P1/NVS/OTA behavior. No new hardware/sensor, threshold, dependency, PWM frequency/resolution or protocol change.
- Exactly one active versioned .ino must exist after implementation: `firmware/sketches/JEXFYZ-V7.3/JEXFYZ-V7.3.ino`, matching the embedded `FW_VERSION="V7.3"`. V7.2 is removed from the active tree but retained in Git history.
- Validation Only is required to trigger on `firmware/**`. Code Full runs host Python/C++ and Flutter source contracts plus terminal exact-SHA Documentation + Source Validation SUCCESS. This does not compile the Arduino sketch.
- Owner separately compiles with ArduinoDroid / Arduino-ESP32 Core 3.3.7 and performs device A/B/oscilloscope/touch testing. No Arduino compilation, BIN, OTA, flash or physical test has been performed by Diskusi.
- No Build App task is required for this Firmware-only change. Active `BUILD_APP_TASK` remains `NONE`.
- Previously reported Home icon issue/task is retained as DEFERRED: `JE-PROBLEM-HOME-STATUS-ICONS-VOLTAGE-RENDERING-001` / `JE-APP-HOME-ICON-QUALITY-001`. No App code was changed.

