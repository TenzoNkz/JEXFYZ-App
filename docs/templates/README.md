# Documentation Templates

- [CODE_WORK_PACKAGE_TEMPLATE.md](CODE_WORK_PACKAGE_TEMPLATE.md) — bounded implementation task packet.
- [BUILD_APP_TASK_TEMPLATE.md](BUILD_APP_TASK_TEMPLATE.md) — exact-SHA Flutter/Android build, QC and task-scoped WRITE_OBJECTIVE/WRITE_SCOPE repair task.

Keep templates generic. Current project authorization and evidence belong in the active checkpoint and work-status files, not in template defaults.

Build App tasks are Child-local. WRITE_SCOPE=NONE means run-only with zero repair cycles; otherwise the packet must enumerate exact paths and operations, a task marker and a bounded retry cap. Parent Eksekusi does not run App builds.
