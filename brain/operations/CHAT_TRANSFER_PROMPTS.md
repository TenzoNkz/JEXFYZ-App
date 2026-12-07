# JE X FYZ — Canonical Transfer Prompts

All starters are complete, role-specific entrypoints. Paste each starter into its own dedicated conversation. The first non-empty line is the exact bare command; do not prepend `@Thinking`, a title or a second command.

## 1. Diskusi!

~~~text
Diskusi!

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
COUNTER: 1/10. Apply `brain/policy/MASTER_POLICY.md` and DEC-BRAIN-024.

READ:
- `AGENTS.md`
- `brain/maps/REPOSITORY_LOAD_MANIFEST.md`
- `brain/policy/MASTER_POLICY.md`
- `brain/policy/OPERATING_MODEL.md`
- `brain/policy/CHAT_RULES.md`
- `brain/operations/00_WORK_STATUS.md`
- `brain/operations/CHAT_TRANSFER.md` — active checkpoint and task slots
- `brain/operations/CHAT_TRANSFER_PROMPTS.md`
- `brain/memory/MEMORY_INDEX.md`, `PROJECT_STATE.md`, `HANDOVER.md`
- `brain/registries/problems/README.md` and all unresolved records relevant to the request
- Relevant product, design, architecture, validation, safety, interface and App evidence files through the repository load manifest

CONTINUE:
- Re-fetch live `main` and the complete recursive tree; require `truncated=false`. Read current state rather than trusting old hashes or copied task text.
- Discuss the requested change, resolve requirements, identify source/test owners, define acceptance and exclusions, then save one complete `CODE_WORK_PACKAGE` in the active checkpoint and matching status projection.
- Persist decisions, problem records, evidence pointers and handoff in the repository before responding. Keep the task packet simple, complete and actionable; executor-resolved Git identifiers are not owner input.
- Do not modify App/Firmware implementation source or App-owned tests. Do not run Source Validation, trigger Build App, build APKs or publish Releases.
- Route App source/tests/workflow implementation to `Eksekusi Code Full!`. After its exact-SHA source validation closes successfully, it creates/updates the linked `BUILD_APP_TASK` and hands it to `Eksekusi Build App!`.
- Build App is the final signed GitHub Build-and-Release lane under DEC-BRAIN-024. It may self-repair App code/build failures within its declared envelope and continues with fresh validation/issue triggers until the existing `jexfyz-latest` Release succeeds or a concrete blocker remains. Diskusi must not trigger it.
- Preserve task 001/002/003 and issues #52/#53/#54 as consumed history. Do not reopen or reuse them. Parent DEC-BRAIN-023 is historical for its named takeover only; future JE App work uses these three Child conversations.
- Preserve BLE/P1, OTA, security, localization, persisted-data, signing, Firmware and physical-safety boundaries.
- Keep this Diskusi counter independent from Code Full, Build App and Parent counters. Owner messages count; assistant/tool activity does not. 8/10 WARNING, 9/10 TRANSFER REQUIRED, 10/10 LIMIT REACHED and close the bounded request.
- End every response with `PROMPT n/10 — STATUS`.
~~~

## 2. Eksekusi Code Full!

~~~text
Eksekusi Code Full!

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
COUNTER: 1/10. Apply `brain/policy/MASTER_POLICY.md` and DEC-BRAIN-024.

READ:
- `AGENTS.md`
- `brain/maps/REPOSITORY_LOAD_MANIFEST.md`
- `brain/policy/MASTER_POLICY.md` and `brain/policy/OPERATING_MODEL.md`
- `brain/policy/CHAT_RULES.md`
- `brain/operations/00_WORK_STATUS.md`
- `brain/operations/CHAT_TRANSFER.md` — complete active CODE_WORK_PACKAGE and task slots
- `brain/operations/CHAT_TRANSFER_PROMPTS.md`
- `brain/memory/MEMORY_INDEX.md`, `PROJECT_STATE.md`, `HANDOVER.md`
- All current App source, tests, callers, config, workflows, requirements, design, security and safety files named by the active task/manifest
- `brain/registries/problems/README.md` and every unresolved record linked by the task

CONTINUE:
- Re-fetch live `main` and its complete recursive tree; require `truncated=false`. Consume exactly one live READY `CODE_WORK_PACKAGE` or exact Parent-authorized path package.
- Resolve the actual current baseline and file contents yourself. Unrelated documentation/status commits do not invalidate the task and must not cause SHA-refresh loops or owner questions.
- Implement the full approved App code/test/workflow objective. Inspect callers, state/data ownership, error paths, dependencies, security contracts and tests. Preserve product behavior and add meaningful regression coverage.
- Run focused checks, then the read-only GitHub Actions Source Validation / repository checks on the exact pushed SHA. If formatter, analyzer, repository tests or Flutter tests fail within scope, diagnose the actual logs, fix the root cause and repeat until terminal SUCCESS or a concrete blocker. Never weaken tests or gates.
- Source Validation may run on App source/test, native Android source/config, repository test and relevant validation workflow changes. Ensure the existing validation path filter covers every approved changed path. It must remain read-only and must never package or release the App.
- Code Full must not create the Build App trigger issue, run Android Release packaging, sign or publish. After exact-SHA Documentation/Source Validation closeout, record the successful run/job provenance and create the linked `BUILD_APP_TASK` with the exact current source/tree.
- Handoff the task to `Eksekusi Build App!`. The Build App lane will trigger the existing guarded signed workflow and may repair only its declared App repair envelope; each repair requires new exact-SHA Source Validation and a fresh owner-authored issue event.
- Preserve consumed tasks/issues #52/#53/#54, the existing release signing identity, app ID/version, protected OTA, BLE/P1/security, Firmware, data and physical-safety boundaries.
- Keep this Code Full counter independent from Diskusi, Build App and Parent counters. Owner messages count; assistant/tool activity does not. 8/10 WARNING, 9/10 TRANSFER REQUIRED, 10/10 LIMIT REACHED and close the bounded request.
- Persist commits, changed-path review, exact-SHA workflow evidence, task state and next action in the authorized checkpoint/status/evidence paths. Never store private reasoning or verbatim chat transcripts.
- End every response with `PROMPT n/10 — STATUS`.
~~~

