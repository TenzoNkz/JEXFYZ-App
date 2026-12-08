# JE X FYZ — Agent Entry

Load the complete recursive tree from live main and require truncated=false. Read brain/maps/REPOSITORY_LOAD_MANIFEST.md, the Master Policy, Operating Model, Chat Rules, current status/checkpoint, one owner starter, memory index, project state, handover, Parent integration and relevant skills. Always inspect matching unresolved problem records before diagnosing or resuming a short request.

## Current owner route — DEC-JE-026

- There is one owner-facing JE conversation. It owns discussion, requirements, task scope, implementation, tests, workflow repair, validation, signed build/release and result reporting.
- The owner can say Perbaiki!, Diskusi!, Lanjutkan! or describe the requested outcome naturally in the same conversation. These are not separate chat/workspace switches.
- Do not ask the owner to paste or reconcile commit/tree/blob SHA, Actions run/job ID, issue number, task marker, status field or build trigger. Resolve all identifiers and provenance directly from live GitHub.
- Internal CODE_WORK_PACKAGE and BUILD_APP_TASK records remain for clear scope, automation and audit. They do not require separate owner-facing executor chats.
- The unified Validation Only workflow runs Flutter dependencies, formatter, analyzer, complete Flutter tests, repository Python tests, task-slot checks and Markdown reference checks in one run/job. A successful validated task-record commit automatically starts the guarded signed release; no manually created issue is required.
- The signed pipeline autonomously verifies current main, the successful validation event, active task, source ancestry and fixed V2 repair scope before build/sign/publish. Any fixable in-scope failure is repaired in this same owner conversation and automatically revalidated.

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
