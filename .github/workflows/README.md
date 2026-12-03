# GitHub Actions Workflows

- jexfyz-app-validation.yml — read-only Flutter/Dart source validation.
- jexfyz-app-debug-build.yml — Child-task-gated, non-publishing Android Debug APK build, QC and artifact round-trip; contents: read only. Any repair requires exact task WRITE_OBJECTIVE/WRITE_SCOPE and a complete source-base diff check.
- jexfyz-app-build-trigger.yml — existing owner-triggered production signed-release workflow. Do not reuse it for Debug APK or ordinary validation.

All direct third-party actions must be pinned to verified full commit SHAs. Preserve exact-source, task-slot and artifact-integrity gates.

Parent Eksekusi is the source-implementation executor and must not trigger or run this App-build workflow. Debug build, QC and artifact handling remain in the separate Child Build App lane.
