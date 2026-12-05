# BUILD_APP_TASK — <TASK-ID> — <NON-PUBLISHING BUILD OBJECTIVE>

- Status: DRAFT until checker/workflow contract validation passes; READY_FOR_BUILD_COMMAND only after exact provenance and acceptance inputs are verified.
- Build authorization mode: DEPENDENT_CODE_FULL_BUILD or STANDALONE_PARENT_AUTHORIZED_BUILD_RERUN.
- Source closeout type: CODE_FULL_COMPLETED or PARENT_AUTHORIZED_SOURCE_CLOSEOUT.
- Exact source SHA: <40-character commit SHA>.
- Exact recursive source tree SHA: <40-character tree SHA>.
- Source Validation run/job/result: <run ID> / <job ID> / SUCCESS.
- Source Validation exact SHA: <must equal Exact source SHA>.
- Task objective: <locked dependencies, formatter/analyzer/tests, non-publishing Debug APK, QC and artifact verification>.
- Source-validation workflow: <Code Full source-quality CI workflow and push path filter; it must not generate an APK or start the Build App workflow>.
- Initial Build App trigger mode: OWNER_ISSUE_EVENT or OWNER_WORKFLOW_DISPATCH (initiated by the Child Build App lane only).
- Trigger issue event/title/marker: <exact issues event, repository-owner-only title, and unique workflow marker>.
- Trigger issue body: <exact literal payload with one TASK_ID and one EXPECTED_SOURCE_SHA matching this task>.
- Manual fallback: <owner-only workflow_dispatch workflow name plus exact task_id and expected_source_sha>.
- Repair-push trigger: DISABLED unless the Build App workflow explicitly supports it; if enabled, require task IN_PROGRESS, REPAIR_RETRY_ENABLED=YES, a real failing-step record, exact task REPAIR_COMMIT_MARKER, exact WRITE_SCOPE diff and remaining cycle budget.
- Trigger ownership invariant: Code Full completion or ordinary Code Full/source-validation pushes must never start Android build; Child Build App must explicitly initiate the task's owner issue/dispatch.
- Expected artifact: <one non-empty artifact, path, retention and checksum/round-trip acceptance>.
- WRITE_OBJECTIVE: <NONE for a run-only build, or exact evidence-backed minimum build-blocking repair outcome>.
- WRITE_SCOPE: NONE; or semicolon-separated exact path/operation entries, with no wildcards.
- MAX_REPAIR_CYCLES: 0 when WRITE_SCOPE=NONE; otherwise 1–3 (default 3).
- REPAIR_RETRY_ENABLED: NO while READY; YES only when IN_PROGRESS after an actual failing-step record.
- REPAIR_COMMIT_MARKER: <unique task-specific marker required in every repair commit>.
- Repair protocol: inspect exact failed-step logs; apply the minimum justified WRITE_SCOPE fix; verify the complete source-base-to-head diff contains only WRITE_SCOPE; rerun all required checks/build; increment repair count; stop at the configured cap.
- Exclusions: dependencies/lockfiles, new packages, Firmware, signing/secrets, permission escalation, production release/publication, device/serial/GPIO, flashing and physical action.
- Stop conditions: source ancestry/SHA mismatch, unscoped diff, missing task marker, invalid retry state, failed gate not safely repairable, cycle cap reached, artifact mismatch or any high-impact operation.
- Required evidence: exact commits/blobs/tree, workflow run/job/step results, toolchain, test counts, artifact name/size/SHA-256 and byte-for-byte verification.

A task is not dispatchable until exact source and successful Source Validation evidence are read back and the task-slot checker accepts the complete packet.
