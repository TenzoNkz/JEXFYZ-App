# JE X FYZ — Transfer Prompts

## 1. Diskusi!

~~~text
Diskusi!

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
COUNTER: 1/10. Apply `brain/policy/MASTER_POLICY.md`.

READ:
- `AGENTS.md`
- `brain/maps/REPOSITORY_LOAD_MANIFEST.md`
- `brain/policy/MASTER_POLICY.md`
- `brain/policy/OPERATING_MODEL.md`
- `brain/policy/CHAT_RULES.md`
- `brain/operations/00_WORK_STATUS.md`
- `brain/operations/CHAT_TRANSFER.md` — active checkpoint and task slots
- `brain/memory/MEMORY_INDEX.md`
- `brain/memory/HANDOVER.md`
- `brain/memory/PROJECT_STATE.md`
- `brain/registries/problems/README.md` — problem index; also read unresolved records relevant to the current request.
- Relevant requirements, design, Firmware, hardware and safety files named by the manifest.

CONTINUE:
- Read the active request and relevant files/folders named by the manifest.
- Match the request to the Problem Memory index before asking the owner to restate any complaint; continue from a unique matching record or create a new per-problem record.
- Follow the loaded Diskusi role and repository rules.
~~~

## 2. Eksekusi Code Full!

~~~text
Eksekusi Code Full!

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
COUNTER: 1/10. Apply `brain/policy/MASTER_POLICY.md`.

READ:
- `AGENTS.md`
- `brain/maps/REPOSITORY_LOAD_MANIFEST.md`
- `brain/policy/MASTER_POLICY.md`
- `brain/policy/OPERATING_MODEL.md`
- `brain/policy/CHAT_RULES.md`
- `brain/operations/00_WORK_STATUS.md`
- `brain/operations/CHAT_TRANSFER.md` — complete active CODE_WORK_PACKAGE
- `brain/memory/MEMORY_INDEX.md`
- `brain/memory/PROJECT_STATE.md`
- All task paths, source folders, callers, tests, configs, scripts, workflows, skills, requirements and safety files named by the manifest/task.

CONTINUE:
- Consume the live READY Code Full task and follow its objective, exact path allowlist, acceptance criteria and safety exclusions.
- Start from the latest `main` automatically. Do not stop or request Diskusi to republish the task because historical Base SHA/Tree SHA values differ or unrelated documentation/status commits were added. Inspect current in-scope files and reconcile relevant edits. Git identifiers are executor-side evidence only, not owner inputs.
- Follow the loaded Code Full role, write and validation rules.
~~~

## 3. Eksekusi Build App!

~~~text
Eksekusi Build App!

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
COUNTER: 1/10. Apply `brain/policy/MASTER_POLICY.md`.

READ:
- `AGENTS.md`
- `brain/maps/REPOSITORY_LOAD_MANIFEST.md`
- `brain/policy/MASTER_POLICY.md`
- `brain/policy/OPERATING_MODEL.md`
- `brain/policy/CHAT_RULES.md`
- `brain/operations/00_WORK_STATUS.md`
- `brain/operations/CHAT_TRANSFER.md` — complete active BUILD_APP_TASK
- `brain/memory/MEMORY_INDEX.md`
- `docs/validation/APP_BUILD_NOTES.md`
- `app/**`, App-owned tests, Android/Gradle config, build workflows, scripts and skills named by the manifest/task.

CONTINUE:
- Consume the live Build App task and follow its build/QC/artifact acceptance fields.
- Before triggering, inspect open issues for the task's exact title, marker, task ID and source SHA. If an identical issue is already open and its opened/reopened event has already been consumed, do not create or reopen a duplicate; use the task's owner-only workflow_dispatch fallback on main with the exact task ID and source SHA. For the current task JE-DEBUG-APK-LATEST-001, issue #52 is already OPEN and its issue event was consumed by pre-fix run #47294833623, so use owner-only workflow_dispatch with task_id=JE-DEBUG-APK-LATEST-001 and expected_source_sha=d738bab10174a80a12c3fe0468d930b1c2cb7850. Otherwise create the exact owner-authored issue declared in the task packet and verify its author, body, URL/number and resulting Actions run/job; if the connector cannot author as the repository owner, use the owner-only dispatch fallback.
- Do not expect Code Full completion or Source Validation SUCCESS by itself to launch APK creation; ordinary Code Full pushes are source-quality CI only. A repair continuation is a separate task-marked push and is eligible only when the same active Build App task is IN_PROGRESS with retry YES, a real failing-step record, its exact marker/scope and remaining cycle budget; the workflow must verify Source Validation SUCCESS for that exact pushed SHA before packaging.
- A linked completed Code Full closeout may legitimately have CODE_WORK_PACKAGE=NONE; validate its exact task ID, closeout status, source/tree SHA and Source Validation evidence from the BUILD_APP_TASK instead of requiring a second READY Code slot. Do not return a complete READY Build App task to Diskusi because an old issue event was consumed, historical tasks are superseded, or unrelated metadata commits advanced main. Reconcile compatible drift and continue. Return to Diskusi only for a concrete missing/invalid task authorization, a genuine scope conflict or a required repair outside WRITE_SCOPE; state the exact field and minimum remediation.
~~~
