<!-- ACTIVE_CHECKPOINT_START -->

## Workflow alignment addendum — 2026-11-30

## Parent workflow adoption — 2026-11-30

- Adopted Parent policy revision: ecc80aa5c8d7c18644fb61c485de17e180ba7b86 (includes DEC-BRAIN-013/014).
- Current Child starters are prefix-free and begin with exact command tokens: `Diskusi!`, `Eksekusi Code Full!`, `Eksekusi Build App!`.
- Current task slots: `CODE_WORK_PACKAGE = NONE`; `BUILD_APP_TASK = NONE`. No task is prepared or dispatched by this governance adoption.
- Flutter is the Android/mobile companion-App default. JE's existing Flutter product, BLE/P1, firmware, localization, design, persisted-schema, OTA, security, release and hardware boundaries remain unchanged.
- This adoption is documentation/tooling only; the hardware/product hold remains PAUSED — WAITING_FOR_HARDWARE.

- Parent Brain architecture/transfer revision adopted: ecc80aa5c8d7c18644fb61c485de17e180ba7b86.
- Child Diskusi may directly update ordinary repository files and non-App/non-Firmware code. App and Firmware implementation source remain protected from Diskusi.
- For new implementation work, Eksekusi Code Full! consumes CODE_WORK_PACKAGE and owns approved Flutter App implementation plus ESP32-C3 Firmware .ino source. After successful exact-SHA closeout, Code Full creates the linked BUILD_APP_TASK. Eksekusi Build App! consumes only BUILD_APP_TASK for formatter/analyzer/tests/Android build/QC/artifact and minimum App-only repairs listed in its repair allowlist.
- The three transfer starters now point to REPOSITORY_LOAD_MANIFEST.md and recursively load role folders; source facts and hardware/product specifications remain in canonical subject files, not in the starters.
- This governance addendum does not alter the existing task slots, project hold, or prior execution evidence.


## Workflow validation closeout — 2026-11-30

- Governance/transfer implementation commit: ed865380e78161feae328e86b2c5e88665c3118f.
- Documentation Validation: SUCCESS — run 46430513079, job 141888712341, exact head SHA ed865380e78161feae328e86b2c5e88665c3118f; Python 3.12.3; 19/19 checker tests; 66 tracked Markdown files checked with no broken local links or heading fragments.
- The validation is documentation/navigation evidence only; it is not Flutter App validation, Firmware compilation or physical-device evidence.
- Code and App task slots remain NONE. The JE hardware/product hold remains PAUSED — WAITING_FOR_HARDWARE.


## Active checkpoint — WP-AGENT-1 — COMPLETED — 2026-11-29

### Owner authorization and scope

- Owner command: @Thinking Eksekusi Code! on 2026-11-29. Exactly one active Code WP was executed: WP-AGENT-1 — Codex Agent Tooling & Anti-AI-Slop Integration.
- The package was a narrow, owner-authorized repository tooling exception while JE Cooler hardware/product work remained PAUSED — WAITING_FOR_HARDWARE.
- Authorized paths: CODEX_AGENT_TOOLING.md, THIRD_PARTY_NOTICES.md; four canonical skill files and four .github/skills/ mirrors; SKILLS_INDEX.md, AGENTS.md, README.md, MEMORY_INDEX.md, .gitignore, PROJECT_STATE.md, HANDOVER.md, 00_WORK_STATUS.md, CHAT_TRANSFER.md and CHANGELOG.md. The implementation commit changed exactly these 20 files, with no deletions.
- No Build App task existed. No other Code WP has been selected or authorized.

### Completed implementation and commit

- Verified base main HEAD/tree: 282106ce5a494c7ff6ac56f64160d90882590a60 / 812bb83216d7115b857ead90ffb2c6d027594144.
- Implementation commit: f3ef00dc142ee4026b39cf9addec20e532ad9c44 — feat(agents): add JE Cooler Flutter QA skills and pinned tooling. Direct-main update used expected HEAD lease 282106ce5a494c7ff6ac56f64160d90882590a60.
- Diff: 20 scoped files; 878 total changed lines (696 additions, 182 deletions). Eight new skill files (four canonical plus four mirrors) and 12 existing documentation/status files. No extra file paths or deletions.
- Final implementation tree: 207 entries / 152 blobs / 55 tree nodes; truncated=false; 64 tracked Markdown files. Sixteen canonical .agents/skills workflows and 16 .github/skills mirrors were present; all 16 corresponding pairs had identical blob SHAs.
- All 20 changed paths were fetched at the exact implementation commit after push. Every returned blob SHA matched its committed tree SHA. The diff and readback path set matched the WP allowlist exactly.

### Validation evidence — exact implementation SHA

