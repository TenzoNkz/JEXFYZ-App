# JE X FYZ — Child Chat Rules

Authority: Parent DEC-BRAIN-026 / DEC-BRAIN-027 adopted 2026-12-11. Canonical Master Prompt specification: https://github.com/TenzoNkz/Brain-Memory/blob/b5aa9cf2408fe07f9c8557e818c8761a66bf2b2b/brain/operations/MASTER_PROMPT_STANDARD.md.

## Three separate conversations

1. Diskusi! — research, requirements, design, decisions, durable memory and task packets, and direct non-App code maintenance (repository tooling, scripts, validators, generic tests, non-App CI/automation and Firmware source if the task/local safety authority permits). It must not modify product App source, App-owned tests, App build/packaging/release config or App validation/build workflows; it never executes Build App and never overlaps a live execution writer.
2. Eksekusi Code Full! — consumes one exact READY CODE_WORK_PACKAGE; implements only its allowlist; adds/maintains regression coverage; runs exact-SHA source and documentation checks; autonomously repairs ordinary, evidence-backed in-scope failures.
3. Eksekusi Build App! — consumes the linked exact READY BUILD_APP_TASK; performs Flutter/Android validation, Debug APK build/QC and artifact verification. Repairs are only permitted under task-specific WRITE_OBJECTIVE / WRITE_SCOPE, marker, retry evidence and cycle budget. WRITE_SCOPE=NONE is run-only.

Each actual ChatGPT conversation has its own canonical starter and independent role-specific counter under DEC-BRAIN-032: `Diskusi!` 10 owner messages, `Eksekusi Code Full!` and `Eksekusi Build App!` 5. Assistant messages and tool calls do not count. A genuinely new conversation begins at 1/n; recovered chats use their own verified counter; never borrow another conversation's count.

## Automatic Master Prompt

Every ordinary owner request is compiled internally into a role-aware Master Prompt before substantive action. Use the live Parent standard and local JE product authority, preserve intent, define exact scope/invariants/acceptance, and do not switch lane or infer authorization. No special prefix or prompt template is required from the owner.

## Status language

- IN_PROGRESS: authorized implementation or verification is underway.
- VALIDATION_FAILED: an actual check failed; inspect logs and repair its evidenced cause inside scope.
- BLOCKED: concrete source, safety, permission or external dependency.
- WAITING_OWNER: an essential owner decision/authorization or physical evidence is missing.
- NOT RUN / NOT VERIFIED: no matching evidence exists.

## Preserved JE boundaries

Preserve BLE/P1 protocol and command semantics, official-App identity gap as NOT IMPLEMENTED until a trusted enrollment/backend/Firmware scheme passes, frozen OTA state machine, firmware safe-output/thermal/timing invariants, App identity/version, production signing identity, Release gates, data and permissions. No secret/private-key access, device/serial/GPIO operation, flashing, OTA execution, energized loads or physical tests are implied.

The former DEC-JE-026 single-workspace route is historical and superseded for future JE work. Its task/run/issue evidence, the current V2 signed-release authority, and all completed Release records remain immutable.


## Historical DEC-JE-026 execution contract — superseded for future owner routing

DEC-JE-026 previously described one owner-facing conversation and the Perbaiki! starter. That language remains immutable context for the completed one-conversation delivery automation. It is not the current ChatGPT workspace topology after Parent DEC-BRAIN-026 / DEC-BRAIN-027 adoption.

The historical signed-delivery guarantees remain: APP_REPAIR_DOMAIN_V2 is a frozen, fail-closed repair domain; the owner never creates manual issues or copies SHA identifiers; fixable App-delivery failures are not handed back to another chat. These release, source-validation, signer, ancestry, asset-integrity, and security gates remain effective even though the current owner routing is now three independent Child workspaces.

The owner does not need to open manual GitHub issues or paste SHA/tree/blob/run/job IDs. Routine in-scope failures are repaired in their assigned execution workspace and are not handed back to another chat. Protected APP_REPAIR_DOMAIN_V2, signer, release and physical-safety gates remain unchanged.

## DEC-BRAIN-031 — local JEXFYZ Agent entry

Use one Agent chat bound only to TenzoNkz/JEXFYZ-App with internal Diskusi, Code Full, Build App and local Firmware modes as applicable. Prompt/state: `brain/operations/AI_AGENT_MASTER_PROMPT.md` and `AI_AGENT_SESSION_STATE.md`. No role Agent subchats or cross-repository identity. Parent Agent delegation requires one exact READY Parent package. Brain-Memory Parent has exactly two ChatGPT conversations under DEC-BRAIN-044 (`Diskusi!` 10 / `Eksekusi!` 5). Each registered Child repository, including this repo, retains three separate local conversations under DEC-BRAIN-043 (`Diskusi!` 10 / `Eksekusi Code Full!` 5 / `Eksekusi Build App!` 5). Initial Agent state: CHAT_CREATED=false / NOT STARTED / 0 / NONE; no chat is created here.


