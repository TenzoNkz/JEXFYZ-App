# JE X FYZ — Agent Entry

Load the complete recursive tree from live main and require truncated=false. Read brain/maps/REPOSITORY_LOAD_MANIFEST.md, the Master Policy, Operating Model, Chat Rules, current status/checkpoint, one owner starter, memory index, project state, handover, Parent integration and relevant skills. Always inspect matching unresolved problem records before diagnosing or resuming a short request.

## Current Child workspaces — DEC-BRAIN-026 / DEC-BRAIN-027

Brain-Memory Parent has exactly two ChatGPT roles under DEC-BRAIN-044: Diskusi! and Eksekusi!. This JE repository retains three separate local Child roles under DEC-BRAIN-043: Diskusi!, Eksekusi Code Full!, and Eksekusi Build App!. Parent Eksekusi handles App implementation and linked Build App phases together in one package/chat.

- Diskusi! owns requirements, investigation, planning, decisions, memory and task packets, and may directly maintain non-App code: repository tooling, scripts, validators, generic tests, non-App CI/automation and Firmware source when the local task/safety controls permit. It must not modify product App source, App-owned tests, App build/packaging/release configuration or App validation/build workflows, and it must not execute Build App. It may not take paths owned by an active Code Full/Build App executor.
- Eksekusi Code Full! consumes one live READY CODE_WORK_PACKAGE; it owns task-scoped Flutter App/App-owned tests, Firmware sketch implementation and exact repository/tooling work. It autonomously repairs routine evidence-backed failures inside the package's exact path/operation envelope.
- Eksekusi Build App! consumes its linked live READY BUILD_APP_TASK; it owns Flutter/Android validation, Debug APK/QC and artifact verification. It performs only evidence-backed repairs explicitly allowed by that task's exact WRITE_OBJECTIVE / WRITE_SCOPE; WRITE_SCOPE=NONE is run-only. Production Release remains a separately authorized JE lifecycle and must preserve the existing V2/signing controls.
- These are three separate ChatGPT conversations, each with its own starter and independent 10-owner-message counter. A starter or ordinary command does not itself create a task or grant scope. A current READY task is the only execution authority.
- Before substantive work, each role compiles ordinary owner language into an internal role-aware Master Prompt using the canonical Parent Master Prompt Standard: https://github.com/TenzoNkz/Brain-Memory/blob/b5aa9cf2408fe07f9c8557e818c8761a66bf2b2b/brain/operations/MASTER_PROMPT_STANDARD.md. The compiler preserves owner intent and never switches roles, expands a task allowlist or bypasses safety/effective permissions.
- DEC-JE-026's former one-conversation interaction model is superseded for future JE work by the Parent's owner-approved DEC-BRAIN-026/027 adoption. Its independent historical task/run/issue records remain immutable.


## Implementation and protection

- The one conversation may implement approved App/Firmware source and tests, repository tooling, scripts, workflows, docs and memory within the explicit task scope. Inspect current callers, contracts, tests and safety requirements first.
- Preserve App identity/version, official signer/certificate, protected permissions, production Firebase configuration, data, BLE/P1 identity/protocol/security, OTA security and Firmware safe-output/thermal/timing invariants.
- APP_REPAIR_DOMAIN_V2 remains the fixed, fail-closed signed App-delivery repair domain. It is not an unrestricted wildcard. Preserve the frozen classifier and all protected release checks.
- Never access or alter secret values/private signing keys or rotate the signer. Do not weaken or skip tests, validation, current-main/source provenance, workflow permissions, pinned actions, architecture/security checks, APK signing, source archive parity, tag identity or downloaded-byte verification.
- No device/serial/GPIO access, flashing, OTA execution, actuator operation, energized load or physical test is authorized by software-fix requests.
- A CI result does not prove ArduinoDroid compilation, Firmware BIN identity, installed Android/OEM visual behavior, BLE, OTA or physical acceptance. Mark these as unverified until the specific evidence exists.

