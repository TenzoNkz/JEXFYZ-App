## Current JE Child workspace model — DEC-BRAIN-026 / DEC-BRAIN-027 — 2026-12-11

JE has three independent Child conversations: Diskusi!, Eksekusi Code Full!, Eksekusi Build App!. Each has a dedicated starter and an independent role-specific counter under DEC-BRAIN-032: `Diskusi!` 10 owner messages, `Eksekusi Code Full!` and `Eksekusi Build App!` 5. Every ordinary request is compiled internally into a role-aware Master Prompt against `brain/operations/MASTER_PROMPT_STANDARD.md` (Parent standard b5aa9cf2408fe07f9c8557e818c8761a66bf2b2b). See AGENTS.md, CHAT_RULES.md, OPERATING_MODEL.md, CHAT_TRANSFER_PROMPTS.md and brain/integration/PARENT_BRAIN.md. Legacy DEC-JE-026 one-workspace wording is historical and superseded for future work; preserve its security/release and task evidence.

## Historical JE execution model — DEC-JE-026 single-workspace — superseded 2026-12-11

- One owner-facing JE conversation covers requirements, implementation, tests, workflow repair, unified validation, signed Release and follow-up. Future requests do not switch between Diskusi / Code Full / Build App chats.
- Unified Validation Only runs Flutter dependencies, formatter, analyzer, all Flutter tests, repository Python/task-slot tests and Markdown links in one run/job. Documentation Validation is optional/manual only.
- A successful workflow_run on main automatically starts the guarded signed Release when the validated commit deliberately updates both task records. No owner-created issue, copied SHA or manual workflow handoff.
- Git/Actions identifiers remain internal system provenance. Keep source ancestry/current-main checks, APP_REPAIR_DOMAIN_V2 and signing/release gates intact.
- Previous three-lane prompts/counters remain immutable history only. LOGOS S10 is unrelated.

# JE X FYZ / JE Cooler — Documentation Map & Retention Policy

## Current Home Voltage visual issue — 2026-12-08

- New shape/motion problem: `JE-PROBLEM-HOME-VOLTAGE-BOLT-SHAPE-MOTION-002` — READY_FOR_REPAIR; owner-approved classic angular bolt with internal energy flow. See `brain/registries/problems/records/JE-PROBLEM-HOME-VOLTAGE-BOLT-SHAPE-MOTION-002.md`.
- Live revalidation 2026-12-09: `main` HEAD `070ac53b3b258d4b50dc3a955662126a14011e6c`; recursive tree 363 entries, `truncated=false`; source/caller and focused painter/widget test references were inspected and the current five-path package remains READY. No App implementation or validation was performed in Diskusi.
- Active Code Work Package: `JE-APP-HOME-VOLTAGE-INNER-ENERGY-005` in `brain/operations/CHAT_TRANSFER.md`; exact five-path App allowlist, deterministic phase/golden acceptance and same-SHA Docs/Source gates.
- Previous peer-size source correction and linked signed Release are retained separately; issue #65 / run `48082947610` completed. The screenshot does not establish installed-package lineage or connected-state animation acceptance.


Last reconciled: 2026-12-09 (Asia/Jakarta).


## Current Firmware source and validation memory — 2026-12-08

- Sole active sketch: `firmware/sketches/JEXFYZ-V7.3/JEXFYZ-V7.3.ino`; `FW_VERSION="V7.3"`; blob `b891086129888ad79d7c510271dcca1c2c675187`.
- Duty-slew contract: 20 kHz / 8-bit PWM remains unchanged; nominal ramp 12,000 ms; at most one duty count per 47 ms; unsigned elapsed-time gate is rollover-safe; delayed iterations do not catch up. This limits average commanded-duty slew only, not switching-edge amplitude or measured peak current.
- Current references: `firmware/README.md`, `docs/architecture/FIRMWARE_NOTES.md`, `docs/architecture/FIRMWARE_TECHNICAL_REFERENCE.md`, `docs/safety/OTA_PROTECTION.md`, `docs/interfaces/BLE_APP_AUTH.md`, and `evidence/firmware/regressions/VOLTAGE_TRANSITION_MEMORY.md`. OTA and BLE security/protocol contracts are preserved.
- Current linked problem: `JE-PROBLEM-FIRMWARE-PELTIER-SOFTSTART-GHOST-TOUCH-001` — FIX_APPLIED_NOT_VERIFIED; hardware/physical symptom reduction awaits owner measurements.