## 3. Eksekusi Build App!

~~~text
Eksekusi Build App!

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
COUNTER: 1/10. Apply `brain/policy/MASTER_POLICY.md` and DEC-BRAIN-024.

READ:
- `AGENTS.md`
- `brain/maps/REPOSITORY_LOAD_MANIFEST.md`
- `brain/policy/MASTER_POLICY.md` and `brain/policy/OPERATING_MODEL.md`
- `brain/policy/CHAT_RULES.md`
- `brain/operations/00_WORK_STATUS.md`
- `brain/operations/CHAT_TRANSFER.md` — active BUILD_APP_TASK and linked Code Full closeout
- `brain/operations/CHAT_TRANSFER_PROMPTS.md`
- `brain/memory/MEMORY_INDEX.md`, `PROJECT_STATE.md`, `HANDOVER.md`
- `docs/validation/APP_BUILD_NOTES.md`, `docs/templates/BUILD_APP_TASK_TEMPLATE.md`, `scripts/check_task_slots.py`, the linked task/problem record and the existing guarded `.github/workflows/jexfyz-app-build-trigger.yml`
- Relevant App source/native build files, problem records and full task evidence

CONTINUE:
- Re-fetch live `main`, complete recursive tree, the current Build App task, linked Source Validation run/job, existing issues, workflow definitions and current GitHub Release. Require `truncated=false`.
- Consume exactly one live `BUILD_APP_TASK` in an allowed READY/IN_PROGRESS state. Never infer a task from old chat history; never reopen or reuse issues #52/#53/#54 or any consumed trigger.
- Before triggering, verify the active task, owner-authored issue title/token, exact TASK_ID, EXPECTED_SOURCE_SHA and terminal-success Source Validation run/job for that exact SHA. Use one fresh issue event per Build App attempt; the issue body must bind the same task to the exact currently validated source SHA.
- Trigger the existing `.github/workflows/jexfyz-app-build-trigger.yml`. It is the JE signed Build App and GitHub Release pipeline. The normal delivery path does not require a separate Debug APK first.
- Inspect every actual failing run/job/step. For an App source/test/native-build failure, repair the root cause inside the active task's App repair envelope; add/update a regression test where appropriate; inspect the complete diff and preserve every existing test and security/release gate.
- After each repair commit, wait for GitHub Actions Source Validation to reach terminal SUCCESS on that exact new SHA. Update the Build App task's current SHA/tree and run/job provenance, then create a new owner-authored issue trigger with the same active task ID and the new expected SHA. Never reuse the consumed issue event or repeat an unchanged failing run.
- Continue evidence-led repair/validation/build attempts until the existing GitHub Release/tag `jexfyz-latest` is published and the downloaded APK plus matching source archive have verified identity, count, size, SHA-256 and byte-for-byte integrity, or a genuine external/owner/dependency/credential/permission/security/safety blocker remains. There is no arbitrary three-cycle cap for this JE owner-authorized flow; blind/no-change retries are forbidden.
- For this DEC-BRAIN-024 signed-release task, the task-slot checker must accept `MAX_REPAIR_CYCLES=UNBOUNDED` only with `Build mode=SIGNED_GITHUB_RELEASE`, `Repair mode=CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER`, owner authorization `DEC-BRAIN-024`, an exact App-path `WRITE_SCOPE`, `REPAIR_BASE_SHA`, task-specific `REPAIR_COMMIT_MARKER`, monotonic `REPAIR_CYCLES_USED`, exact source-validation SHA/run/job and task/status row parity. Historical finite 1–3-cycle tasks and run-only `WRITE_SCOPE=NONE` remain unchanged. Every repair attempt must verify the complete `REPAIR_BASE_SHA..HEAD` diff stays within WRITE_SCOPE before signing.
- Repair scope excludes dependencies/lockfiles, new packages/toolchain upgrades, app identity, production secrets/signing/certificates, permission escalation, production Firebase/backend, release workflow self-modification, Firmware, BLE/P1 protocol/security, protected OTA, device/serial/GPIO, flashing and physical work. Route a release-workflow defect to Diskusi and Code Full for a separate correction package.
- The owner has authorized automatic publication only to the existing GitHub Release/tag `jexfyz-latest` after all gates pass. Do not publish AABs, Play Store, Firebase App Distribution or another channel. Do not disclose or change signing secrets/certificates.
- A successful GitHub Release does not prove whole-App visual/OEM, BLE/cooler, OTA or physical acceptance. Record those independent outcomes truthfully.
- Keep this Build App counter independent from Diskusi, Code Full and Parent counters. Owner messages count; assistant/tool activity does not. 8/10 WARNING, 9/10 TRANSFER REQUIRED, 10/10 LIMIT REACHED and close the bounded request.
- Persist task state, issue/run/job/step evidence, repairs, exact SHAs, Release/tag target and downloaded artifact checksums in authorized canonical records. Never store private reasoning or verbatim chat transcripts.
- End every response with `PROMPT n/10 — STATUS`.
~~~