- Documentation Validation run #46243937088, job #141286714359, event push, exact head SHA f3ef00dc142ee4026b39cf9addec20e532ad9c44, terminal SUCCESS.
- Unit tests: 19/19 Markdown checker tests passed.
- Markdown audit: checked 64 tracked Markdown files; no broken local links or heading fragments found.
- The job's two validation steps and the job itself concluded SUCCESS. This is the applicable repository gate for this documentation/skill-only WP; it is not Flutter Validation Only and not an App Build.
- Local checkout was unavailable because the runtime could not resolve github.com. Local Python checker/unit-test invocation is therefore BLOCKED / NOT RUN; the remote exact-SHA Actions run supplies the executed evidence.

### Deliverables and constraints

1. Added flutter-design-polish, android-emulator-qa, patrol-native-e2e and flutter-golden-qa as project-owned Codex-compatible workflows. Each has an exact byte-identical GitHub Copilot mirror.
2. Updated SKILLS_INDEX.md to 16 skills, AGENTS.md loading sequence and README.md catalogue count.
3. Updated CODEX_AGENT_TOOLING.md with exact pinned plugin refs, identifiers, install commands, Ponytail hook review and environment limitations.
4. Updated THIRD_PARTY_NOTICES.md with authors, licenses, pinned sources and adaptation boundaries for Unslop, ChunkyTofu Flutter Skills and the three Codex plugins.
5. Added .dev/ to .gitignore for local EGM drafts. No draft was promoted to docs/designs/.
6. EGM manifest requires a local executor. No fresh-context EGM review occurred or is claimed. Ponytail hooks received a limited static inspection of the three configured entrypoints, not a full security audit or runtime test.
7. Codex CLI, Flutter, Dart and ADB were absent. Plugin install, codex plugin list, Dart MCP handshake, Flutter formatter/analyzer/tests and Android emulator QA remain BLOCKED / NOT RUN. No floating plugin refs were used.
8. Patrol and Alchemist remain conditional and uninstalled; no package, lockfile, Gradle, Android configuration, test source or golden baseline changed.
9. No UI rendering changed, so no visual pass is claimed. No App runtime/source/test, dependencies, Validation Only workflow, Android native/config, Firmware/BIN, BLE/P1, OTA, Firebase production, secrets/signing, APK/Release, flashing or physical device operation changed or ran.
10. No app package was built.

### Queue and stop condition

- CODE_WORK_PACKAGE: NONE — no App/Firmware implementation package is READY_FOR_EXECUTION_COMMAND. New Flutter App and Firmware .ino source implementation is dispatched only through Eksekusi Code Full!.
- BUILD_APP_TASK: NONE — no App build/QC/repair package is READY_FOR_BUILD_COMMAND. For new implementation, Code Full issues this slot only after successful exact-SHA closeout; Build App owns the build and bounded App-only repair loop.
- Firmware output is a single .ino sketch for owner-manual ArduinoDroid compilation. No compilation/flash result may be claimed without owner-provided evidence.
- The legacy CODE_EXECUTION_TASK and APP_EXECUTION_TASK names are retired, not active aliases.
- App/Firmware implementation is completed by Code Full within CODE_WORK_PACKAGE. The subsequent App build/QC work is a dependent BUILD_APP_TASK issued only after Code Full closes successfully. Neither subchat may consume the other slot.
- Hardware/product work remains PAUSED — WAITING_FOR_HARDWARE. Return to Diskusi; do not start another WP in this execution.


## Parent canonical brain/ path reconciliation — 2026-12-02

- Live Parent Brain `main`: `f39693f18ca4453d2b72dab0a35755ceedbab986`; recursive tree contains 38 entries and reports `truncated=false`.
- JE's adopted Parent policy pointer is `1dcadc441a2cb8f1bb7bf6c9099a95ff0bc7b92c`, already recorded in `BRAIN_MEMORY.md`. Parent `main` is 15 commits ahead of that pin; the intervening changes are limited to README, load-manifest, changelog, Parent status/checkpoint and adoption-matrix records. `MASTER_POLICY.md`, `OPERATING_MODEL.md`, `SYNC_PROTOCOL.md`, the decision log, shared standards, bug register and tool registry are unchanged from the adopted revision.
- JE pointer/path adoption commit: `c139c51b609466a9cc2cff4cb1da8162c623094d`; Documentation Validation SUCCESS — run `46578179563`, job `142405821239`, exact SHA.
- Parent's live status and adoption matrix both identify JE as read-only for the current Parent LOGOS task. No Parent READY package authorizes JE changes.
- `CODE_WORK_PACKAGE = NONE`; `BUILD_APP_TASK = NONE`; `WP-AGENT-1 = COMPLETED`; product/hardware remains `PAUSED — WAITING_FOR_HARDWARE`.
- No App/Firmware implementation, App-owned tests, dependencies, assets, workflows, builds, releases, signing, flashing, device access or physical operation was changed or performed during this load.


