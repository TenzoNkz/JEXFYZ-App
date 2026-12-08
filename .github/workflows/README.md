# GitHub Actions Workflows

## Normal JE owner flow

- jexfyz-app-validation.yml — the single automatic quality gate on main. One job runs Flutter dependency resolution, Dart formatting, analyzer, the complete Flutter suite, repository Python tests, task-slot checks and Markdown link validation.
- jexfyz-app-build-trigger.yml — automatic signed Build/Release after a successful Validation Only workflow_run on main and a deliberate update to both active task records. It reads the task and revision from the repository; there is no owner issue or copied SHA.
- documentation-validation.yml — manual-only standalone documentation rerun. Normal changes are already checked in Validation Only; this workflow is not a second required gate.
- jexfyz-app-debug-build.yml — separate non-publishing Debug APK/QC workflow for a task that explicitly requests it. It does not publish a Release.

## Safety and provenance

All direct third-party actions remain pinned to verified full commit SHAs. Signed preflight verifies the successful validation workflow event/job, current main head, task state, source ancestry and protected V2 repair contract. The current source SHA remains an internal integrity check; the owner never needs to find, copy or compare it.

Keep least-privilege permissions, official signer/certificate checks, App identity, BLE/P1/OTA/Firmware security, matching source archive, exact Release/tag identity, asset count and downloaded-byte verification. No workflow is permission to perform device, serial, GPIO, flashing, OTA, actuator or physical operations.

Unrelated successful Validation Only events and events without a valid deliberate task/status handoff must remain no-ops. Do not reuse historical/consumed issues or treat them as current trigger inputs. The old owner-authored issue route is superseded by DEC-JE-026.
