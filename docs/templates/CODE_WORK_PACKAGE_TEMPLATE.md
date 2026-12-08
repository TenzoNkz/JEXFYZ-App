# CODE_WORK_PACKAGE — <TASK-ID> — <OBJECTIVE>

- Status: DRAFT / READY_FOR_EXECUTION_COMMAND / IN_PROGRESS / COMPLETED / SUPERSEDED.
- Owner / Parent authorization reference: <decision or exact Parent package>.
- Objective: <measurable implementation objective>.
- Execution baseline: the assistant automatically uses the latest `main` and current target-file contents when the task starts. Do not request or require a Base SHA, Tree SHA or target-blob identifiers from the owner.
- Autonomous completion: one initial owner request in the current JE conversation must complete the entire approved package, including in-scope root-cause repairs and repeat verification, without another owner prompt for routine failures. Stop only at a documented, concrete scope/authorization/requirement/safety/external blocker.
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

A Parent global work order is executed by the same JE conversation for its exact enumerated paths for exact Parent work-order paths and source-level checks. It does not run Flutter/Gradle/Android App builds or generate/verify App artifacts; signed Build/Release and artifact verification remain a later internal stage governed by BUILD_APP_TASK; no separate owner chat is used.


## JE DEC-BRAIN-024 handoff rule

A completed App CODE_WORK_PACKAGE must close with source/tree read-back, terminal unified Validation Only SUCCESS (Flutter, repository/task-slot and Markdown checks in one run/job), and a reconciled task/status record. The package author must enumerate the complete exact MODIFY/ADD/DELETE allowlist up front, including directly related tests, fixtures and validation support; no directory wildcard or inferred path permission is implied. The assistant diagnoses and repairs every failure whose root cause is inside that allowlist, then repeats the required checks until acceptance or a concrete blocker. Only after closeout may Code Full update the linked `BUILD_APP_TASK` with the validated source/tree, the single unified Validation Only run/job proof and `REPAIR_BASE_SHA`. The existing signed GitHub Release workflow belongs to Build App. Under activated DEC-BRAIN-024 `APP_REPAIR_DOMAIN_V2`, Build App may self-repair its own signed workflow and permitted validation workflow defects; those are not Code Full handbacks. Signed packaging, signing and publication proceed automatically only through the guarded workflow after the validated active-task metadata handoff.