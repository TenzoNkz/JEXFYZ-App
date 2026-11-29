<!-- ACTIVE_CHECKPOINT_START -->

## Active checkpoint — DISKUSI → CODE DISPATCH — WP-REPO-1 — READY_FOR_EXECUTION_COMMAND — 2026-11-29

### Three-workspace synchronization contract

- **Diskusi is the planning and decision authority.** It defines task purpose, order, scope, constraints and acceptance criteria. The execution chats do not share transcripts; they must consume this checkpoint and current canonical notes.
- **Eksekusi Code command:** the owner sends only `@Thinking Eksekusi Code!`. No WP ID or additional wording is required. This command authorizes exactly one WP only when one unique Code WP is marked `READY_FOR_EXECUTION_COMMAND` below.
- **Eksekusi Build App command:** the owner sends only `@Thinking Eksekusi Build App!`. It authorizes exactly one task only when a separate `BUILD_APP_TASK` is marked `READY_FOR_BUILD_COMMAND`. No Build task is currently ready.
- If the required ready marker is absent or ambiguous, the execution chat must stop and return to Diskusi. It must not invent a task, infer intent from old chat text, or ask the owner to repeat details already stored here.
- After a Code WP completes, record its outcome and the next candidate as `DRAFT — DISKUSI DECISION REQUIRED`. Only Diskusi may promote one candidate to `READY_FOR_EXECUTION_COMMAND`.
- The three workspaces remain isolated: Diskusi handles decisions; Code handles one bounded implementation WP; Build App handles the guarded APK/QC/Release workflow only.

### Completed work retained

- **WP0–WP10 App rework:** COMPLETED. Validation Only #339 remains historical exact-SHA SUCCESS on `c6206989cb0e30c94578c95b4d9c13bde5d36d71`, 362/362 Flutter tests.
- **Build App #174:** COMPLETED / SUCCESS on immutable source `c1408fff0fae10bf6b98237c4485c2c5fb77c368`. No new Build is requested by this checkpoint.
- **WP-REPO-0 Documentation Cleanup:** COMPLETED. It consolidated active documentation, retained all four archive snapshots plus APP_BUILD_REPORT and CHANGELOG, verified all 139 tracked paths, and found no missing internal links. No executable source, tests, dependency, workflow, Firmware, BIN, BLE/P1, OTA or Release behavior changed.
- **Firmware V7.2 review:** static audit only; findings are recorded in FIRMWARE_NOTES.md, OTA_PROTECTION.md and BLE_APP_AUTH.md. No Firmware or OTA implementation was authorized or changed.

### Next Code work package — WP-REPO-1 — Repository Hygiene & Documentation CI

**Status: READY_FOR_EXECUTION_COMMAND.** The next `@Thinking Eksekusi Code!` command authorizes exactly this WP; do not require the owner to repeat its name or description.

**Objective:** establish a low-maintenance, deterministic repository hygiene gate for Markdown references and generated Kotlin/Gradle files, without changing App or Firmware runtime behavior.

**Allowed paths:**
- `.gitignore` — add only verified generated/local Kotlin/Gradle exclusions (including `.kotlin/`).
- `scripts/check_markdown_links.py` — new standard-library-only deterministic checker for repository-local Markdown links and heading fragments.
- `scripts/test_check_markdown_links.py` — new standard-library unit tests with valid-link, missing-file, missing-fragment and edge-case fixtures.
- `.github/workflows/documentation-validation.yml` — new read-only documentation-validation workflow on relevant changes to `main`.

**Required acceptance:**
1. The checker reports no missing internal targets or fragments across all tracked Markdown files in the current repository.
2. Unit tests prove valid links pass and missing file/fragment fixtures fail; links inside fenced code and external URL/mailto references are handled correctly.
3. The workflow uses least privilege (`contents: read`), a pinned checkout action, bounded timeout/concurrency, no secrets, no write permissions, and no Build/Release/Firmware/OTA side effects.
4. Workflow path filters include Markdown files, the checker, its tests and its own workflow. It must not modify or replace the existing Validation Only or guarded Build App workflows.
5. Review the entire diff, run the available local Python checks, verify workflow structure, commit/read back all paths, and inspect the resulting documentation-validation run on the exact commit. Clearly label any unavailable check as BLOCKED / NOT RUN.
6. Update this checkpoint, WORK STATUS and handover with actual results. Stop after WP-REPO-1; do not start any subsequent WP.

