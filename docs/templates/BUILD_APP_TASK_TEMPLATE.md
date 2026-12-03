# BUILD_APP_TASK — <TASK-ID> — <NON-PUBLISHING BUILD OBJECTIVE>

- Status: DRAFT until checker/workflow contract validation passes; READY_FOR_BUILD_COMMAND only after exact provenance and acceptance inputs are verified.
- Build authorization mode: DEPENDENT_CODE_FULL_BUILD or STANDALONE_PARENT_AUTHORIZED_BUILD_RERUN.
- Source closeout type: CODE_FULL_COMPLETED or PARENT_AUTHORIZED_SOURCE_CLOSEOUT.
- Exact source SHA: <40-character commit SHA>.
- Exact recursive source tree SHA: <40-character tree SHA>.
- Source Validation run/job/result: <run ID> / <job ID> / SUCCESS.
- Source Validation exact SHA: <must equal Exact source SHA>.
- Task objective: <locked dependencies, formatter/analyzer/tests, non-publishing Debug APK, QC and artifact verification>.
- Workflow and trigger: <exact non-publishing workflow, title/token or guarded workflow_dispatch>.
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