# BUILD_APP_TASK — <TASK-ID> — <SIGNED JE APP RELEASE OBJECTIVE>

- Status: DRAFT until Code Full exact-SHA closeout is verified; READY_FOR_BUILD_COMMAND only when the task, source SHA/tree, Source Validation run/job and issue schema are read-back verified; IN_PROGRESS during build/repair; COMPLETED only after the GitHub Release and downloaded assets are verified.
- Owner authorization: JE DEC-BRAIN-024 — automatic progression to the existing GitHub Release after every build/QC/signing/asset gate passes.
- Build mode: SIGNED_GITHUB_RELEASE (the normal JE path does not require a preceding Debug APK).
- Exact source SHA: <40-character commit SHA from Code Full closeout or latest validated repair commit>.
- Exact recursive source tree SHA: <40-character tree SHA>.
- Source Validation run/job/result: <run ID> / <successful job ID> / SUCCESS.
- Source Validation exact SHA: <must equal the task's Exact source SHA>.
- Documentation Validation run/job/result: <run ID> / <successful job ID> / SUCCESS.
- Task objective: Run the existing signed JE Build App pipeline, repair App source/build errors with evidence-led changes, repeat exact-SHA validation and trigger attempts, then verify publication to the existing GitHub Release/tag `jexfyz-latest`.
- Build workflow: `.github/workflows/jexfyz-app-build-trigger.yml` — owner-authored issue only; must verify exact task ID, expected source SHA and terminal-success Source Validation run/job before production signing/build/publication.
- Trigger title: `JE X FYZ — EKSEKUSI BUILD APP TRIGGER`.
- Trigger body (one fresh owner-authored issue per attempt):
  ~~~text
  JEXFYZ_EKSEKUSI_BUILD_TRIGGER_V1
  TASK_ID=<exact active task ID>
  EXPECTED_SOURCE_SHA=<exact currently validated main SHA>
  ~~~
- Trigger rule: never reuse/reopen an issue event already consumed by a workflow. After a repair, wait for exact-SHA Source Validation SUCCESS, update current task provenance, and use a new owner-authored issue.
- Repair objective: REPAIR_APP_BUILD_OR_QC_FAILURES — diagnose actual build/analysis/test/Android compile failures and correct the root cause without changing product requirements or weakening gates.
- Repair allowlist: `app/lib/**`; `app/test/**`; `app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/**`; and the individually listed Android App build files required by the task. The task must list exact protected Android files separately when included. Do not include `.github/workflows/jexfyz-app-build-trigger.yml` in the Build App repair scope.
- Repair exclusions: dependency manifests/lockfiles and new packages; SDK/Flutter/Gradle/Kotlin/toolchain upgrades; Firebase/backend production; `google-services.json`; signing secrets/certificates/keystore; application identity/version; new or escalated permissions/exported components; assets/binaries; Firmware/hardware; BLE/P1 protocol/security; protected OTA; device/serial/GPIO/flashing/physical work; Release workflow self-modification.
- Repair mode: `CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER`. Do not apply an arbitrary three-cycle cap to this JE owner-authorized flow. Record a monotonic repair-attempt count and a distinct root cause/failing run/job/step for every correction. Never blind-retry unchanged source or repeat a consumed issue event.
- Repair sequence: inspect the failing logs → identify all related in-scope root causes → modify only allowed App paths → add/update regression tests → inspect the complete diff → commit → wait for exact-SHA Source Validation SUCCESS → update source/tree/validation provenance → create a fresh owner-authored Build App issue → repeat the signed build/QC pipeline.
- Expected published assets: exactly one `JEXFYZ-release.apk` and one matching `JEXFYZ-corresponding-source.zip` on the existing GitHub Release/tag `jexfyz-latest`.
- Required build/QC gates: pinned Java 17 / Flutter 3.47.2 / Gradle 9.3.1; locked dependency resolution; Dart formatter; analyzer; full Flutter tests; Android unit/build checks; application ID `com.horizontalzzz.jexfyz`; Flutter version `1.0.0+3`; Android version name `Telegram @horizontalzzz`; official signing certificate V1/V2/V3 checks; exact-source archive contents; source/tag SHA parity; exactly two expected Release assets; downloaded APK and source ZIP counts, sizes, SHA-256 and byte-for-byte equality.
- Release authorization: automatic only after all gates above pass, under JE DEC-BRAIN-024; no separate second Release request is required for this task. Publication is GitHub Release only. No AAB, Play Store, Firebase App Distribution or other channel.
- Genuine blockers: missing/invalid production signing secret or certificate; unavailable runner/network/service/permission; dependency or toolchain change required; protected BLE/P1/OTA/Firmware/security change; workflow self-defect; owner decision required; or repeated failure without a justified corrective action. Stop and report exact evidence and resolver.
- Required evidence: every task/issue ID; attempt count; repair commit and changed paths; exact source/tree; Documentation and Source Validation run/job; Release run/job/step outcomes; APK and archive identity, sizes, SHA-256; tag target; downloaded asset byte comparison; residual visual/device/BLE/OTA limits.

Do not claim completion because a workflow was merely triggered. `COMPLETED` requires terminal success for the signed build, official certificate verification, publication to the exact existing tag and successful re-download/integrity verification of both assets.