**Invariants and exclusions:**
- No App/Dart/Kotlin production source, tests, dependency versions, app identity, settings/database schema, BLE/P1 protocol/session/command ownership, native runtime behavior, Firmware source, BIN, Firebase production, OTA, signing, APK/Release, flashing or device operation.
- OTA and Firmware remain protected/frozen. No change to existing Build App or Validation Only semantics.
- Preserve APP_BUILD_REPORT.md, CHANGELOG.md, all archive snapshots and canonical safety/security contracts.

### Build App task queue

- `BUILD_APP_TASK: NONE — NO BUILD REQUEST READY.`
- Build App #174 remains the latest recorded successful Release. Do not build, sign, publish or move tags unless Diskusi later records a specific `BUILD_APP_TASK` as `READY_FOR_BUILD_COMMAND`.

### Stop condition

No task beyond WP-REPO-1 is authorized. Once it is complete or blocked, execution must stop and return to Diskusi for the next decision.

<!-- ACTIVE_CHECKPOINT_END --><!-- ACTIVE_CHECKPOINT_START -->

## Active checkpoint — CODE_FULL — WP-REPO-0 DOCUMENTATION CLEANUP — COMPLETED — 2026-11-29

- **Owner authorization:** exactly WP-REPO-0 was selected by the owner. This checkpoint closes only this work package; no subsequent WP is started or pre-authorized.
- **Repository:** TenzoNkz/JEXFYZ-App / `main`. Baseline: 185 recursive entries / 139 blobs / 46 tree nodes; `truncated=false`. The existing inventory contains 139 unique rows matching the 139 live blobs.
- **Documentation consolidation:** README, AGENTS, CHAT_RULES, MEMORY_INDEX, PROJECT_STATE, HANDOVER, BUILD_NOTES and SKILLS_INDEX are consolidated around canonical roles. This file contains the single active WP-REPO-0 checkpoint. REPOSITORY_UPGRADE_PLAN records the WP disposition; CHANGELOG has an append-only entry.
- **Build history:** APP_BUILD_REPORT.md remains the unchanged append-only Build/Validation ledger through Build #174. BUILD_NOTES now contains only the current package baseline and guarded procedure.
- **Retained evidence/contracts:** CHANGELOG.md and all four archive snapshots are retained. BLE_APP_AUTH.md, Firmware/thermal/power contracts, OTA_PROTECTION.md, OTA_REGRESSION_MEMORY.md, VOLTAGE_TRANSITION_MEMORY.md and firmware/FIRMWARE_TECHNICAL_REFERENCE.md remain present and unchanged.
- **Path/link impact:** no Markdown file was moved, renamed or deleted. Existing paths remain stable; internal links in the revised active documents were checked against the live tree. Exact counts and read-back evidence are recorded in REPOSITORY_UPGRADE_PLAN.md.
- **App/release boundary:** WP0–WP10 remains COMPLETED. Validation Only #339 remains SUCCESS on exact App/test SHA `c6206989cb0e30c94578c95b4d9c13bde5d36d71` (362/362). Build App #174 remains terminal SUCCESS on `c1408fff0fae10bf6b98237c4485c2c5fb77c368`. These are prior evidence, not new runs in WP-REPO-0.
- **Verification boundary:** Markdown-only maintenance. No App source, tests, dependencies, configuration, workflows, Firmware, BIN, P1 wire/security, OTA, Firebase production, APK, Release, signing, flashing or device operation changed or ran.
- **Next action:** WAITING_OWNER. Define one new bounded WP in the dedicated Diskusi workspace, then issue a fresh explicit command naming exactly one WP here. Stop until that command arrives.

<!-- ACTIVE_CHECKPOINT_END -->
