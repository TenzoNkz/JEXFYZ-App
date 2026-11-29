<!-- ACTIVE_CHECKPOINT_START -->

## Active checkpoint — DISKUSI → CODE DISPATCH — WP-REPO-1 — BLOCKED — 2026-11-29

### Three-workspace synchronization contract

- **Diskusi is the planning and decision authority.** It defines task purpose, order, scope, constraints and acceptance criteria. The execution chats do not share transcripts; they must consume this checkpoint and current canonical notes.
- **Eksekusi Code command:** the owner sends only `@Thinking Eksekusi Code!`. No WP ID or additional wording is required. This command authorizes exactly one WP only when one unique Code WP is marked `READY_FOR_EXECUTION_COMMAND` below.
- **Eksekusi Build App command:** the owner sends only `@Thinking Eksekusi Build App!`. It authorizes exactly one task only when a separate `BUILD_APP_TASK` is marked `READY_FOR_BUILD_COMMAND`. No Build task is currently ready.
- If the required ready marker is absent or ambiguous, the execution chat must stop and return to Diskusi. It must not invent a task, infer intent from old chat text, or ask the owner to repeat details already stored here.
- After a Code WP completes, record its outcome and the next candidate as `DRAFT — DISKUSI DECISION REQUIRED`. Only Diskusi may promote one candidate to `READY_FOR_EXECUTION_COMMAND`.
- The three workspaces remain isolated: Diskusi handles decisions; Code handles one bounded implementation WP; Build App handles the guarded APK/QC/Release workflow only.

### Shared project-memory contract — owner requirement — 2026-11-29

- The canonical `TenzoNkz/JEXFYZ-App` repository on `main` is the single persistent shared project brain. The three chat transcripts are not shared and must never be treated as the handoff source.
- Every workspace loads `00_WORK_STATUS.md`, `MASTER_PROMPT.md`, this bounded checkpoint, `MEMORY_INDEX.md`, `PROJECT_STATE.md` and `HANDOVER.md` before continuing, then reads the relevant subject references and verifies live evidence.
- Diskusi persists decisions, scope, accepted/rejected alternatives, constraints and ready tasks. Code persists changed paths, commits, tests/CI, failures, blockers and next drafts. Build App persists every actual Build/Validation attempt, run/job, artifact/checksum and Release result in `APP_BUILD_REPORT.md`.
- Update the checkpoint and relevant subject note after each meaningful milestone. Refresh current-state/handover/index files only when their truth or role changes. Do not leave any durable project decision or result only in a chat.
- Save project knowledge, not raw transcript dumps. Never commit credentials, access tokens, signing keys, passwords or unrelated sensitive information. If repository access/read-back fails, report the memory synchronization blocker.
- The global status marker is event-driven and not a lock; serialize writes to `main` and re-fetch the latest HEAD before each change.

### Completed work retained

- **WP0–WP10 App rework:** COMPLETED. Validation Only #339 remains historical exact-SHA SUCCESS on `c6206989cb0e30c94578c95b4d9c13bde5d36d71`, 362/362 Flutter tests.
- **Build App #174:** COMPLETED / SUCCESS on immutable source `c1408fff0fae10bf6b98237c4485c2c5fb77c368`. No new Build is requested by this checkpoint.
- **WP-REPO-0 Documentation Cleanup:** COMPLETED. It consolidated active documentation, retained all four archive snapshots plus APP_BUILD_REPORT and CHANGELOG, verified all 139 tracked paths, and found no missing internal links. No executable source, tests, dependency, workflow, Firmware, BIN, BLE/P1, OTA or Release behavior changed.
- **Firmware V7.2 review:** static audit only; findings are recorded in FIRMWARE_NOTES.md, OTA_PROTECTION.md and BLE_APP_AUTH.md. No Firmware or OTA implementation was authorized or changed.

### Code work package — WP-REPO-1 — Repository Hygiene & Documentation CI

**Status: BLOCKED — NOT READY FOR EXECUTION.** The implementation scope below remains reserved, but no new Code command may proceed until Diskusi clears the mandatory repository-tree preflight blocker.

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


### Latest execution attempt — 2026-11-29T07:41:04.856+07:00 — BLOCKED BEFORE IMPLEMENTATION

- **Owner command:** `@Thinking Eksekusi Code!` — exactly one ready Code WP was identified: WP-REPO-1.
- **Outcome:** BLOCKED during mandatory startup/pre-flight. No WP implementation or acceptance test was started.
- **Blocking requirement:** the operating prompt requires a live recursive repository tree and an explicit `truncated` value before implementation. The connected GitHub toolset exposes repository metadata, file reads, commit metadata and status checks, but no tree-fetch/list-tree operation. The direct GitHub API tree endpoint was also inaccessible through the available web retrieval path.
- **Verified Git state:** `main` was the default branch; the latest commit was `fc476d0731297910576fff60840fc8b032d6036c`. Its only diff is the session-start update to `00_WORK_STATUS.md`. The previous repository inventory records 139 tracked blobs, but it cannot substitute for a fresh recursive tree response or establish the live `truncated` flag.
- **Tree verification:** NOT RUN / BLOCKED. Live path count, recursive tree contents and `truncated` status remain UNKNOWN.
- **Implementation:** NONE. No changes were made to `.gitignore`, `scripts/check_markdown_links.py`, `scripts/test_check_markdown_links.py` or `.github/workflows/documentation-validation.yml`. No implementation commit, Validation Only run or documentation-validation run was created.
- **External operations:** NONE. No Build App, Firmware/BIN, BLE/P1, OTA, Firebase production, signing, flashing or device operation occurred.
- **Resume condition:** Diskusi must provide a supported way to retrieve and verify the live recursive tree (including `truncated`) or explicitly revise the mandatory pre-flight procedure. Diskusi must then re-confirm the WP state before a fresh owner command.

### Build App task queue

- `BUILD_APP_TASK: NONE — NO BUILD REQUEST READY.`
- Build App #174 remains the latest recorded successful Release. Do not build, sign, publish or move tags unless Diskusi later records a specific `BUILD_APP_TASK` as `READY_FOR_BUILD_COMMAND`.

### Stop condition

WP-REPO-1 is blocked before implementation. No subsequent Code WP is selected or authorized. Execution must stop and return to Diskusi; only Diskusi may clear this blocker and later promote a Code WP to READY_FOR_EXECUTION_COMMAND.

<!-- ACTIVE_CHECKPOINT_END -->
