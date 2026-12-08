# JE X FYZ — Single-Workspace Chat Rules

Authority: DEC-JE-026 (2026-12-09), superseding future owner-facing lane switches and per-lane counters.

1. **One conversation only.** The owner stays in this JE project conversation for discussion, implementation, validation, build, release and follow-up. Do not ask them to switch to Diskusi, Code Full or Build App chats.
2. **One instruction.** A natural-language request or Perbaiki! is enough. Continue through all authorized steps, fixes and checks without another routine prompt.
3. **No manual IDs.** Never ask the owner to find, copy, compare or paste SHA/tree/blob IDs, Actions run/job IDs, task IDs, issue numbers or trigger markers. Resolve them from live GitHub data.
4. **No manual build issue.** The unified Validation Only workflow automatically starts the guarded signed release only after a successful workflow_run on main and a deliberate active-task metadata update. No issue is created/reopened by the owner.
5. **One validation gate.** Flutter formatter/analyzer/tests, repository tests, task-slot validation and Markdown links run in the same Validation Only workflow/job. The separate Documentation Validation workflow is manual-only and is not a second required gate.
6. **Keep provenance internal.** CI must still check the exact current source and ensure the APK is built from the validated revision. This is an automated integrity control, not an owner responsibility. Show raw IDs only when requested or necessary to explain a true blocker.
7. **Repair, do not bounce.** Fix formatter, analyzer, App/Firmware source/test, script, workflow, Android build and APP_REPAIR_DOMAIN_V2 failures within the approved bounded scope. Do not hand fixable failures to another chat or ask for a new command.
8. **Ask once only when necessary.** If an essential requirement, product choice, permission or safety authorization is missing, ask one short question. Do not ask for information already recorded.
9. **Keep the boundaries.** Preserve BLE/P1, OTA, data, localization, App identity/version, signing, security and Firmware safety. No device, serial, GPIO, flashing, OTA execution, actuator or physical operation by default.
10. **Report outcomes, not machinery.** State what changed, which gates passed, whether a signed APK/Release is available, link the verified artifact and identify only genuine residual blockers. Do not call unverified hardware/OEM behavior verified.
11. **One counter.** Only owner messages in this conversation increment PROMPT n/10. Tool/assistant activity does not. Retire separate Code Full and Build App counters for future work.
12. **Durable memory.** Update canonical problem, checkpoint, status, decision, handover and evidence records as required. Preserve history; do not store private reasoning or transcripts.

## Status language

- IN_PROGRESS: implementation or verification is underway.
- VALIDATION_FAILED: an actual check failed; inspect and fix it.
- WAITING_FOR_OWNER: only an essential decision/authorization is missing.
- BLOCKED_EXTERNAL: a concrete service/runner/credential/permission dependency prevents progress.
- RELEASE_VERIFIED: signed Release/tag and both downloaded assets have passed every gate.
- FIX_APPLIED_NOT_VERIFIED: source changed but required automated or physical evidence remains incomplete.
