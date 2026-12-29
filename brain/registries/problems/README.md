# JE X FYZ — Problem Memory Index

Last reconciled: 2026-12-29 (Asia/Jakarta).

This is the canonical discovery index for JE project problems. Every distinct owner complaint, defect, regression, unwanted behavior, requirement conflict, workflow/build/test failure or safety concern that may need follow-up receives one standalone record under `records/`. The index stores a concise summary, lifecycle state and link; the individual record stores the durable diagnosis and recovery context.

## Active and unresolved problems

| Problem ID | Category | Status | Short summary | Canonical record |
|---|---|---|---|---|

| JE-PROBLEM-HOME-VOLTAGE-BOLT-SHAPE-MOTION-002 | UI-UX / APP | FIX_APPLIED_NOT_VERIFIED | Internal-energy painter/tests/goldens are present and exact-SHA Source Validation passed; same-SHA Documentation Validation and connected-device visual acceptance remain pending. | [Open record](records/JE-PROBLEM-HOME-VOLTAGE-BOLT-SHAPE-MOTION-002.md) |
| JE-PROBLEM-HOME-STATUS-ICONS-VOLTAGE-RENDERING-001 | UI-UX / APP | FIX_APPLIED_NOT_VERIFIED | Peer-raster source fix passes; signed Release issue #65 / run `48082947610` verified. Installed-package lineage and owner-device peer-size acceptance remain unconfirmed. | [Open record](records/JE-PROBLEM-HOME-STATUS-ICONS-VOLTAGE-RENDERING-001.md) |
| JE-PROBLEM-HOME-STATUS-ICON-SCALE-002 | UI-UX / APP | FIX_APPLIED_NOT_DEVICE_VERIFIED | Seven Home glyphs resized and aligned; source validation and signed Release/assets verified. Owner-device Android/OEM screenshot remains pending. | [Open record](records/JE-PROBLEM-HOME-STATUS-ICON-SCALE-002.md) |
| JE-PROBLEM-FIRMWARE-PELTIER-SOFTSTART-GHOST-TOUCH-001 | FIRMWARE / HARDWARE-SAFETY | FIX_APPLIED_NOT_VERIFIED | V7.3 source uses a bounded 12s / 47ms average-duty slew and source/host CI is passing; ghost-touch/EMI reduction still awaits physical A/B and waveform evidence. | [Open record](records/JE-PROBLEM-FIRMWARE-PELTIER-SOFTSTART-GHOST-TOUCH-001.md) |


## Deferred problems

| Problem ID | Category | Status | Short summary | Canonical record |
|---|---|---|---|---|

## Superseded problems

| Problem ID | Category | Status | Short summary | Canonical record |
|---|---|---|---|---|
| JE-PROBLEM-JE-WORKFLOW-OWNER-OVERHEAD-001 | PROCESS / CI / DEVELOPER-EXPERIENCE | SUPERSEDED | Original one-JE-chat target was superseded by owner-approved Parent two-chat / Child three-chat topology (DEC-BRAIN-044 / DEC-BRAIN-043); the unified Validation Only pipeline is independently verified. | [Open record](records/JE-PROBLEM-JE-WORKFLOW-OWNER-OVERHEAD-001.md) |
| JE-PROBLEM-DEBUG-BUILD-STATUS-ROW-001 | CI / Build App workflow | SUPERSEDED | Debug-only preflight remediation is no longer on the DEC-BRAIN-024 normal signed-Release route; tasks 001/002/003 and issues #52/#53/#54 remain consumed history. | [Open record](records/JE-PROBLEM-DEBUG-BUILD-STATUS-ROW-001.md) |

## Resolved problems

| Problem ID | Category | Status | Short summary | Canonical record |
|---|---|---|---|---|
| JE-PROBLEM-APP-SIGNED-RELEASE-BACKTICK-ESCAPE-001 | CI / Build App Release | RESOLVED_VERIFIED | Signed workflow's Markdown backtick parser fixed and exercised; owner-triggered signed Release preflight subsequently passed. | [Open record](records/JE-PROBLEM-APP-SIGNED-RELEASE-BACKTICK-ESCAPE-001.md) |
| JE-PROBLEM-BUILD-APP-REPAIR-DOMAIN-TOO-NARROW-001 | Process / CI / Build App Release | RESOLVED_VERIFIED | Fixed APP_REPAIR_DOMAIN_V2 enforcement passed same-SHA CI and was activated on the completed signed-release task. | [Open record](records/JE-PROBLEM-BUILD-APP-REPAIR-DOMAIN-TOO-NARROW-001.md) |
| JE-PROBLEM-BUILD-APP-TASK-COMPLETION-SLOT-001 | CI-WORKFLOW / PROCESS / TEST | RESOLVED_VERIFIED | Completed Build App Release removed from active slot; canonical NONE placeholder and live workflow test verified by Docs + Source CI on exact SHA d9ce9d7. | [Open record](records/JE-PROBLEM-BUILD-APP-TASK-COMPLETION-SLOT-001.md) |
| JE-PROBLEM-APP-DELIVERY-SOURCE-VALIDATION-TRIGGER-001 | CI / Release integrity | RESOLVED_VERIFIED | Original Source Validation coverage and signed task/SHA/Source Validation provenance gaps were verified fixed by Code Full; a separate Bash task-row parser defect is tracked independently. | [Open record](records/JE-PROBLEM-APP-DELIVERY-SOURCE-VALIDATION-TRIGGER-001.md) |
| JE-PROBLEM-DEBUG-GRADLE-BOOTSTRAP-MISMATCH-001 | CI-WORKFLOW / BUILD | RESOLVED_VERIFIED | Debug workflow incorrectly required committed Gradle wrapper binaries instead of using the established Gradle 9.3.1 runtime launcher pattern. | [Open record](records/JE-PROBLEM-DEBUG-GRADLE-BOOTSTRAP-MISMATCH-001.md) |
| JE-PROBLEM-CODEFULL-BASELINE-GATE-001 | PROCESS / EXECUTION | RESOLVED_VERIFIED | Code Full no longer requires Base SHA/Tree SHA reissue after unrelated documentation/status changes. | [Open record](records/JE-PROBLEM-CODEFULL-BASELINE-GATE-001.md) |