## Current JE execution model — DEC-BRAIN-024 / DEC-JE-026 — 2026-12-09

Brain-Memory remains the Parent authority for enumerated cross-repository work orders; under DEC-JE-026, JE owner interaction now uses one conversation and local product authority. Diskusi owns requirements, decisions and complete task packets. Code Full consumes one exact READY `CODE_WORK_PACKAGE` and, from one initial owner command, completes its approved implementation, in-scope corrections and same-SHA Documentation/Source Validation without prompting for routine continuation. Only after exact-SHA closeout does it hand the linked task to Build App; Code Full never packages, signs or publishes. Build App owns the signed-release `BUILD_APP_TASK` and, under the active DEC-BRAIN-024 `APP_REPAIR_DOMAIN_V2`, repairs evidence-backed failures across the fixed App-delivery domain—including its own signed workflow—until the existing Release and downloaded assets verify or a genuine external/owner/protected blocker remains. Every repair retains exact task markers, cycle accounting, full diff enforcement, regression coverage, exact-SHA Source Validation and a fresh owner-authored issue. Historical finite scopes and `WRITE_SCOPE=NONE` run-only semantics remain unchanged. Preserve JE product, BLE/P1, OTA, Firmware, release/security and physical-safety contracts.

## Shared Brain integration — owner decision — 2026-11-30

**TenzoNkz/Brain-Memory is the global shared brain; this repository is the canonical JE X FYZ project body.** Earlier JE routing used `Diskusi!`, `Eksekusi Code Full!` and `Eksekusi Build App!`; DEC-JE-026 supersedes those owner-facing lane switches in favor of one JE conversation. Brain-Memory's wider Parent routing remains separate. GitHub is durable memory, but global reusable standards and project-specific product truth have separate canonical owners.

- Brain-Memory owns shared standards, bug/tool registries and reusable cross-project findings.
- JE X FYZ owns JE App/Firmware implementation, BLE/P1, OTA, product requirements/design, tests, release evidence and device validation.
- Every potentially shared bug/tool finding must be evaluated for LOGOS S10 applicability and written to Brain-Memory with source commit and evidence.
- A Brain update does not automatically modify this repository; pin and verify each adopted Brain revision in BRAIN_MEMORY.md.

### Core files to load for every subchat\n\n0. REPOSITORY_LOAD_MANIFEST.md — role-specific recursive folder scopes; read this first after confirming the live tree.

1. `00_WORK_STATUS.md` — latest interaction, mode, work item and external-operation status.
2. `BRAIN_MEMORY.md` — pinned global Brain revision and links to reusable standards, shared bug/tool registries and adoption rules.
3. `MASTER_PROMPT.md` — local authorization, safety, loading, memory and operating policy.
4. `CHAT_TRANSFER.md` — one bounded active checkpoint and one unified execution task slot.
5. `MEMORY_INDEX.md` — document authority, role and retention map.
6. `PROJECT_STATE.md` — current product/source/release/validation truth.
7. `HANDOVER.md` — immediate next action and blockers.
8. Relevant canonical subject notes plus live source/tests/Actions/Release evidence when required.
9. `brain/registries/problems/README.md` — JE problem-memory index. Diskusi reads unresolved records at every start; execution lanes read the record(s) linked by their active task.

### Durable memory ownership

