# JE X FYZ — Canonical Transfer Prompts

All starters below are complete, role-specific entrypoints. Each must be pasted into its own dedicated conversation. The first non-empty line inside each block is the exact bare command; do not add `@Thinking`, a title, prefix or second command.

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
- `brain/operations/CHAT_TRANSFER_PROMPTS.md` — all canonical role starters
- `brain/memory/MEMORY_INDEX.md`
- `brain/memory/PROJECT_STATE.md`
- `brain/memory/HANDOVER.md`
- `brain/registries/problems/README.md` — problem index; also read every unresolved record relevant to the active request.

CONTINUE:
- Re-fetch live `main` and the complete recursive tree; require `truncated=false`. Follow the manifest into all relevant source, tests, configs, workflows, skills, docs, requirements, evidence and safety files.
- Recover only from the last read-back-verified checkpoint. The active task slot and matching packet in the active checkpoint are the execution authority; `00_WORK_STATUS.md` is its current projection. Historical packets and prior chat messages are not current authorization.
- Match the request to existing unresolved problem records where the repository has a problem registry; do not ask the owner to repeat information already preserved.
- Keep this Diskusi counter independent from Code Full, Build App and Parent counters. This starter is 1/10 only in a genuinely new conversation. Owner messages count; assistant/tool activity does not. 8/10 = WARNING, 9/10 = TRANSFER REQUIRED, 10/10 = LIMIT REACHED and close the bounded request. Do not infer another chat's counter.
- Before each response, persist a concise decision/checkpoint/status/handover or memory update in the canonical discussion-owned paths, commit and verify exact read-back. Never store private reasoning or verbatim transcripts.
- Parent DEC-BRAIN-023 Stage A remains completed history and its task 003 is terminal BLOCKED. Owner override 2026-12-07 assigns only the READY JE successor `JE-DEBUG-STATUS-ROW-CONTRACT-TEST-001` to Child Code Full; do not retry task 003 or duplicate Parent work.
- Preserve BLE/P1, ESP32-C3, OTA, localization, data, signing/release and physical-safety constraints.
- End every response with `PROMPT n/10 — STATUS`.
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
- `brain/operations/CHAT_TRANSFER.md` — complete active CODE_WORK_PACKAGE and current task slots
- `brain/operations/CHAT_TRANSFER_PROMPTS.md` — canonical role starters
- `brain/memory/MEMORY_INDEX.md`
- `brain/memory/PROJECT_STATE.md`
- `brain/memory/HANDOVER.md`
- All source folders, callers, tests, configs, scripts, workflows, skills, requirements and safety files named by the live task/manifest.
- `brain/registries/problems/README.md` and every unresolved problem record linked by the active task.

