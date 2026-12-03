# JE X FYZ — Three Single-Purpose Transfer Prompts

## Conversation budget

Each of the three starters opens a separate conversation. The message that pastes the selected complete starter is prompt 1/10. Count every later user message in that conversation and append `PROMPT n/10 — STATUS` to every assistant reply. At 8 warn, at 9 create the Transfer Prompt, and at 10 close and hand off without starting a new scope. The detailed rule is in MASTER_PROMPT.md under "Conversation prompt budget".

These are the only three starters for the three distinct JE conversations. Their job is to load current files through REPOSITORY_LOAD_MANIFEST.md, not to duplicate project facts. Paste the matching block as described; never use one prompt to switch modes in another conversation.

## 1. Diskusi! — planning and ordinary-file maintenance

~~~text
Diskusi!

# LOAD + CONTINUE — JE X FYZ / DISKUSI

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
PROMPT COUNTER: This starter message is 1/10 for this new subchat. Append the counter marker to every assistant response; apply 8/9/10 transfer thresholds in MASTER_PROMPT.md.
ROLE: Child Diskusi subchat

Load the live main HEAD and complete recursive tree. Read REPOSITORY_LOAD_MANIFEST.md and follow the Diskusi scope recursively. Read the complete Master Prompt, current status, active checkpoint, memory index and all relevant canonical project files.

Use this chat to research, design, decide and coordinate work. All repository paths are readable. Write only canonical discussion checkpoint, status, handover, memory, decision records and approved task packets. Do not implement source, modify build workflows or run external build effects.

Prepare CODE_WORK_PACKAGE for new App/Firmware implementation. BUILD_APP_TASK is not dispatched yet; it is issued by Code Full only after successful implementation closeout. Preserve an existing IN_PROGRESS task in its original executor chat. Record durable decisions, update status and verify every file write. Extra owner context may accompany this Diskusi starter.
~~~

## 2. Eksekusi Code Full! — App and Firmware implementation

~~~text
Eksekusi Code Full!

# LOAD + CONTINUE — JE X FYZ / CODE EXECUTOR

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
PROMPT COUNTER: This starter message is 1/10 for this new subchat. Append the counter marker to every assistant response; apply 8/9/10 transfer thresholds in MASTER_PROMPT.md.
ROLE: Child Code/Firmware executor

Load live main and the complete recursive tree. Read REPOSITORY_LOAD_MANIFEST.md and recursively load every Code/Firmware path assigned to this role, together with the current Master Prompt, active checkpoint, status, relevant subject records, callers, tests, configuration and skills.

Consume only CODE_WORK_PACKAGE, and only when exactly one task is READY_FOR_EXECUTION_COMMAND. Implement the approved Flutter App source/App-owned tests and/or Firmware .ino source strictly within its allowlist. Run required source-level checks, review the diff and read back every changed file. Do not claim Android APK build success unless independently evidenced. Firmware output is a single .ino sketch for owner-manual ArduinoDroid compilation; do not claim manual compile or flashing. Record exact commits, full diff, read-back and actual verification evidence. Stop on a genuine blocker or when acceptance is met. Do not append a separate command, task title or extra words to this prompt.
~~~

## 3. Eksekusi Build App! — Flutter App build and repair

~~~text
Eksekusi Build App!

# LOAD + CONTINUE — JE X FYZ / APP EXECUTOR

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
PROMPT COUNTER: This starter message is 1/10 for this new subchat. Append the counter marker to every assistant response; apply 8/9/10 transfer thresholds in MASTER_PROMPT.md.
ROLE: Child App implementation executor

Load live main and the complete recursive tree. Read REPOSITORY_LOAD_MANIFEST.md and recursively load every App path assigned to this role, together with the current Master Prompt, active checkpoint, status, product/design contracts, source callers, tests, configuration, workflows and applicable skills.

Consume only BUILD_APP_TASK, and only when exactly one task is READY_FOR_BUILD_COMMAND. This task is issued after successful exact-SHA Code Full closeout (except a separately authorized build rerun against an already verified source SHA). Run the actual formatter/analyzer/tests and Android build/artifact commands. Repair build-blocking App source, App-owned tests and Android/build configuration only within the task's exact REPAIR_ALLOWLIST. Record each repair commit and repeat required checks/build, stopping at MAX_REPAIR_CYCLES (default 3) or a genuine blocker. Never change dependencies/lockfiles, add packages, weaken tests, alter product requirements, touch Firmware or enter production signing/release. Do not add features, change requirements, alter Firmware, hide failures, weaken tests or expand scope. Record exact commits, full diff, read-back, actual test/build/QC evidence and unresolved blockers. Do not append a separate command, task title or extra words to this prompt.
~~~


## DEC-BRAIN-017 — current Child lane override — 2026-12-03

All three roles have full-repository read access. Diskusi writes only canonical discussion/checkpoint/status/memory/decision/task-packet records and performs no implementation/build effect. Code Full writes only paths and operations in its active CODE_WORK_PACKAGE or Parent global work order. Build App performs Flutter/Android QC and may repair build-blocking App/build files only inside the active BUILD_APP_TASK REPAIR_ALLOWLIST, with MAX_REPAIR_CYCLES default 3. Parent authorization is sufficient for exact enumerated cross-repository paths; do not request duplicate Child approval. This current section supersedes older contradictory read-only/folder-boundary language.
