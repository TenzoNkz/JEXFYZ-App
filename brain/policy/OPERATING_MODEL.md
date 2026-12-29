# JE X FYZ — Three-Workspace Operating Model

Last reconciled: 2026-12-21 (Asia/Jakarta). Authority: Parent decisions DEC-BRAIN-026 / DEC-BRAIN-027; preserve DEC-BRAIN-024 Release authority and APP_REPAIR_DOMAIN_V2 technical controls.

## Three dedicated Child workspaces — DEC-BRAIN-026 / DEC-BRAIN-027

Three separate conversations form JE's current Child workspace model, each with an independent starter and 10-owner-message counter:

1. Diskusi! — requirements, research, design decisions, durable memory and task preparation, plus direct non-App code maintenance (repository tooling, scripts, validators, generic tests, non-App CI/automation and Firmware source where local task/safety controls permit). It must not modify product App source, App-owned tests, App build/packaging/release configuration or App validation/build workflows, and never executes Build App.
2. Eksekusi Code Full! — consumes one live READY CODE_WORK_PACKAGE; implements and repairs only its exact allowlist and pre-authorized recovery envelope.
3. Eksekusi Build App! — consumes the linked READY BUILD_APP_TASK; performs Flutter/Android validation, Debug APK/QC and artifact verification. Repair is task-scoped; WRITE_SCOPE=NONE is run-only.

Every ordinary owner request is compiled internally into a role-aware Master Prompt using the canonical Parent Master Prompt Standard: https://github.com/TenzoNkz/Brain-Memory/blob/b5aa9cf2408fe07f9c8557e818c8761a66bf2b2b/brain/operations/MASTER_PROMPT_STANDARD.md. Preserve intent, exact source context, scope, invariants, autonomous recovery, acceptance and GitHub memory. Compilation never changes the active lane or adds authorization.

Brain-Memory Parent uses exactly two ChatGPT roles under DEC-BRAIN-044: Diskusi! and Eksekusi!. Parent Eksekusi handles App implementation/source validation and linked Build App phases together in one conversation and package. JE retains three separate local Child chats under DEC-BRAIN-043. The former DEC-JE-026 single-workspace route remains historical; JE's APP_REPAIR_DOMAIN_V2, signing/Release and product-safety controls remain binding. JE's former DEC-JE-026 single-workspace route is superseded for future work. Its legacy automation, signed Release authority, APP_REPAIR_DOMAIN_V2 and product-security/physical constraints remain independently binding.


## Unified validation contract

- Normal pushes to relevant App/Firmware source, tests, scripts, policies, project docs and operational records on main trigger Validation Only.
- The separate Documentation Validation workflow is manual-only for a deliberate standalone rerun. It is not an additional mandatory gate and does not create a second exact-SHA handoff.
- For a continuous signed-release task, source and documentation validation fields are internal aliases of the same unified run/job and the same source SHA. The checker rejects mismatched provenance.
- The signed Build App preflight independently confirms that the successful workflow event came from the repository owner on main, the run/job actually succeeded, the current main commit is the validated event SHA, an active Build App task exists, and any post-validation descendants are only the approved task metadata files. It then checks V2, task status, repair base, complete diff and protected release invariants.
- There is no owner-facing issue marker or EXPECTED_SOURCE_SHA. Build only starts from the successful validation workflow event and the deliberate checkpoint/status update. No issue is reused.

## V2 signed-release repair boundary

The continuous signed-release task retains WRITE_SCOPE=APP_REPAIR_DOMAIN_V2, MAX_REPAIR_CYCLES=UNBOUNDED and the original REPAIR_BASE_SHA. The checker and signed workflow enforce matching frozen allow/deny rules, per-commit markers, monotonic implementation repair count, protected-step manifests, pinned actions, least-privilege permissions, official certificate, App identity and exact artifact integrity. This is a fixed internal repair boundary, not unrestricted repository access.

A fixable in-domain failure is corrected autonomously in the active authorized execution workspace. There is no handback to another chat for a fixable, in-scope V2 failure. No manual issue creation or owner-pasted SHA/run/job identifier is used; GitHub provenance is executor-maintained. The owner does not create manual issues or paste SHA/run/job identifiers; GitHub provenance is executor-maintained. Firmware and protected device/security domains are not included in the App V2 envelope.

## Preserved safety and evidence limits