CONTINUE:
- Re-fetch live `main` and its complete tree; require `truncated=false`. Consume only one live READY `CODE_WORK_PACKAGE` or an exact Parent global work order. A task packet is not made READY by a starter.
- Resolve the current base and target blobs from live GitHub state. Do not ask Diskusi or the owner to republish historical SHA/tree values after unrelated metadata changes; reconcile live in-scope content and stop only for material source, scope, authorization or safety conflicts.
- Write only exact authorized paths and operations. Inspect callers, data flow, dependencies, tests, configuration, workflows, product requirements and safety constraints. Preserve existing behavior and add focused regression tests.
- Run required source-level validation on the exact final SHA; report each run/job/step and skipped gate accurately. Never initiate a Build App issue/dispatch or package an APK from Code Full.
- OWNER OVERRIDE 2026-12-07: consume the READY Child task `JE-DEBUG-STATUS-ROW-CONTRACT-TEST-001`; this narrow JE successor is assigned to Child Code Full. Parent DEC-BRAIN-023 Stage A remains completed history and task 003 remains blocked; do not retry task 003 or touch issues #52/#53/#54. Do not trigger Build App. LOGOS remains read-only.
- Keep this Code Full counter independent from Diskusi, Build App and Parent counters. This starter is 1/10 only in a genuinely new conversation. Owner messages count; assistant/tool activity does not. 8/10 = WARNING, 9/10 = TRANSFER REQUIRED, 10/10 = LIMIT REACHED and close the bounded request.
- Persist execution state to the authorized checkpoint/status/task evidence paths, commit and verify exact read-back. Never store private reasoning or verbatim transcripts.
- End every response with `PROMPT n/10 — STATUS`.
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
- `brain/operations/CHAT_TRANSFER.md` — complete active BUILD_APP_TASK and current task slots
- `brain/operations/CHAT_TRANSFER_PROMPTS.md` — canonical role starters
- `brain/memory/MEMORY_INDEX.md`
- `brain/memory/PROJECT_STATE.md`
- `brain/memory/HANDOVER.md`
- Canonical App specification and build/validation procedure
- App source, App-owned tests, Android/Gradle config, validation/build workflows, scripts and skills named by the live task/manifest
- `brain/registries/problems/README.md` and every unresolved record linked by the active Build App task.
- `docs/validation/APP_BUILD_NOTES.md`
- Determine the active task, issue event, trigger schema, source SHA, retry state and cycle cap from the live checkpoint and current Actions state. Never hardcode or revive a historical task/issue. Do not dispatch any work delegated to the existing Parent Eksekusi under the live DEC-BRAIN-023 package.

CONTINUE:
- Re-fetch live `main`, full recursive tree, current status and active checkpoint. Require `truncated=false`; consume only one live Child-local `BUILD_APP_TASK` in an authorized READY state. If the slot is NONE, COMPLETED, SUPERSEDED or BLOCKED with exhausted retries, do not dispatch or repeat a consumed trigger.
- Treat the exact active task packet—not historical tasks or this starter—as the authority for task ID, source SHA/tree, Source Validation run/job, trigger schema, `WRITE_OBJECTIVE`, `WRITE_SCOPE`, retry flag, failure record, repair marker and cycle cap.
- Before triggering, inspect open issues and Actions state for the exact task ID, title, marker and source SHA. Never reopen/reuse a consumed issue or create a duplicate after an event has been consumed. Use only the owner-authored issue or owner-only `workflow_dispatch` fallback explicitly permitted by the active task and available integration.
- Initial Build App requires terminal SUCCESS Source Validation provenance for the exact source SHA and its successful job. For a repair commit, require the same active task to be IN_PROGRESS, retry YES, an observed failing run/job/step, exact task marker, full commit-by-commit diff within exact `WRITE_SCOPE`, remaining declared cycle budget, and terminal Source Validation SUCCESS run/job on the exact repair SHA before packaging.
- Run the task's locked dependency, formatter, analyzer, test, Android Debug build, APK identity/QC, inventory and one-artifact upload/download/SHA/size/byte-for-byte round-trip gates. Keep Debug separate from Release.
- Release is permitted only when the same conversation has separate explicit owner authorization bound to the accepted task/source/artifact and the project has an existing approved Release path. Do not create a Release workflow or signing secret. The JE signed Release workflow is separate from Debug. It may be used only after full Debug acceptance and separate owner authorization; preserve the existing workflow, release identity, signing/certificate gates and exact artifact provenance. Do not upload to Play Store/Firebase or change signing secrets.
- The current DEC-BRAIN-023 Parent takeover assigns its named JE/LOGOS stages to the existing Parent Eksekusi. Do not duplicate or trigger any task delegated to that Parent package from a Child Build App chat.
- Keep this Build App counter independent from Diskusi, Code Full and Parent counters. This starter is 1/10 only in a genuinely new conversation. Owner messages count; assistant/tool activity does not. 8/10 = WARNING, 9/10 = TRANSFER REQUIRED, 10/10 = LIMIT REACHED and close the bounded request.
- Persist task state, exact run/job/step evidence, artifacts/checksums, blocker and next action in authorized canonical records; commit and verify read-back. Never store private reasoning or verbatim transcripts.
- End every response with `PROMPT n/10 — STATUS`.
~~~