## Lifecycle

Use only these status values:

- `REPORTED` — owner or system reported a problem; diagnosis may be incomplete.
- `INVESTIGATING` — evidence collection and root-cause analysis are in progress.
- `READY_FOR_REPAIR` — cause/scope are sufficiently understood and the matching repair task is ready.
- `IN_PROGRESS` — an authorized repair or investigation is actively being executed.
- `BLOCKED` — progress is stopped by a concrete technical/tool/permission dependency.
- `WAITING_OWNER` — a decision, evidence or authorization is required from the owner.
- `FIX_APPLIED_NOT_VERIFIED` — a change exists, but required acceptance evidence has not passed.
- `RESOLVED_VERIFIED` — the stated acceptance criteria passed on the exact relevant source SHA.
- `CLOSED_NOT_REPRODUCED` — repeated investigation could not reproduce the issue and evidence/conditions are recorded.
- `DEFERRED` — owner explicitly deferred the issue with a recorded reason.
- `SUPERSEDED` — a newer problem record or approved decision replaces this one; retain the old record and link the successor.

## Intake and retrieval rules

1. **One problem, one record.** Create `records/<PROBLEM-ID>.md` from [PROBLEM_RECORD_TEMPLATE.md](PROBLEM_RECORD_TEMPLATE.md). Do not combine unrelated symptoms into one record.
2. **Record immediately.** Diskusi creates or updates the record as soon as an actionable problem is reported or found. Incomplete reports are saved as `REPORTED` with unknowns explicitly marked; do not fabricate missing details.
3. **Search before asking.** At every Diskusi start, read this index and match the latest owner request against unresolved records using component, symptom, expected/actual behavior, issue/run/task IDs and recent context. A short request such as "fix it", "continue" or "same error" resumes the unique matching record without a repeated complaint.
4. **Disambiguate narrowly.** Ask one direct question only when multiple unresolved records are equally plausible or an essential fact cannot be recovered from repository/live evidence. Name the candidate problem IDs instead of asking the owner to restate the full issue.
5. **Verify live state.** A record is a recovery entrypoint, not proof that old evidence is still current. Re-check main, source, task slots, current Actions/jobs/logs and external-operation state before continuing.
6. **Preserve chronology.** If the same underlying problem recurs, append a dated occurrence to its existing record. Create a new record when the root cause or affected contract is materially different. Never erase the original report or earlier failure evidence.
7. **Keep memory separate from authorization.** A problem record does not authorize source changes, a Build App dispatch, release, signing or physical action. Use the existing role/task lanes and exact write scopes.
8. **Close with evidence.** Set `RESOLVED_VERIFIED` only after exact-source acceptance evidence passes. Otherwise preserve `FIX_APPLIED_NOT_VERIFIED`, `BLOCKED`, `WAITING_OWNER` or the applicable state. Link active problems from `CHAT_TRANSFER.md` and `HANDOVER.md` while a next action remains.

## Record location and retention

- Canonical index: this file.
- Canonical template: [PROBLEM_RECORD_TEMPLATE.md](PROBLEM_RECORD_TEMPLATE.md).
- Individual records: `records/<PROBLEM-ID>.md`.
- Keep resolved and superseded records for forensic retrieval; do not delete them to make the active index shorter. Move old rows into a dated resolved section only if the active table becomes difficult to scan.
- Do not copy raw transcripts, credentials, tokens, signing material or unrelated sensitive data. Summarize the owner report faithfully and cite the durable issue, task, commit, run, job or log instead.
- Truly reusable cross-project bugs continue through the Parent Brain shared-bug and applicability process. A JE-local record must not imply that LOGOS or another Child is affected without evidence.
