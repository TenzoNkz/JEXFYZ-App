# BUILD_APP_TASK — <TASK-ID> — <SIGNED JE APP RELEASE OBJECTIVE>

- Status: DRAFT until Code Full exact-SHA closeout is verified; READY_FOR_BUILD_COMMAND only when the task, source SHA/tree, Source Validation run/job, task/status row and issue schema are read-back verified; IN_PROGRESS during build/repair; COMPLETED only after the GitHub Release and downloaded assets are verified.
- Owner authorization: `DEC-BRAIN-024` — automatic progression to the existing GitHub Release after every build/QC/signing/asset gate passes.
- Build mode: `SIGNED_GITHUB_RELEASE` (the normal JE path does not require a preceding Debug APK).
- Repair mode: `CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER`.
- Repair domain activation state: `PENDING` while the task retains a legacy exact `WRITE_SCOPE`; set to `ACTIVE` only in the same task-packet migration that sets `WRITE_SCOPE=APP_REPAIR_DOMAIN_V2` after terminal exact-SHA Documentation and Source Validation SUCCESS. A continuous signed Release task requires exactly one state field; the checker accepts legacy exact scope only with `PENDING`, accepts V2 only with `ACTIVE`, and the signed workflow refuses dispatch unless V2 is `ACTIVE`. Non-continuous historical tasks omit this field.
- `REPAIR_CYCLES_USED`: `0` initially; increment exactly once for each distinct evidence-backed App implementation repair commit. The value must equal the number of implementation repair commits in `REPAIR_BASE_SHA..Exact source SHA`. Metadata-only task/status commits and failed attempts without an implementation repair commit are excluded. Never reset or decrease it.
- Exact source SHA: <40-character current main commit SHA from Code Full closeout or latest validated repair commit>.
- Exact recursive source tree SHA: <40-character current tree SHA>.
- Source Validation run/job/result: <run ID> / <successful job ID> / SUCCESS.
- Source Validation exact SHA: <must equal the task's Exact source SHA>.
- Documentation Validation run/job/result: <run ID> / <successful job ID> / SUCCESS.
- Documentation Validation exact SHA: <40-character original Code Full SHA; must equal REPAIR_BASE_SHA and remains historical during later App-only repairs>.
- Initial repair base SHA (`REPAIR_BASE_SHA`): <40-character first Code Full validated source SHA; this remains fixed throughout the repair loop>.
- `WRITE_OBJECTIVE`: `REPAIR_APP_BUILD_OR_QC_FAILURES` — correct evidence-backed App source/test/native-build failures without changing product requirements or weakening gates.
- `WRITE_SCOPE`: normal finite tasks use exact semicolon-separated MODIFY/ADD/DELETE paths. The DEC-BRAIN-024 continuous signed-release task uses the fixed token `APP_REPAIR_DOMAIN_V2`, never a user-expanded glob or custom wildcard list. The token is resolved identically by `scripts/check_task_slots.py` and the signed Build App workflow. Its fixed domain permits minimum evidence-backed App Dart/native sources and tests; Android/Gradle build configuration and wrapper; App dependency manifest/lockfile or toolchain corrections only when a real failure proves necessity; the guarded signed Build App and read-only Source Validation workflow; repository build scripts and contract tests; this template/build notes; and only the task/status/handover records needed to continue the same task. It also permits repair of the signed Build App workflow itself.
- `APP_REPAIR_DOMAIN_V2` exclusions are fail-closed: Firmware/hardware; protected BLE/P1 protocol/security and the central `main.dart` command/session owner; OTA and password-bearing/security flows; App identity/security verifier and signer-certificate identity; Android manifest/permission/export-component changes; production Firebase credentials/config; approved binary/image assets and Android resources; signing keys/certificates/private material; APK/AAB/binaries; Android instrumentation tests and device/physical/serial/GPIO/flashing operations; unrelated repository paths; and any DELETE operation. The two task/status metadata paths are MODIFY-only and do not consume repair cycles. As a path-level defense against adding newly named protected modules, basenames containing `ota`, `p1`, `firmware`, `firebase`, `security`, `identity`, `signing`, `ble`, `bluetooth`, `gatt`, `radio` or `permission` are rejected in both Python and Bash classifiers. New packages/toolchain changes require observed necessity, locked reproducible resolution and full compatibility/security validation.
- Activation gate: `APP_REPAIR_DOMAIN_V2` is not live merely because the policy names it. The checker and signed workflow must both implement matching, regression-tested allow/deny rules; the workflow must freeze both domain definitions against the original `REPAIR_BASE_SHA`; Documentation Validation and Source Validation must reach terminal SUCCESS on the same exact source SHA; only then may the existing active task migrate from its old exact scope to this token.
- `MAX_REPAIR_CYCLES`: `UNBOUNDED` — valid only for the DEC-BRAIN-024 signed GitHub Release task with the exact `Repair mode` and owner authorization above. This does not permit blind or unchanged retries.
- `REPAIR_RETRY_ENABLED`: `NO` while READY; `YES` only while IN_PROGRESS after a real failed Build App run/job/step has been recorded and before a new fresh issue trigger.
- `REPAIR_COMMIT_MARKER`: <unique uppercase marker containing the exact active task ID; must appear in every repair commit>.
- Failing step record: `NONE` initially; after a failed Build App attempt record the exact run ID / job ID / step name and concise observed failure before any repair.
- Task/status invariant: the `BUILD_APP_TASK` status row state and the active task packet `Status` must match exactly. The task ID in the status row, packet heading and trigger body must be the same. For continuous signed Release, exactly one `Repair domain activation state` field is mandatory and its value must agree with the scope transition above.