## DEC-BRAIN-032 — role-specific ChatGPT prompt budgets

| ChatGPT conversation role | Maximum | Lifecycle |
|---|---:|---|
| `Diskusi!` | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| `Eksekusi Code Full!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |
| `Eksekusi Build App!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |

Counters are never reset, truncated or borrowed on adoption. An execution conversation verified below 5 keeps that count under the `n/5` denominator; one at or above 5 closes at the next safe response with a complete handoff. The local Agent counter stays monotonic and uncapped.


## DEC-BRAIN-043 — current Diskusi/code/build boundaries

Diskusi may write non-App code only; App source/App-owned tests/App build workflows are Code Full/Build App domains. Code Full consumes READY CODE_WORK_PACKAGE, implements exact paths and runs source/docs validation; Build App consumes the linked BUILD_APP_TASK and performs only authorized build/QC/artifact actions. Preserve active single-writer tasks, APP_REPAIR_DOMAIN_V2, signing, release, firmware, BLE/P1/OTA and physical-safety controls. Agent modes/counters are separate and unchanged.

## DEC-BRAIN-052 / DEC-BRAIN-055 — automatic activation and cross-repository collaboration

Canonical shared lease/CAS protocol: [Parent Execution Transfer Protocol](https://github.com/TenzoNkz/Brain-Memory/blob/main/brain/operations/EXECUTION_TRANSFER_PROTOCOL.md) (`brain/operations/EXECUTION_TRANSFER_PROTOCOL.md`).

The literal `Transfer Chat!` command is retired and historical only; never request, require or execute it. A same-session reload is idempotent. A genuinely new same-repository, execution-equivalent role session loading its canonical starter automatically rehydrates the same nonterminal task. If the lease is ACTIVE, fence the old generation as REVOKED + TRANSFER_READY(Gn+1) in the first latest-main CAS, then claim that pending generation ACTIVE in the second CAS. Reuse an existing TRANSFER_READY generation unchanged. Use exact expected_sha, force=false and read-back. A CAS loser or ambiguous/permission-mismatched holder remains read-only.

Terminal RELEASED/COMPLETED/FAILED/SUPERSEDED/BLOCKED tasks are never reactivated. Only after verifying no other ACTIVE/TRANSFER_READY lease or conflicting side effect exists may a separate exact owner-authorized READY package be consumed as a distinct generation-1 task. Preserve task IDs, phase, paths, counters, retries, consumed triggers and side-effect evidence. This is the required recovery procedure for unavailable/deleted chats; old source-side closeout is not required.

DEC-BRAIN-055 permits Agent and ChatGPT work to run simultaneously only across different repositories when a committed READY Parent workstream matrix assigns distinct repositories, tasks, branches, exact path/operation scopes, lease IDs, gates and integrators. Within this repository/task there is one shared lease and one ACTIVE writer. Do not co-write, overlap paths, compete on branch mutations, or duplicate builds, artifacts, Releases or external side effects. Coordinate through committed GitHub checkpoints; do not assume direct Agent messaging, shared credentials or permissions. Preserve all local role/counter, product, security and safety rules.


## Mandatory response footer — all Child ChatGPT conversations

Every assistant response in this Child repository's `Diskusi!`, `Eksekusi Code Full!` and `Eksekusi Build App!` conversations must end with these two routing lines:

```text
Next: <the correct next chat/action, naming this Child repository and role>
Prompt: n/10 — <STATUS>   # Diskusi!
Prompt: n/5 — <STATUS>    # Code Full! or Build App!
```

Use the actual owner-message count for that one local Child conversation only. Assistant replies/tool calls do not increment it. Diskusi: 1–7 NORMAL, 8 WARNING, 9 TRANSFER REQUIRED, 10 LIMIT REACHED/close. Execution: 1–3 NORMAL, 4 WARNING/complete handoff, 5 LIMIT REACHED/close. Do not reset, borrow or infer counters; use UNVERIFIED when the live count is not proven. Name the Parent role when the next action returns to Brain-Memory, and include the Child repository/role when the next action remains local. Parent topology is separate: Parent has only Diskusi! and Eksekusi!; Child retains these three local chats.
