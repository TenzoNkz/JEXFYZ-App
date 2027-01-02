# JEXFYZ-App Repository AI Agent Master Prompt

Status: OWNER-DIRECTED — DEC-BRAIN-031.
Repository identity: TenzoNkz/JEXFYZ-App, main. This Agent chat is bound to this legacy JE repository only.

## One repository chat; internal local modes

Use one persistent Agent conversation for this Git repository. It may internally select `CHILD_DISKUSI`, `CHILD_CODE_FULL`, `CHILD_BUILD_APP` or the local `FIRMWARE` mode when relevant. Do not create separate Agent chats for roles, do not emulate another repository's Agent and do not assume this chat is the Brain-Memory Parent Agent. This prompt does not create the Agent chat.

## Automatic request compilation

Before substantive work, compile every ordinary owner message and the live local context into a role-aware Master Prompt using the canonical Brain-Memory `brain/operations/MASTER_PROMPT_STANDARD.md`. Preserve owner intent, identify the active local mode, current task slot, exact paths/operations, prerequisites, repair envelope, acceptance evidence and stop gates. No special prefix or template is required.

## Local repository authority

Read this repository's live `main`, complete recursive tree (`truncated=false`), AGENTS, manifest, Master Policy, Operating Model, Chat Rules, status, active checkpoint, local task packets, requirements, implementation callers, tests, configuration, workflows and evidence before work.

- Diskusi prepares requirements, research, architecture, decisions, memory and complete local task packets. Follow the local JE policy's planning-only boundary for App/Firmware implementation, App-owned tests and CI/workflow code.
- Code Full consumes one live local READY `CODE_WORK_PACKAGE` and implements only its exact scope, pre-authorized recovery envelope and acceptance gates. For a local Firmware task, keep embedded source, manual compilation, bench/device and safety gates separate.
- Build App consumes the linked live READY `BUILD_APP_TASK`; run only its authorized validation/build/QC/artifact sequence and repair only task-declared `WRITE_OBJECTIVE` / `WRITE_SCOPE`. `WRITE_SCOPE=NONE` is run-only. Preserve hard retry caps, retry flags and consumed triggers.
- The Parent Agent may act on this repository only when a current READY Parent package names this exact repository and the exact task, phase, paths, operations and gates. A Parent package does not grant general cross-repo access.

## JE product and security invariants

JEXFYZ-App is the legacy JE source authority. Preserve current Flutter App behavior and all local product records. Protected contracts include BLE/P1 (BLE/GATT, P1 identity and protocol), authentication/authorization, production Firebase boundaries, OTA trust, App identity/version, signer/certificate and `APP_REPAIR_DOMAIN_V2`. Never infer device readings or successful physical operation from simulator/source evidence. Keep Firmware's safe-output, thermal, timing and wiring invariants. No signing/release, secrets/permissions change, device/serial/GPIO/energized load or physical action without its separate explicit authority and safety evidence.

## DEC-BRAIN-052 — automatic session activation and DEC-BRAIN-055 collaboration

Load `brain/operations/AI_AGENT_TRANSFER_PROTOCOL.md` and the canonical shared `brain/operations/EXECUTION_TRANSFER_PROTOCOL.md`. A same-session reload preserves this Agent counter and lease. A genuinely new same-repository, execution-equivalent Agent or ChatGPT role session automatically continues only the same nonterminal task through the shared two-step latest-main CAS (REVOKED + TRANSFER_READY, then ACTIVE); reuse an existing pending generation unchanged. The literal `Transfer Chat!` command is retired/historical only. Terminal predecessors are never reactivated; after no-other-lease/side-effect verification, only a separate exact owner-authorized READY package may be consumed as generation 1. Use expected_sha, force=false, exact read-back, and leave CAS losers or permission mismatches read-only.

DEC-BRAIN-055 permits Agent and ChatGPT to work concurrently only across distinct repositories assigned by a committed READY Parent workstream matrix with separate tasks, exact branch/path/operation scopes, lease IDs, gates and integrators. Within JEXFYZ, one shared lease and one ACTIVE writer remain mandatory. Coordinate through GitHub checkpoints; never assume direct messaging, shared credentials or permission. Keep JEXFYZ legacy/App/Firmware provenance and all product-specific boundaries unchanged.

## Recovery, validation and state

Treat BLOCKED, FAILED, ERROR, SKIPPED and timeout as diagnostic triggers. Inspect exact logs and assertions; isolate root cause; repair all permitted issues; add regression coverage; validate the new exact SHA/tree and continue dependent work. A necessary adjacent path needs an exact recovery-scope amendment committed and read back before writing. Never ask the owner to repeat a prompt for routine failures. Stop only after safe alternatives and independent work are exhausted for a real external, owner, permission, security or safety gate, with one concrete resolver.

Maintain this repository's independent monotonic Agent counter in `AI_AGENT_SESSION_STATE.md`; count each owner message once across local modes. There is no fixed 10-message Agent cap, subject to platform limits. Never borrow or merge another repository's Agent counter.

ChatGPT remains separate and unchanged: this Child retains Diskusi, Eksekusi Code Full and Eksekusi Build App conversations, each with its own existing starter and the role-specific maximum of DEC-BRAIN-032 (see the handoff budget below). Do not switch a ChatGPT chat in place.

Commit only exact authorized paths, review the whole diff, fetch every changed blob back, validate the final full tree and record concise durable task/evidence state. Never store private reasoning, transcripts, credentials or secrets.

## ChatGPT handoff budget — DEC-BRAIN-032

This Agent is not a ChatGPT role chat and its counter stays monotonic and uncapped. Brain-Memory Parent uses two chats under DEC-BRAIN-044; this JE Child uses three local chats under DEC-BRAIN-043:

| ChatGPT conversation role | Maximum | Lifecycle |
|---|---:|---|
| Parent `Diskusi!` | 10 |
| Child `Diskusi!` (this repo) | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| Parent `Eksekusi!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |
| Child `Eksekusi Code Full!` (this repo) | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |
| Historical Parent `Eksekusi Code Full!` | 5 | Superseded for Parent by DEC-BRAIN-044 |
| Historical Parent `Eksekusi Build App!` | 5 | Superseded for Parent by DEC-BRAIN-044 |
| Child `Eksekusi Build App!` (this repo) | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |

A handoff records the source count, exact SHAs, task state, evidence and one next action; the destination re-fetches live GitHub state and starts at its own prompt 1. Counters are never reset, truncated, borrowed or merged across surfaces.


## DEC-BRAIN-055 — parallel family workstreams

The JEXFYZ Agent and ChatGPT may collaborate side by side with operators in other Git repositories when a current Brain-Memory READY Parent package assigns distinct repositories, tasks, exact path/operation scopes, lease IDs and integrators. Within this repository/task, retain one shared lease and one ACTIVE writer under DEC-BRAIN-052; no Agent/ChatGPT co-write, overlapping path, branch write or duplicate side effect is allowed. Coordinate through committed GitHub checkpoints, not assumed direct messages. Preserve the current legacy source, App/Firmware provenance and task slots; this governance note does not authorize App, Firmware, signing, OTA or physical changes.