## Trigger contract

- Build workflow: `.github/workflows/jexfyz-app-build-trigger.yml` — owner-authored issue event only. Before signing/build/publication it must verify exact title/token, repository-owner authorship, one task ID, the current main SHA, matching active task slot/packet, exact Source Validation run/job on the task source SHA, and exact Documentation Validation run/job on the initial repair base. The preflight permits only Markdown/status-only descendants after the validated source SHA; every path in the Source Validation push filter must remain byte-identical. This prevents unrelated documentation/status commits from forcing source SHA refreshes. For the continuous signed Release task it additionally requires `Repair domain activation state=ACTIVE` and `WRITE_SCOPE=APP_REPAIR_DOMAIN_V2` before dispatch; a `PENDING` or legacy exact-scope task is intentionally not dispatchable.
- Trigger title: `JE X FYZ — EKSEKUSI BUILD APP TRIGGER`.
- Trigger body (one fresh owner-authored issue per attempt):
  ~~~text
  JEXFYZ_EKSEKUSI_BUILD_TRIGGER_V1
  TASK_ID=<exact active task ID>
  EXPECTED_SOURCE_SHA=<exact currently validated main SHA>
  ~~~
- Use one fresh issue event for every initial or repair attempt. Never reopen/reuse a consumed issue or blindly rerun an unchanged failure.

## Repair protocol

1. Inspect the actual failing Build App run/job/step logs; identify the root cause and whether it is inside WRITE_SCOPE.
2. If a concrete App source/test/native-build failure is in-scope, update the same active task packet to IN_PROGRESS; record the failed run/job/step; set retry YES; keep original REPAIR_BASE_SHA; increment REPAIR_CYCLES_USED; apply only allowed App-path changes and relevant regression tests.
3. Require the workflow and task-slot checker to verify all changed paths from `REPAIR_BASE_SHA..HEAD` are within exact WRITE_SCOPE, every repair commit contains the task marker, and the repair count is monotonic. Initial tasks must use READY_FOR_BUILD_COMMAND + retry NO + failure NONE.
4. Run the read-only Source Validation and repository checks on the exact new SHA. Do not create a new Build App issue until terminal Source Validation SUCCESS and successful job provenance on that exact SHA are verified.
5. Update source SHA/tree and Source Validation run/job; create a fresh owner-authored issue with the exact task ID and new `EXPECTED_SOURCE_SHA`; re-run the signed Build App pipeline.
6. Continue until the existing GitHub Release/tag `jexfyz-latest` and both downloaded assets verify or a genuine external/owner/dependency/credential/permission/security/safety blocker remains. No arbitrary three-cycle cap, but blind/no-change retries are prohibited.

## Exclusions and release acceptance

- Repair exclusions: the fixed `APP_REPAIR_DOMAIN_V2` protected set above; no permission/exported-component, signer/App identity, Firebase production credential, BLE/P1/OTA/Firmware/hardware or physical/device changes. Do not bypass, disable or weaken any guard; the signed Build App workflow may be repaired only within its frozen V2 classifier and task marker/cycle checks.
- Expected published assets: exactly one `JEXFYZ-release.apk` and one matching `JEXFYZ-corresponding-source.zip` on the existing GitHub Release/tag `jexfyz-latest`.
- Required gates: Java 17 / Flutter 3.47.2 / Gradle 9.3.1; locked dependency resolution; formatter; analyzer; full Flutter tests; Android unit/build checks; application ID `com.horizontalzzz.jexfyz`; Flutter version `1.0.0+3`; Android version name `Telegram @horizontalzzz`; official signing certificate V1/V2/V3 checks; exact-source archive contents; tag/source SHA parity; exactly two expected Release assets; downloaded APK and source ZIP counts, sizes, SHA-256 and byte-for-byte equality.
- Release authorization: automatic only after all gates pass, under JE DEC-BRAIN-024. Publication is GitHub Release only. No AAB, Play Store, Firebase App Distribution or other channel.
- Genuine blockers: missing/invalid production signing secret or certificate; unavailable runner/network/service/permission; dependency/toolchain change required; protected BLE/P1/OTA/Firmware/security change; workflow self-defect; owner decision required; or repeated failure without a justified corrective action. Stop and report exact evidence and resolver.
- Required evidence: every task/issue ID; attempt count; repair commit and changed paths; exact source/tree; Documentation and Source Validation run/job; Release run/job/step outcomes; APK and archive identity, sizes, SHA-256; tag target; downloaded asset byte comparison; residual visual/device/BLE/OTA limits.

Do not claim completion because a workflow was merely triggered. `COMPLETED` requires terminal success for the signed build, official certificate verification, publication to the exact existing tag and successful re-download/integrity verification of both assets.