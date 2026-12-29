# Repository Load Manifest — JE X FYZ

Fetch live main and the complete recursive Git tree; require truncated=false. Read `brain/operations/MASTER_PROMPT_STANDARD.md` (https://github.com/TenzoNkz/Brain-Memory/blob/b5aa9cf2408fe07f9c8557e818c8761a66bf2b2b/brain/operations/MASTER_PROMPT_STANDARD.md), the Parent Brain Master Prompt Standard, local AGENTS.md, Master Policy, Operating Model, Chat Rules, status/checkpoint, three canonical starters, memory index, project state, handover, Parent integration, relevant problem records, requirements, source, tests, workflows and product/safety evidence.

## Diskusi! — non-App code maintenance

Load the complete recursive tree plus product requirements, design, architecture, policy, memory, unresolved problem records, task templates and source dependencies. Diskusi may maintain non-App repository code: tooling, scripts, validators, generic tests, non-App workflows/automation and Firmware source only when the local task/safety controls permit. It must not write product App source, App-owned tests, App build/packaging/release configuration or App validation/build workflows; it never dispatches or executes Build App and must not overlap a live Code Full/Build App writer.

## Eksekusi Code Full!

Load the complete recursive tree and the active CODE_WORK_PACKAGE plus every caller/dependency/test/configuration/workflow and product/security/safety record needed for its exact scope. Implement and repair only the task or Parent-package allowlist. Revalidate current main, full diff, regression tests and exact SHA after every correction.

## Eksekusi Build App!

Load the complete recursive tree, linked READY BUILD_APP_TASK, App sources, Gradle/Android config, exact source validation evidence and guarded workflows. Run only the checks/build/QC/artifact operations named by the task. Minimum repairs are permitted only within exact WRITE_OBJECTIVE / WRITE_SCOPE, task marker, retry evidence and cycle budget. WRITE_SCOPE=NONE is run-only.


## Automated validation and delivery

- .github/workflows/jexfyz-app-validation.yml is the single automatic validation gate: locked Flutter deps, read-only formatter, analyzer, all Flutter tests, repository Python tests, task-slot checker and Markdown link validation.
- .github/workflows/documentation-validation.yml is manual-only; it is not a second mandatory handoff.
- .github/workflows/jexfyz-app-build-trigger.yml listens to successful Validation Only workflow_run events on main. It builds only when the validated commit deliberately updates both task metadata files and contains one valid active signed-release task. The owner never creates a trigger issue or supplies a SHA.
- The signed workflow validates current main, event/run/job success, exact source ancestry, task state and V2 domain before signing. A corrected task commit plus successful unified validation automatically continues the same repair task.
- Build pipeline evidence does not imply ArduinoDroid compilation, Firmware BIN identity, Android/OEM visual acceptance, BLE/OTA hardware runtime or physical safety.

## Protected contracts

Preserve App identity/version, official signer/certificate and release gates, Android permissions/exported components, production Firebase, persisted data, localization, BLE/P1 identity/protocol/security, protected OTA, Firmware safe-output/thermal/timing contracts and approved assets. No secret/private key reads or signer rotation.

No device/serial/GPIO access, flashing, OTA execution, actuator operation, energized load or physical testing is authorized by this workspace. Firmware source work does not establish ArduinoDroid compilation or hardware validation.

## Canonical structure

- app/: complete Flutter application and App-owned tests.
- firmware/: ESP32-C3 source and owner-operated Firmware handoff.
- brain/: policy, operations, memory, Parent integration and local registries.
- docs/: canonical specs and validation procedures.
- evidence/: exact-SHA reports.
- scripts/, tests/: repository tools and tests.
- .agents/skills/: canonical skills; .github/skills/: byte-identical mirrors.
- archive/: immutable historical records.

Git identifiers are resolved by the assistant. Before every write, re-fetch live main and target blob, use expected-head protection, review the full diff and read back exact content. All role and load guidance is subject to DEC-JE-026; former three-chat sections are historical only.


## DEC-BRAIN-031 — local Agent loading

Load `brain/operations/AI_AGENT_MASTER_PROMPT.md` and `AI_AGENT_SESSION_STATE.md` in addition to the full local task, source, test, workflow and evidence context. This Agent represents JEXFYZ-App only. Internal local modes do not create extra Agent chats. Parent delegation is valid only through an exact current READY Parent package naming this repository and the exact operations. Preserve all local task slots and product/security/safety gates. ChatGPT's three separate Child chats remain unchanged.


## DEC-BRAIN-043 — ChatGPT Diskusi non-App code authority

Diskusi may maintain non-App code only (repository tooling, scripts, validators, generic tests, non-App automation/CI and locally permitted Firmware source). App source, App-owned tests, App build configuration/workflows and all Build App operations remain excluded. Code Full owns the exact READY CODE_WORK_PACKAGE; Build App owns the linked READY_BUILD_APP_TASK. The three independent ChatGPT counters are 10/5/5; the separate repository Agent counter is unchanged.
