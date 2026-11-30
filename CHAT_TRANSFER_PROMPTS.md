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

Use this chat to research, design, decide, inspect and directly maintain ordinary repository files. You may edit documentation, notes, memory, prompts, indexes, task records, configuration, scripts, tooling, workflows, tests and non-App/non-Firmware code within owner scope. Do not edit App or Firmware implementation source.

Prepare or update the matching CODE_WORK_PACKAGE and/or BUILD_APP_TASK only when a real implementation task is defined. Keep the lanes separate. Record durable decisions, update status and verify every file write. Extra owner context may accompany this Diskusi starter.
~~~

## 2. Eksekusi Code Full! — repository Code and Firmware

~~~text
Eksekusi Code Full!

# LOAD + CONTINUE — JE X FYZ / CODE EXECUTOR

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
PROMPT COUNTER: This starter message is 1/10 for this new subchat. Append the counter marker to every assistant response; apply 8/9/10 transfer thresholds in MASTER_PROMPT.md.
ROLE: Child Code/Firmware executor

Load live main and the complete recursive tree. Read REPOSITORY_LOAD_MANIFEST.md and recursively load every Code/Firmware path assigned to this role, together with the current Master Prompt, active checkpoint, status, relevant subject records, callers, tests, configuration and skills.

Consume only CODE_WORK_PACKAGE, and only when exactly one task is READY_FOR_EXECUTION_COMMAND. Execute only its explicit allowlist and acceptance criteria. Repair fixable in-scope failures and rerun relevant checks; do not weaken tests, safety rules or scope. Preserve App-owned source/tests/configuration. Record exact commits, full diff, read-back and actual verification evidence. Stop on a genuine blocker or when acceptance is met. Do not append a separate command, task title or extra words to this prompt.
~~~

## 3. Eksekusi Build App! — Flutter App implementation

~~~text
Eksekusi Build App!

# LOAD + CONTINUE — JE X FYZ / APP EXECUTOR

REPOSITORY: TenzoNkz/JEXFYZ-App
BRANCH: main
PROMPT COUNTER: This starter message is 1/10 for this new subchat. Append the counter marker to every assistant response; apply 8/9/10 transfer thresholds in MASTER_PROMPT.md.
ROLE: Child App implementation executor

Load live main and the complete recursive tree. Read REPOSITORY_LOAD_MANIFEST.md and recursively load every App path assigned to this role, together with the current Master Prompt, active checkpoint, status, product/design contracts, source callers, tests, configuration, workflows and applicable skills.

Consume only BUILD_APP_TASK, and only when exactly one task is READY_FOR_BUILD_COMMAND. Implement the complete agreed App change to its acceptance criteria. When a fixable in-scope failure appears, diagnose it, repair it and rerun the relevant checks repeatedly until acceptance or a genuine blocker. Do not leave a fixable half-complete implementation, hide failures, weaken tests or expand scope. Preserve Firmware-owned source/contracts. Record exact commits, full diff, read-back, actual test/build/QC evidence and unresolved blockers. Do not append a separate command, task title or extra words to this prompt.
~~~