## Git and evidence controls

- Preserve append-only main history. Before each write, re-fetch live main and target blobs; use expected-head protection. Review the full diff and read back every changed path after commit.
- The assistant resolves all Git identifiers. They are audit/CI provenance, never owner inputs.
- Keep one owner-message counter for this conversation. Retire separate Diskusi, Code Full and Build App owner counters and handoff prompts for future JE tasks.
- Preserve historical task/issue/run records. Never reopen or reuse consumed issue #52/#53/#54 or any other consumed event.
- Report real tests and CI only when evidence exists. Do not promote CI evidence into device/OEM/Firmware acceptance.

Historical DEC-BRAIN-021 / DEC-BRAIN-024 / DEC-JE-025 chat-lane instructions are superseded for future JE owner interaction by DEC-JE-026. The existing DEC-BRAIN-024 signed-release authority and V2 technical controls remain in force. LOGOS S10 is unrelated and unaffected.


## DEC-BRAIN-031 — JEXFYZ-App repository-scoped Agent

This repository has one independent Agent conversation with its own `AI_AGENT_MASTER_PROMPT.md`, `AI_AGENT_SESSION_STATE.md` and monotonic owner-message counter. Applicable Diskusi, Code Full, Build App and local Firmware modes are internal modes in this one local Agent chat; do not create role-based Agent subchats or emulate another repository. The Agent is confined to TenzoNkz/JEXFYZ-App. Parent work can enter this repository only through one exact current READY Parent package naming this repo and the exact task/phase/path/operation/gates. Preserve all local JE product, BLE/P1, OTA, `APP_REPAIR_DOMAIN_V2`, signer, Firmware and physical controls.

Initial Agent state is `CHAT_CREATED=false`, `SESSION_STATUS=NOT STARTED`, `PROMPT_COUNTER=0`, `ACTIVE_MODE=NONE`; this adoption does not create a chat. The local Agent counter has no fixed 10-message cap, counts owner messages once and remains subject to platform limits. ChatGPT still uses the three existing Child conversations and starters, with the role-specific counters of DEC-BRAIN-032: `Diskusi!` 10 owner messages, `Eksekusi Code Full!` 5 and `Eksekusi Build App!` 5. DEC-BRAIN-030's single global Agent topology is superseded; its counter and cross-surface continuity rules remain.

## DEC-BRAIN-032 — role-specific ChatGPT prompt budgets

| ChatGPT conversation role | Maximum | Lifecycle |
|---|---:|---|
| `Diskusi!` | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| `Eksekusi Code Full!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |
| `Eksekusi Build App!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |

Counters are independent per conversation and are never reset, truncated or borrowed on adoption. An execution conversation verified below 5 keeps that count under the `n/5` denominator; one at or above 5 closes at the next safe response with a complete handoff. The local Agent counter stays monotonic and uncapped. Only the ChatGPT prompt budget changes; JE product, BLE/P1, OTA, `APP_REPAIR_DOMAIN_V2`, signer, Release, Firmware and physical-safety controls are unchanged.


## DEC-BRAIN-043 — current ChatGPT three-lane route and Diskusi non-App code scope

Use three separate ChatGPT chats with exact starters in `brain/operations/CHAT_TRANSFER_PROMPTS.md`: `Diskusi!` (10), `Eksekusi Code Full!` (5), `Eksekusi Build App!` (5). Diskusi may edit non-App repository code only, with exact paths, evidence, tests and read-back; App source/App-owned tests/App build workflows and Build App operations are excluded. Code Full implements the READY CODE_WORK_PACKAGE and source-validates. Build App consumes the linked BUILD_APP_TASK. The current owner of an already-active task remains its sole writer. Preserve APP_REPAIR_DOMAIN_V2, signing, BLE/P1, OTA, Firmware and physical-safety gates. Repository-scoped Agent topology and counters under DEC-BRAIN-031 remain unchanged.