- Preserve BLE/P1 identity/protocol and telemetry truth, OTA certificate/security controls, persisted data, localization, permissions, App identity/version, signer/certificate, release policy and Firmware safe-output/thermal/timing behavior.
- Do not access secrets/private key material or rotate the production signer.
- No device/serial/GPIO, flashing, OTA execution, actuator, energized load or physical operation is implied.
- Flutter/CI evidence does not establish ArduinoDroid Firmware compilation/BIN identity, installed Android/OEM appearance, connected BLE, OTA or physical safety. Mark these NOT VERIFIED until actual corresponding evidence exists.
- A true blocker is a missing essential owner decision/authority, protected security/safety boundary, unavailable owner-controlled secret/certificate/permission or an actual external runner/network/service dependency. Routine fixable code/test/workflow/build failures are not blockers.

## Historical routing notes

The former Diskusi → Code Full → Build App handoffs and DEC-JE-026 one-conversation route are retained only as historical audit context. Future JE work follows the three independent Child workspaces adopted under DEC-BRAIN-026 / DEC-BRAIN-027: Diskusi!, Eksekusi Code Full! and Eksekusi Build App!. Their counters remain independent.


## Historical DEC-JE-026 execution contract — superseded for future owner routing

DEC-JE-026 previously described one owner-facing conversation and the Perbaiki! starter. That language remains immutable context for the completed one-conversation delivery automation. It is not the current ChatGPT workspace topology after Parent DEC-BRAIN-026 / DEC-BRAIN-027 adoption.

The historical signed-delivery guarantees remain: APP_REPAIR_DOMAIN_V2 is a frozen, fail-closed repair domain; the owner never creates manual issues or copies SHA identifiers; fixable App-delivery failures are not handed back to another chat. These release, source-validation, signer, ancestry, asset-integrity, and security gates remain effective even though the current owner routing is now three independent Child workspaces.

The owner does not create manual GitHub issues and does not paste SHA/tree/blob/run/job IDs. GitHub provenance is executor-maintained. Fixable, authorized failures are not handed back to another chat; only genuine external, owner, security, scope, or safety blockers stop execution.


## DEC-BRAIN-031 — JEXFYZ-App repository-scoped Agent

This repository has one independent Agent conversation with its own `AI_AGENT_MASTER_PROMPT.md`, `AI_AGENT_SESSION_STATE.md` and monotonic owner-message counter. Applicable Diskusi, Code Full, Build App and local Firmware modes are internal modes in this one local Agent chat; do not create role-based Agent subchats or emulate another repository. The Agent is confined to TenzoNkz/JEXFYZ-App. Parent work can enter this repository only through one exact current READY Parent package naming this repo and the exact task/phase/path/operation/gates. Preserve all local JE product, BLE/P1, OTA, `APP_REPAIR_DOMAIN_V2`, signer, Firmware and physical controls.

Initial Agent state is `CHAT_CREATED=false`, `SESSION_STATUS=NOT STARTED`, `PROMPT_COUNTER=0`, `ACTIVE_MODE=NONE`; this adoption does not create a chat. The local Agent counter has no fixed 10-message cap, counts owner messages once and remains subject to platform limits. ChatGPT still uses the three existing Child conversations and starters, with the role-specific counters of DEC-BRAIN-032: `Diskusi!` 10, `Eksekusi Code Full!` 5 and `Eksekusi Build App!` 5. DEC-BRAIN-030's single global Agent topology is superseded; its counter and cross-surface continuity rules remain.

## DEC-BRAIN-032 — role-specific ChatGPT prompt budgets

| ChatGPT conversation role | Maximum | Lifecycle |
|---|---:|---|
| `Diskusi!` | 10 | 1–7 NORMAL; 8 WARNING; 9 TRANSFER REQUIRED; 10 LIMIT REACHED / close |
| `Eksekusi Code Full!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |
| `Eksekusi Build App!` | 5 | 1–3 NORMAL; 4 WARNING / complete handoff; 5 LIMIT REACHED / close |

Each conversation keeps its own counter; adoption never resets, truncates or borrows one. The local Agent counter remains monotonic and uncapped. Task slots, repair envelopes, workflows, source/docs validation, signing/Release, Firmware, hardware and physical-safety gates are unchanged.


## DEC-BRAIN-043 — ChatGPT three-lane routing

The three independent Child ChatGPT chats remain `Diskusi!` (10), `Eksekusi Code Full!` (5) and `Eksekusi Build App!` (5). Code Full implements a live READY CODE_WORK_PACKAGE; Build App consumes its linked READY_BUILD_APP_TASK and repairs only task-authorized scope. Parent uses separate Code Full and Build App chats for the matching phases of one family-wide Parent package. The older Parent `Eksekusi!` chat, if still active on a consumed task, retains that task until closeout/handoff. The one Agent per repo and its internal modes/counter remain unchanged.
