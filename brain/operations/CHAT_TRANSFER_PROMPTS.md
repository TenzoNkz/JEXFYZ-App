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
- Use the exact initial trigger issue title/body in the task packet to create the owner-authored GitHub issue from this Build App conversation; verify the issue author and record the issue URL/number plus Actions run/job. Use owner-only workflow_dispatch only as the task's stated fallback.
- Do not expect Code Full completion or Source Validation SUCCESS by itself to launch APK creation; ordinary Code Full pushes are source-quality CI only.
- Follow the loaded Build App role, write and validation rules.
~~~