## HOME-STATUS-ANIMATION-001 — READY_FOR_EXECUTION_COMMAND — 2026-12-02

| Field | Value |
|---|---|
| Status | READY_FOR_EXECUTION_COMMAND — owner-requested Home status-icon animation correction |
| Workspace | EKSEKUSI_CODE — separate Eksekusi Code Full! conversation |
| Owner request | OWNER-REQUESTED — 2026-12-02: restore the missing Home Voltage status-icon animation and improve/preserve the existing status-icon motion as a coherent set. |
| Verified base | `06789b1320e1730e09fe1c67770650a615b0ed86` — live `main`, 209 recursive entries, `truncated=false` |
| Design record | `DESIGN_NOTES.md` — `HOME-STATUS-ANIMATION-001` owner-requested diagnosis/treatment recorded in the current base |
| Problem | Home sends `continuousLoop: false` to Voltage; `_syncAnimation()` stops/resets the shared phase controller, while the existing Voltage edge pulses are drawn from that phase. The closed-bolt pulse therefore stays static. |
| Root cause evidence | `lib/dashboard_home_tab.dart` Voltage `_homeMetric` call; `lib/jex_animated_icon.dart` `jexIconAnimationPermitted()` / `_syncAnimation()` and Voltage painter `_drawVoltageEdgePulse()`; App source is inspected read-only in Diskusi. |

### Objective and approved treatment

- Re-enable the existing Voltage animation on Home only while Bluetooth is connected and the Voltage reading is known (`active` already follows `connected && value != '--'`). The Home Voltage call must explicitly permit its existing 1000 ms phase loop.
- Reuse the existing two phase-offset pulses travelling along the closed outer lightning-bolt contour. Keep the bolt face and inner core static; preserve the 5V red / 9V green / 12V blue color map and real Voltage level. Do not restore the retired central-spine strike or stacked ripple.
- Keep Battery and Hotside autonomous loops disabled. Preserve their real telemetry-level transition and threshold-driven warning transition; no decorative idle thermal loops.
- Preserve the existing state-driven motion for Adaptive and Peltier, phase-continuous Fan rotation/coast tied to Voltage/PWM, and Fan Speed's event-driven PWM retarget. Bluetooth and generic navigation/action glyphs remain static.
- Respect both `MediaQuery.disableAnimations` and platform `reduceMotion`; disconnect/unknown Voltage stops and resets the Voltage ticker. Preserve controller disposal and the existing animation engine; no new dependency.

### Exact path allowlist

| Operation | Path | Purpose |
|---|---|---|
| MODIFY | `lib/dashboard_home_tab.dart` | Change only the Home Voltage status-icon loop permission; preserve Battery/Hotside `continuousLoop: false`, existing values, active/known-state gates and other Home callers. |
| MODIFY | `test/widget_test.dart` | Update the Home caller contract and add behavioral regression coverage for Voltage phase motion, disconnect/reduced-motion stopping, and unchanged Battery/Hotside no-idle-loop behavior. |

Do not modify any other path. In particular, `lib/jex_animated_icon.dart` is read-only for this package unless a concrete defect beyond the approved caller correction is demonstrated; stop and return to Diskusi before expanding the allowlist. The design note is already updated in the base commit and does not need a second copy.

### Exclusions and protected invariants

- No Firmware `.ino`, Firmware tests, BLE/GATT/P1 protocol, scan/session ownership, command/ACK/telemetry authority, physical state, persisted schema, OTA, authentication or thermal/electrical safety logic.
- No changes to Voltage command values, voltage semantics, telemetry parsing, color mapping, Home seven-row/45 dp geometry, icon artwork or other page/layout contracts.
- No new package, animation framework, generic glyph animation, unrelated painter rewrite, broad redesign or static/loop motion added to Battery/Hotside.
- No Build App run, APK, signing, publication, release, production service, physical hardware, BLE command, serial/device access or flashing.

### Acceptance matrix