- Owner decisions, requirements, task definitions, accepted/rejected options, invariants, risks, unresolved questions and ready-state changes: `CHAT_TRANSFER.md` plus the relevant subject note.
- Each distinct owner complaint, defect, regression, unwanted behavior, requirement conflict, workflow/build/test failure or safety concern: one standalone `brain/registries/problems/records/<problem-id>.md` file, discoverable from `brain/registries/problems/README.md`; link active items from `CHAT_TRANSFER.md` and `HANDOVER.md`.
- Current product, source, release and validation facts: `PROJECT_STATE.md`, corroborated by live repository evidence.
- Immediate next action: `HANDOVER.md`.
- Document map, authority, retention and evidence labels: `MEMORY_INDEX.md`.
- Code WP source changes, diffs, tests, CI, failures, static findings and file dispositions: relevant subject notes and `REPOSITORY_UPGRADE_PLAN.md`; record the bounded checkpoint in `CHAT_TRANSFER.md`.
- Build/Validation attempts, source SHAs, run/job IDs, gates, artifacts, checksums and Release/tag outcomes: append-only `APP_BUILD_REPORT.md`; current procedure/baseline in `BUILD_NOTES.md`.
- Dated project decisions and chronology: append-only `CHANGELOG.md`.
- Historical/forensic material: `archive/`, immutable unless the owner explicitly changes its retention rule.

### Rules

- Save project-relevant durable facts and outcomes; do not dump raw transcripts or duplicate full histories.
- Never commit credentials, passwords, signing keys, access tokens or unrelated private/sensitive data.
- Do not rely on assistant model memory as project truth. Reload live `main` at every new chat/interaction and after any handoff.
- Serialize writes to shared `main`; the global work-status marker is a pointer, not a lock. Verify each commit/read-back before another workspace consumes it.
- If a chat cannot access the repository, it must report the sync blocker and must not claim shared memory is current.

This section supersedes the legacy one-chat/two-mode consolidation. Historical reconciliation entries below remain unchanged as dated history and do not control current operations.

## Historical repository audit — WP-REPO-0 — 2026-11-29

