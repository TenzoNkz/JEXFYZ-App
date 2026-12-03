# GitHub Actions Workflows

- jexfyz-app-validation.yml — read-only Flutter/Dart source validation.
- jexfyz-app-debug-build.yml — owner/task-gated, non-publishing Android Debug APK build, QC and artifact round-trip; contents: read only.
- jexfyz-app-build-trigger.yml — existing owner-triggered production signed-release workflow. Do not reuse it for Debug APK or ordinary validation.

All direct third-party actions must be pinned to verified full commit SHAs. Preserve exact-source, task-slot and artifact-integrity gates.
