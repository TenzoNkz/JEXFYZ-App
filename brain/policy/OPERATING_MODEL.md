# JE X FYZ — Single-Workspace Operating Model

Last reconciled: 2026-12-09 (Asia/Jakarta). Authority: owner decision DEC-JE-026; preserve DEC-BRAIN-024 release authority and APP_REPAIR_DOMAIN_V2 technical controls.

## One owner-facing conversation

The owner stays in one JE project conversation from request to result. Natural-language requests, Diskusi!, Perbaiki! and Lanjutkan! do not switch execution roles. The assistant owns all task setup, coding, tests, workflow recovery, validation, signed build, release and report steps. A routine failure never requires a new owner prompt or a different conversation.

Owner does not need to:
- paste a repository SHA, tree/blob ID, Actions run/job ID or issue number;
- compare two validation dashboards or copy a value from one task packet to another;
- create or reopen a GitHub issue to start a build;
- manually route a task from discussion to implementation or build.

The assistant resolves these values from live GitHub data and keeps their evidence in the repository. Mention them in the response only when the owner asks or a genuine blocker requires a precise explanation.

## Internal completion chain

1. **Understand:** recover relevant problem records, inspect current live main, resolve the requirement and acceptance, and define the minimal allowed scope. Ask only for a genuinely essential missing owner decision.
2. **Implement:** change the approved App/Firmware source, tests, repository tools, workflow or documentation directly in this conversation. Review relevant callers, contracts and safety requirements. Do not stop at a task packet when the owner asked for a fix.
3. **Validate once:** .github/workflows/jexfyz-app-validation.yml is the single automatic quality workflow. Its one job runs locked Flutter dependency resolution, read-only formatter, analyzer, the full Flutter test suite, repository Python tests, task-slot checks and Markdown link checks. One successful run/job on the exact commit is the source, repository and documentation quality result.
4. **Build automatically:** a successful workflow_run from Validation Only on main starts the existing signed-release workflow only when the validated commit deliberately updates both active task metadata records. The workflow reads task ID and current revision from GitHub. Unrelated successful validation runs are no-ops; no manual issue is required.
5. **Repair automatically:** on a genuine failure, inspect the run/job/step logs and repair the root cause. The signed-release V2 task keeps its original repair base and checks the full diff against the fixed classifier. After the correction is pushed, a successful unified validation automatically continues the same task; no fresh issue or pasted SHA is needed.
6. **Close:** existing jexfyz-latest is updated only after production signing, APK/source archive parity, signature verification, tag identity, exact asset count and downloaded-byte checks pass. Report the verified artifact and residual non-CI acceptance clearly.

## Unified validation contract

- Normal pushes to relevant App/Firmware source, tests, scripts, policies, project docs and operational records on main trigger Validation Only.
- The separate Documentation Validation workflow is manual-only for a deliberate standalone rerun. It is not an additional mandatory gate and does not create a second exact-SHA handoff.
- For a continuous signed-release task, source and documentation validation fields are internal aliases of the same unified run/job and the same source SHA. The checker rejects mismatched provenance.
- The signed Build App preflight independently confirms that the successful workflow event came from the repository owner on main, the run/job actually succeeded, the current main commit is the validated event SHA, an active Build App task exists, and any post-validation descendants are only the approved task metadata files. It then checks V2, task status, repair base, complete diff and protected release invariants.
- There is no owner-facing issue marker or EXPECTED_SOURCE_SHA. Build only starts from the successful validation workflow event and the deliberate checkpoint/status update. No issue is reused.

## V2 signed-release repair boundary

The continuous signed-release task retains WRITE_SCOPE=APP_REPAIR_DOMAIN_V2, MAX_REPAIR_CYCLES=UNBOUNDED and the original REPAIR_BASE_SHA. The checker and signed workflow enforce matching frozen allow/deny rules, per-commit markers, monotonic implementation repair count, protected-step manifests, pinned actions, least-privilege permissions, official certificate, App identity and exact artifact integrity. This is a fixed internal repair boundary, not unrestricted repository access.

A fixable in-domain failure is corrected in the same owner conversation. No handback to another chat occurs. Firmware and protected device/security domains are not included in the App V2 envelope.

## Preserved safety and evidence limits

- Preserve BLE/P1 identity/protocol and telemetry truth, OTA certificate/security controls, persisted data, localization, permissions, App identity/version, signer/certificate, release policy and Firmware safe-output/thermal/timing behavior.
- Do not access secrets/private key material or rotate the production signer.
- No device/serial/GPIO, flashing, OTA execution, actuator, energized load or physical operation is implied.
- Flutter/CI evidence does not establish ArduinoDroid Firmware compilation/BIN identity, installed Android/OEM appearance, connected BLE, OTA or physical safety. Mark these NOT VERIFIED until actual corresponding evidence exists.
- A true blocker is a missing essential owner decision/authority, protected security/safety boundary, unavailable owner-controlled secret/certificate/permission or an actual external runner/network/service dependency. Routine fixable code/test/workflow/build failures are not blockers.

## Historical routing notes

The former Diskusi → Code Full → Build App handoffs, individual lane counters and manually owner-authored issue triggers are retained only as historical audit context. Future JE work follows DEC-JE-026 in one conversation.
