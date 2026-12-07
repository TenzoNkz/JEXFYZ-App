# CODE_WORK_PACKAGE — <TASK-ID> — <OBJECTIVE>

- Status: DRAFT / READY_FOR_EXECUTION_COMMAND / IN_PROGRESS / COMPLETED / SUPERSEDED.
- Owner / Parent authorization reference: <decision or exact Parent package>.
- Objective: <measurable implementation objective>.
- Execution baseline: the Code Full executor automatically uses the latest `main` and current target-file contents when the task starts. Do not request or require a Base SHA, Tree SHA or target-blob identifiers from the owner.
- Exact allowed paths and operations: <MODIFY/ADD/DELETE, exact paths>.
- Dependencies and preconditions: <verified facts only>.
- Product and safety invariants: <must remain unchanged>.
- Acceptance criteria: <observable and testable outcomes>.
- Required verification: <commands/workflows and exact-SHA evidence>.
- Exclusions: <explicit path/action exclusions>.
- Stop conditions: <fail-closed conditions>.
- Rollback/containment: <bounded recovery>.
- Cross-repository findings: <finding IDs or NOT APPLICABLE>.

A Parent global work order is sufficient authorization for its exact enumerated paths; do not require a duplicate Child-local READY slot. Preserve completed task records and exact failure/success evidence.

Parent Eksekusi is the global Code Full executor for exact Parent work-order paths and source-level checks. It does not run Flutter/Gradle/Android App builds or generate/verify App artifacts; those remain in the Child-local BUILD_APP_TASK lane.


## JE DEC-BRAIN-024 handoff rule

A completed App CODE_WORK_PACKAGE must close with exact-source/tree read-back, terminal Documentation Validation and Flutter Source Validation SUCCESS on the same SHA, and a complete current task/status reconciliation. Only then may Code Full create the linked BUILD_APP_TASK with the final exact SHA/tree and successful Source Validation run/job. The normal JE Build App task targets the existing signed GitHub Release workflow; the Build App lane owns evidence-led repair, and every repair SHA must re-pass Source Validation before a fresh issue trigger. Release/workflow-definition guards are Code Full work, not Build App self-modification.