- Live `main` inventory: 185 recursive entries / 139 blobs / 46 tree nodes; `truncated=false`.
- Historical audit baseline: 54 Markdown files with 12 canonical project skills and 12 synchronized mirrors. WP-AGENT-1 adds four canonical skills and four mirrors; the new live inventory and Documentation Validation scan must be re-verified by Code.
- The 139-row file inventory remains path-complete. No Markdown file was moved, renamed or deleted; all existing path-based references remain stable.
- Root entrypoints, state summaries and build procedure are consolidated around their canonical roles. Detailed Build chronology remains in APP_BUILD_REPORT.md; CHANGELOG.md remains append-only project history.
- APP_BUILD_REPORT.md, CHANGELOG.md, archive/*.md, Firmware/BLE/P1/safety contracts and all OTA references remain retained. Archive and protected contract files were not edited.

## WP-AGENT-1 — Codex tooling and Flutter skills — 2026-11-29

- Current pre-change baseline at 282106ce5a494c7ff6ac56f64160d90882590a60: 191 recursive entries / 144 blobs / 47 tree nodes; truncated=false. The tree contained 56 tracked Markdown files and 12 canonical skill / 12 mirror pairs; all 12 existing pairs had matching Git blob SHAs.
- WP-AGENT-1 adds exactly four canonical skills and four GitHub Copilot mirrors. The resulting catalogue is 16 canonical definitions and 16 mirrors; the expected current tracked Markdown inventory is 64 files. Final tree and Documentation Validation evidence are recorded in the active checkpoint.
- Added skills: flutter-design-polish, android-emulator-qa, patrol-native-e2e and flutter-golden-qa. Their content is governed by the existing Constitution, Visual Quality Gate and App contracts; no App runtime, tests, dependencies or Android configuration changed.
- CODEX_AGENT_TOOLING.md contains the verified pinned Codex plugin commits and exact commands. Plugin installation/Dart MCP are BLOCKED / NOT RUN because Codex CLI, Flutter and Dart are absent in this execution runtime. No unpinned installation was substituted.
- .dev/ is ignored for local EGM drafts. No draft or docs/designs/ proposal was committed; no fresh-context EGM review was claimed. Patrol and Alchemist remain conditional and uninstalled.
- No archive or protected product/safety document was edited.

## Authority order

The Problem Memory index is the discovery authority for JE-local incidents; each individual problem record owns its symptom, diagnosis, evidence, lifecycle and resume action. It supplements but does not replace the task checkpoint, live source or Parent Brain shared-bug register.

1. Owner's explicit requirements and decisions determine intent and authorization.
2. Live main source, tests, configuration, workflow, Actions/jobs/logs and Release/tag/artifacts establish implementation and release facts.
3. Canonical subject notes establish durable contracts and design intent, but current implementation must still be checked against source.
4. `BRAIN_MEMORY.md` pins the global reusable standards and shared bug/tool rules; `MASTER_PROMPT.md` defines JE-local permissions, safety and interaction lifecycle. `00_WORK_STATUS.md` records every JE interaction and external-operation state; it is event-driven, not a live heartbeat or lock.
5. `CHAT_TRANSFER.md` is the shared active task/checkpoint; `PROJECT_STATE.md` is current product/release truth; `HANDOVER.md` is the immediate next action; `MEMORY_INDEX.md` maps all canonical memory and retention.
6. Subject notes own detailed contracts. `CHANGELOG.md` and `APP_BUILD_REPORT.md` preserve dated decisions and Build/Validation evidence. `archive/*.md` is immutable forensic material and never current truth.

## Canonical file map

| File | Role / authority | Class | Retention |
|---|---|---|---|
| BRAIN_MEMORY.md | Pinned global Brain revision, shared bug/tool registries, common engineering rules and cross-project adoption contract | Active integration pointer | KEEP; update pin only after a verified adoption commit |
| brain/registries/problems/README.md | JE-local problem-memory index for owner complaints, defects, failures, status and links to one record per problem | Active problem index | KEEP current; every problem record must have one index entry; Diskusi reads unresolved entries on every start |
| brain/registries/problems/PROBLEM_RECORD_TEMPLATE.md | Required schema for a standalone problem record, evidence labels, lifecycle and resume instructions | Active record template | KEEP; update only when the canonical problem-memory fields or lifecycle changes |
| brain/registries/problems/records/*.md | One durable record per distinct JE problem, with symptom, reproduction, evidence, root cause, task links, status and next action | Problem evidence records | KEEP; preserve original report and chronology; mark resolved only with exact verified acceptance evidence |

| 00_WORK_STATUS.md | Single root-level snapshot for every JE project interaction, with separate SESSION STATUS, WORK STATUS and EXTERNAL OPERATION STATUS, timestamps, last milestone and next action | Active operational marker | KEEP one concise snapshot; open IN_PROGRESS for every project-related owner message, refresh on real milestones/state transitions and close with observed result; event-driven, not a live heartbeat/history ledger |
| README.md | Project entrypoint and navigation; links directly to the current work marker | Active index | KEEP; no duplicated build history |
| MASTER_PROMPT.md | Local authority for Diskusi!, Eksekusi Code Full! and Eksekusi Build App! subchats, scope, safety, loading, memory cadence, evidence and JE-specific protected contracts | Active operating policy | KEEP; global reusable rules are pinned through BRAIN_MEMORY.md |
| CHAT_RULES.md | Compatibility pointer to MASTER_PROMPT.md | Active pointer | KEEP while legacy links refer to it; do not duplicate rules |
| CHAT_TRANSFER_PROMPTS.md | One copy-ready Perbaiki! entrypoint for the single JE conversation; former three-lane prompts are historical | Active template set | KEEP one owner starter; MASTER_PROMPT and BRAIN_MEMORY remain the authority |
| CHAT_TRANSFER.md | One shared local checkpoint with independent CODE_WORK_PACKAGE and BUILD_APP_TASK dispatch slots for the matching subchats | Active checkpoint | KEEP concise/current; at most one READY task per lane; linked tasks when work crosses both lanes |
| REPOSITORY_UPGRADE_PLAN.md | Complete tracked-file inventory and rolling one-file-at-a-time upgrade/disposition register | Active governance register | KEEP; every tracked blob must have one row; update only after live tree refresh; do not turn it into session status/build history |
| MEMORY_INDEX.md | This authority map, file classification and retention policy | Active index | KEEP; update whenever Markdown structure changes |
| PROJECT_STATE.md | Current-only product/source/release/validation truth | Active state | KEEP below 100 lines; move build chronology to APP_BUILD_REPORT / CHANGELOG |
| HANDOVER.md | Immediate next action and nearest blockers | Active handover | KEEP short; no duplicate history |
| APP_NOTES.md | Current App behavior, BLE, telemetry, language and notification contracts | Active subject reference | KEEP; detailed implementation must match source |
| APP_PREBUILD_AUDIT.md | Rolling static pre-build audit, prioritized source risks, acceptance matrix and build-readiness decision | Active audit ledger | KEEP while the current source has open pre-build findings; update after each remediation pass and close only after verified acceptance |
| DESIGN_NOTES.md | Owner-approved screen-specific UI/design constraints and visual contracts | Active subject reference | KEEP; no build chronology |
| PRODUCT_DESIGN_CONSTITUTION.md | Cross-screen product-design intent, protected identity, design-system governance and anti-AI-slop principles | Active design reference | KEEP; do not override more specific owner-approved screen contracts |
| VISUAL_QUALITY_GATE.md | Evidence-based visual review, viewport/state matrix, accessibility checks and acceptance outcomes | Active quality standard | KEEP; visual acceptance is separate from build/test status |
| FIRMWARE_NOTES.md | Durable Firmware/hardware/safety requirements and user-reported evidence | Active subject reference | KEEP; distinguish implemented from requested |
| firmware/FIRMWARE_TECHNICAL_REFERENCE.md | Current Firmware architecture, pins, timing and safety invariants | Active technical reference | KEEP; prior-version history belongs in CHANGELOG |
| BLE_APP_AUTH.md | App-only BLE identity design and unimplemented blocker | Active security design | KEEP; never imply it is implemented |
| OTA_PROTECTION.md | Frozen OTA protocol, safety and authorization contract | Active protected reference | KEEP; read before any authorized OTA change |
| OTA_REGRESSION_MEMORY.md | OTA failure history, evidence limits and security trade-off | Incident reference | KEEP; preserve causal uncertainty |
| VOLTAGE_TRANSITION_MEMORY.md | Separate reset reports and Peltier/rail transition contract | Incident/contract reference | KEEP; keep separate incidents separate |
| BUILD_NOTES.md | Current guarded App Build/QC procedure | Active procedure | KEEP; no per-attempt history duplication |
| APP_BUILD_REPORT.md | Append-only App Build/QC attempt, failure, repair and artifact ledger | History ledger | KEEP; do not delete or rewrite old evidence |
| CHANGELOG.md | Dated project decisions and change chronology | History ledger | KEEP; append entries, never use as current truth |
| archive/ARTIFACT_REPO_NOTES_PRE_BIN_ONLY_2026-10-14.md | Pre-cleanup artifact-repository forensic snapshot | Immutable archive | KEEP IMMUTABLE |
| archive/LEGACY_NOTES_SNAPSHOT_2026-10-14.md | Verbatim pre-reorganization current-state/reference snapshot | Immutable archive | KEEP IMMUTABLE; contains stale historic claims |
| archive/LEGACY_TRANSFER_HISTORY_2026-10-14.md | Verbatim legacy prompt/rules/handover/changelog snapshot | Immutable archive | KEEP IMMUTABLE; never reuse its old prompts as current |
| archive/CHAT_TRANSFER_PRE_COMPACTION_2026-11-15.md | Verbatim snapshot of the 2026-11-15 rolling checkpoint before compaction | Immutable archive | KEEP IMMUTABLE; open only for historical forensic lookup, not routine chat loading |
| AGENTS.md | Cross-agent entrypoint that points to the Master Prompt and skill index | Active agent entry | KEEP short; do not duplicate policy |
| SKILLS_INDEX.md | Catalogue of portable project skills and capability boundaries | Active capability index | KEEP; update with skill additions/removals |
| CODEX_AGENT_TOOLING.md | Pinned Codex plugin sources, install/verification guide, project-specific tool constraints and deferred framework decisions | Active tooling reference | KEEP current; exact plugin commits must be verified before upgrade |
| THIRD_PARTY_NOTICES.md | Third-party source, author, license and adaptation attribution for agent tooling | Active attribution record | KEEP current whenever external skills/plugins are added, removed or adapted |
| .agents/skills/*/SKILL.md | Canonical repository skills for OpenAI Codex-compatible discovery (16 total after WP-AGENT-1) | Active skill library | KEEP one focused workflow per skill; load progressively |
| .github/skills/*/SKILL.md | Byte-identical GitHub Copilot mirrors; the `code-review` skill is eligible for Copilot code review use | Active skill mirrors | KEEP synchronized with `.agents/skills`; verify exact content equality |

## Reconciliation — 2026-11-24

- **Historical three-subchat routing — superseded by DEC-JE-026 on 2026-12-09:** earlier JE records used separate Diskusi!, Eksekusi Code Full! and Eksekusi Build App! conversations. Future JE owner work uses one project conversation; CODE_WORK_PACKAGE and BUILD_APP_TASK remain internal task records.
- **Workspace status routing:** current workspace values are `DISKUSI`, `EKSEKUSI_CODE` and `EKSEKUSI_APP`. Code and App use separate checkpoint slots; App build/QC belongs to the App lane when explicitly authorized.
- **Comment policy:** comments should explain non-obvious intent, invariants, units, ownership, ordering, safety gates and side effects. Do not mechanically comment every syntax line; stale/wrong comments must be corrected and kept synchronized with source.
- **Repository audit:** the live recursive tree has 140 entries, `truncated=false`, and 53 Markdown files (12 canonical skills, 12 Copilot mirrors, active root/subject docs, one Firmware technical reference and four immutable archives). All 12 canonical/mirror skill pairs were fetched and compared byte-for-byte; every pair matches. Active document relative links were checked; no actionable broken repository path was confirmed. Archive references remain immutable and may preserve their historical paths.
- **Durable state:** Build #167 / run `44510421466` / job `135512909555` remains the latest published package; APP_NOTES.md, APP_PREBUILD_AUDIT.md, DESIGN_NOTES.md, PROJECT_STATE.md and HANDOVER.md describe Build #167 with actual visual acceptance still NOT VERIFIED.
- **Comment-only Firmware correction:** `firmware/JEXFYZ-V7.2.ino` opening comment now says V7.2, matching the sketch filename and FW_VERSION. The source diff changes only this one comment line; no firmware compile/BIN/device operation was performed.

---

## Reconciliation — 2026-11-14

- Current verified App release is Build #162 / Actions run `43430275967` / source `6854d8eb58a5f077cbc99749a35d37a4f55b8efa`. `BUILD_NOTES.md` and `APP_NOTES.md` now identify it as current; older Build #159/pre-Build #162 snapshots remain historical.
- `DESIGN_NOTES.md` now identifies the Usage Statistics presentation contract as included in Build #162 with 188/188 hosted Flutter tests passed; physical screenshot/OEM acceptance remains separate.
- `APP_PREBUILD_AUDIT.md` keeps the current Build #162 success gate at the top and marks superseded pre-build/QC-pending snapshots as historical.
- `PROJECT_STATE.md` is condensed to a current-only summary under 100 lines. `APP_BUILD_REPORT.md`, `CHANGELOG.md` and immutable `archive/*.md` files remain retained; none were truncated, moved or deleted.
- Main's recursive tree at the start of this documentation pass contained 133 entries and 52 Markdown files, `truncated=false`. The 12 canonical `.agents/skills` and 12 `.github/skills` mirrors remain byte-identical. The earlier active-link audit found no actionable missing relative paths.
- The P1 workflow concurrency cancellation issue is now fixed in `.github/workflows/jexfyz-app-build-trigger.yml`; root `analysis_options.yaml` now enables the locked `flutter_lints 6.0.0` rule set. Post-activation analyzer diagnostics and a clean formatter baseline remain NOT RUN because the current runtime has no Dart/Flutter SDK. No formatter gate or non-publishing validation workflow was added. See `CHAT_TRANSFER.md`, `HANDOVER.md` and `APP_PREBUILD_AUDIT.md`.

---

## Markdown and skill-mirror audit — 2026-11-13

- Live recursive `main` tree at the start of this audit: **133 entries, not truncated; 88 blobs; 52 Markdown files**. The 52 Markdown files classify as 24 root-level policy/index/subject/checkpoint/ledger documents, 12 canonical `.agents/skills` definitions, 12 `.github/skills` mirrors, 1 Firmware technical reference and 3 immutable archives.
- All 12 canonical/mirror skill pairs were checked from the recursive tree; each pair has the same Git blob SHA. The active root-document and canonical-skill relative-link scan found no actionable missing paths.
- Some relative paths embedded in the three immutable archive snapshots point to files from their historical pre-cleanup context. Those historical references were not rewritten; archive content remains immutable by policy.
- No Markdown file was moved, renamed or deleted. Build ledgers and archive evidence remain intact.

## Markdown audit — 2026-11-07

- The recursive `main` tree was verified at **125 entries, not truncated, with 50 Markdown files** at commit `5d4940c2a0682ce1a312bcad1e7691afef0918d3` (2026-11-07, Asia/Jakarta). The 50 Markdown files classify as 45 active/index/subject/agent/skill documents, 2 history ledgers and 3 immutable archives. The 24 skill files form 12 canonical `.agents/skills` workflows plus 12 byte-identical `.github/skills` mirrors; all 12 pairs were fetched and compared successfully in the final audit.
- Every current Markdown file has one assigned role in the table above. No Markdown file was removed, renamed or moved in this cleanup.
- The archive files intentionally preserve stale and contradictory historical status. Never copy those statements into current notes without re-verifying the live repository.
- APP_BUILD_REPORT.md and CHANGELOG.md are large by design. Keep them out of the routine boot path; inspect only the latest relevant sections unless investigating history.
- Keep the Master Prompt as the sole rule source. README, CHAT_RULES, transfer prompts, PROJECT_STATE and HANDOVER should link to it rather than fork or repeat it.


- Codex repository skills are under `.agents/skills/`; GitHub Copilot repository skills are mirrored under `.github/skills/`. `AGENTS.md` is the cross-agent entrypoint. Current ChatGPT mobile/web must fetch the relevant private `SKILL.md` through GitHub tools rather than assume the repo files are auto-installed as ChatGPT skills.

## Fast chat-load path

1. Read `00_WORK_STATUS.md` first and open the incoming interaction as `IN_PROGRESS` for the correct workspace.
2. Read `MASTER_PROMPT.md` fully; it is the only operating and authorization ruleset.
3. Read exactly the bounded active checkpoint in `CHAT_TRANSFER.md`; use its ready task packet, not another chat's transcript.
4. Read `MEMORY_INDEX.md`, `PROJECT_STATE.md` and `HANDOVER.md` for shared memory roles, current truth and next action.
5. Read relevant canonical subject notes and inspect live source/tests/config/workflow/Actions/Release evidence required by the task.
6. Before closing, persist durable decisions/results/blockers in the canonical files defined above, verify read-back, update the status marker and leave one clear next action.
7. Open `archive/`, `APP_BUILD_REPORT.md` or `CHANGELOG.md` only for targeted historical investigation; Build App must consult the relevant latest ledger entry for any current Build task.

`archive/CHAT_TRANSFER_PRE_COMPACTION_2026-11-15.md` retains the exact pre-compaction 723-line checkpoint so history is not lost while routine chat boot stays small.

## Evidence labels

- CURRENT / VERIFIED — inspected live repository/API state.
- USER-REPORTED — reported by the owner, not independently observed.
- STATIC SOURCE CHECK — source/text/structure comparison only; no runtime execution implied.
- TESTED — the named test command actually ran and its result was observed.
- VERIFIED CI — a live workflow/job result matches the intended source SHA.
- SOURCE IMPLEMENTED / NOT RUN — code/test exists but validation did not run.
- BLOCKED — a concrete tool, permission, service, runner or owner action prevents progress.
- UNVERIFIED — evidence is unavailable.
- HYPOTHESIS — plausible but unproven.
- HISTORICAL / SUPERSEDED — applies to an earlier source/build only.
- NOT RELEASED — not proven to be included in the current published artifact.

## Non-negotiable product boundaries

- The protected known production reference remains App Build #124 plus Firmware V7.1; later published App builds and owner-reported field installation must be described separately.
- Preserve Android Gradle versionName Telegram @horizontalzzz.
- Preserve BLE P1 identifiers/protocol, authoritative telemetry, session synchronization, radio ownership, Touch synchronization and disconnected/unknown-value semantics.
- Preserve safe outputs, NTC protection, Peltier/selector/rail timing, cooperative millis() scheduling and stored-data compatibility.
- Do not add executable Firmware delay() or timing while() loops. Functional Firmware changes require FW_VERSION bump and matching filename; exactly one active versioned .ino.
- Before any specifically authorized OTA change, read OTA_PROTECTION.md, OTA_REGRESSION_MEMORY.md and the full live related source/tests. Do not add Firebase hash/signature requirements without explicit approval.
- Do not show a standalone Battery Protection Guard UI. BLE bonding plus SYNC_READY does not prove official App identity; BLE App-only authorization remains blocked/unimplemented.

## Cleanup policy

- Prefer editing the existing canonical owner file instead of creating a second document for the same topic.
- Before deleting/moving/renaming any file, search links and path-based references across Markdown, source, tests and workflows; then verify the resulting tree.
- Do not delete evidence only because it is old or large. Do not edit archive/*.md.
- Avoid embedding volatile source/blob fingerprints in general notes. Store artifact checksums and exact SHAs only where they provide release, test or forensic identity.
- On future changes, update this index in the same documentation task and verify all new paths.

## DEC-BRAIN-019 — Parent-led reset and task-scoped Child Build App
Parent Diskusi is global coordination for exact Parent package paths; Parent Eksekusi handles enumerated cross-repository implementation and does not perform App builds. Under DEC-JE-026, JE owner interaction is one conversation; internal App delivery still uses BUILD_APP_TASK and the fixed V2 repair domain. WRITE_SCOPE=NONE remains run-only.


Historical reference: DEC-BRAIN-024 / DEC-JE-026 records the former one owner-facing conversation and Perbaiki! automation model. It is superseded for future JE routing; preserve the former task/run/issue, APP_REPAIR_DOMAIN_V2 and signed Release evidence as history.
