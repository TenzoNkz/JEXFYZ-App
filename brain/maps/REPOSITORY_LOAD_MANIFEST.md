# Repository Load Manifest — JE X FYZ

The owner has one project conversation. That conversation reads the complete recursive Git tree from live main and requires truncated=false. Load content progressively only after the full inventory is verified. Read the Master Policy, Operating Model, Chat Rules, current status/checkpoint, one starter, memory index, project state, handover, Parent integration, layout profile and relevant skills.

## Single JE workspace

Read all repository areas, source, tests, policies, docs, scripts, workflows, evidence and hardware/safety records. Always read brain/registries/problems/README.md, then every unresolved record matching the owner request or active task. Recover context from those records without asking the owner to repeat known symptoms.

The same conversation owns approved requirements, task scope, App/Firmware source and tests, repository tooling/workflows, CI diagnosis, signed App delivery and durable memory. Use CODE_WORK_PACKAGE / BUILD_APP_TASK only as internal scope/provenance records; they are not chat handoffs. Implement only the approved objective and protect all unrelated domains.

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