| Requirement | Required evidence |
|---|---|
| Voltage pulse restored | Widget test shows the connected/known Voltage indicator schedules phase frames and its painter advances; Home source contract explicitly enables the Voltage loop. |
| Unknown/disconnected safety | Disconnected or `--` Voltage does not run a loop; ticker stops/resets after disconnect. No value is fabricated. |
| Reduced motion | Both MediaQuery animation-disable and platform `reduceMotion` stop continuous Voltage motion; motion resumes only when the preference is cleared and connection/value remain valid. |
| Thermal indicators | Battery/Hotside remain non-looping; value transition and 280 ms warning transition/threshold contracts remain intact. |
| Other status motion | Adaptive/Peltier confirmed-state gates, Fan voltage/PWM phase/coast and Fan Speed PWM retarget remain unchanged; generic/Bluetooth glyphs remain static. |
| Code quality | Format changed Dart; locked Pub resolution; analyzer; full Flutter test suite; read-only Validation Only workflow on the exact implementation SHA. Record exact run/job and outcomes. |
| Visual motion | Inspect an actual rendered connected Home capture/recording for 5V/9V/12V plus disconnected and reduced-motion states where available. A still screenshot alone cannot prove motion; otherwise record `VISUAL NOT VERIFIED`. |

### Execution sequence and closeout

1. Re-fetch live `main`, confirm exact base/target blob SHAs and this sole READY Code slot; stop if `main` changed and reconcile before writing.
2. Implement only the two allowlisted paths. Keep the patch minimal; do not weaken tests or the reduced-motion/connection gates.
3. Run focused regressions, formatter, analyzer and full Flutter tests; inspect the complete diff and search changed caller/test contracts.
4. Commit directly to `main`; fetch exact changed blobs, commit diff, final HEAD and complete recursive tree (`truncated=false`). Obtain exact-SHA Validation Only CI evidence. Do not claim visual/device verification without actual capture.
5. Close this CODE_WORK_PACKAGE only after source/tests/CI evidence and read-back meet acceptance. Then Code Full issues the linked dependent `BUILD_APP_TASK` for Build App QC; keep it `NONE` until Code Full closeout. Build App performs formatter/analyzer/tests/Android build/QC and any explicitly allowlisted App-only repairs.

Stop if a protected BLE/P1 or safety owner must change, if an additional path/dependency is required, or if the tests expose a defect outside the allowlist. No scope expansion by inference.


### Baseline reconciliation and skill ownership parity — 2026-12-02

- The original package documentation/source-review baseline was `06789b1320e1730e09fe1c67770650a615b0ed86`. The live `main` now advances to `7197b711a02386a21c435a4a57e02626ed0b33a0`; compare reports 13 commits ahead and exactly 13 changed paths, all Markdown documentation/status/skill files (no `lib/**` or `test/**` source/test path changed).
- Current complete tree: 209 entries / 154 blobs / 55 tree nodes; `truncated=false`.
- Latest target blobs re-fetched at `7197b711a02386a21c435a4a57e02626ed0b33a0`: `lib/dashboard_home_tab.dart` = `21ec14b257b7c1e12fc41e7001458ccf90bea79b`; `test/widget_test.dart` = `78c182fd238923d92d308e8d0e22f66084a0f489`; read-only animation engine `lib/jex_animated_icon.dart` = `8f8a397e51909d63aa7fef5483e815f6075f4330`.
- Four Flutter skill role statements were reconciled with the current Master Prompt / DEC-BRAIN-014. Canonical `.agents/skills/` definitions and `.github/skills/` mirrors are byte-identical for `flutter-app-engineering`, `flutter-quality-and-regression`, `flutter-design-polish` and `product-design-and-visual-quality`. Code Full owns new Flutter App implementation/App-owned tests; Build App owns the subsequent build/QC and only explicitly allowlisted minimum build-failure repairs.
- Before implementation, Code Full must fetch live `main` and both target blobs again. Treat the latest live `main` as the implementation base only after confirming the two target blobs above are unchanged; do not assume the original package documentation baseline is still branch HEAD. Reconcile any new code/test change before writing.
- The eight skill-file updates are supporting governance alignment only. They do not expand `HOME-STATUS-ANIMATION-001`'s two-path App source/test allowlist.
- Documentation Validation: SUCCESS — run `46759832792`, job `143045186904`, exact content SHA `803a76a4154db7c6ec7bccabef9f261dd21d6c3f`; 19/19 Markdown checker tests and 66 tracked Markdown files, no broken local links or heading fragments. This is documentation/skill/checkpoint evidence only, not Flutter validation or App build. The later status-only update is outside the workflow path filter.

<!-- ACTIVE_CHECKPOINT_END -->



## Conversation prompt-counter handoff rule — Parent policy 2026-12-01

Each Child subchat (Diskusi!, Eksekusi Code Full!, Eksekusi Build App!) has its own 10-user-message counter. Count one per separately submitted owner message; assistant/tool messages are excluded. The starter-paste message is 1/10. Every assistant response must end with `PROMPT n/10 — STATUS`. Warn at 8, prepare a complete transfer at 9 and close/handoff at 10. Transfer records the source count and current task/evidence state; the new subchat starts at 1/10. If the count is not verifiable, mark UNVERIFIED; do not guess. This is a workflow guard, not a platform-enforced guarantee against lag or force-close.
