# JE X FYZ — Agent Entry

Load the complete recursive tree from live `main` (`truncated=false`). Read `brain/maps/REPOSITORY_LOAD_MANIFEST.md`, then the Master Policy, Operating Model, Chat Rules, current status/checkpoint, starters, memory index, project state, handover, Parent integration and skills index.

Diskusi must consult `brain/registries/problems/README.md` at every start, match short owner requests to unresolved problem records, and preserve each distinct problem in its own record. Never ask the owner to repeat information already stored in the repository.

## Three dedicated conversations

- **Diskusi!** — full-repository read; decision, discussion and durable memory/task-packet writes only. Maintain approved task packets, decisions, checkpoints, status and memory. Do not perform implementation or build operations.
- **Eksekusi Code Full!** — full-repository read; task-scoped implementation writes across any repository area explicitly included in its CODE_WORK_PACKAGE or global Parent work order.
- **Eksekusi Build App!** — Child-local build/QC/artifact executor for one READY BUILD_APP_TASK. It may make only minimum evidence-led repairs declared by exact task WRITE_OBJECTIVE/WRITE_SCOPE; WRITE_SCOPE=NONE is run-only. The Parent Eksekusi lane never runs App builds.

All three roles read the complete repository. Role capabilities are not blanket task authorization. Child Build App repair requires exact task WRITE_OBJECTIVE/WRITE_SCOPE and a task-declared retry cap. Every write requires exact live-main and target-blob verification, full diff review, read-back and evidence. Parent authorization for enumerated JE paths is the single cross-repository work order; no duplicate Child approval is required.

Preserve JE product, BLE/P1, OTA, Firmware, release/signing, security and physical-safety invariants. The production workflow `.github/workflows/jexfyz-app-build-trigger.yml` remains release-only and must never be used for routine Debug APK validation. No device, flashing, serial, GPIO, actuator or physical operation is implied by a CI result.

## DEC-BRAIN-021 — Child App delivery lifecycle


## DEC-BRAIN-021 — Child App delivery lifecycle, bounded self-repair and separate Release

- Keep exactly three independent Child conversations: Diskusi!, Eksekusi Code Full! and Eksekusi Build App!, each with its own 10-owner-prompt counter. Do not create a fourth Release chat.
- Preserve the sequence: approved Code Full implementation → source-quality CI only → terminal exact-SHA Source Validation SUCCESS → owner-triggered Child Build App → task-scoped self-repair when explicitly authorized → complete QC and one verified non-publishing APK artifact → a later, separately owner-authorized Release.
- Code Full pushes and Source Validation success never initiate Android packaging. Initial Build App entry remains the exact owner-authored issue or owner-only workflow_dispatch in the Child Build App lane. Ordinary pushes must be a no-op.
- A Build App repair continuation is accepted only for the same unique active BUILD_APP_TASK in IN_PROGRESS, REPAIR_RETRY_ENABLED=YES, a real failing run/job/step record, a task-specific commit marker, a remaining 1–3 cycle budget, and an exact complete-diff match to the task's MODIFY/ADD/DELETE WRITE_SCOPE. No wildcards, implicit directories, unlisted metadata or workflow self-writes are allowed. WRITE_SCOPE=NONE requires WRITE_OBJECTIVE=NONE and MAX_REPAIR_CYCLES=0.
- Before any Android packaging on a repair commit, the workflow must find and verify a terminal-success Source Validation run and successful job from .github/workflows/jexfyz-app-validation.yml for the exact pushed commit SHA; run/job provenance must not be inferred from the base-source packet. Initial owner-triggered runs must verify the task's exact source-validation run/job through the Actions API as well.
- Repair continuation must preserve the exact source ancestry/tree, current task identity, owner/branch restrictions, read-only token permissions, pinned actions, dependency/secret/signing boundaries, APK identity/QC and exactly-one artifact SHA/size/byte-for-byte round trip. No automatic retry loop or permission escalation.
- Release is a later stage in this same Child Build App conversation and needs separate explicit owner authorization bound to the completed task/source/artifact, version/tag, notes/channel and signing gates. The JE production signed Release workflow remains separate and unchanged. No Debug Build or Code Full event may publish a Release.
- Exclude dependency/lockfile and toolchain upgrades, secrets/signing, production publication, Firmware, BLE/P1, OTA, device/serial/GPIO, flashing and physical operations unless a separate owner decision explicitly authorizes them.


## DEC-BRAIN-024 — Current JE App routing override

Future JE X FYZ App work follows the canonical three Child lanes: Diskusi! owns requirements/decisions/task packets; Eksekusi Code Full! owns approved App source/tests and read-only Source Validation until exact-SHA success; Eksekusi Build App! owns signed Build App, evidence-led App repairs, exact-SHA revalidation and existing GitHub Release completion. Use the active `CODE_WORK_PACKAGE` / `BUILD_APP_TASK` in `brain/operations/CHAT_TRANSFER.md` and the complete role starters in `brain/operations/CHAT_TRANSFER_PROMPTS.md`. DEC-BRAIN-024 supersedes the earlier Parent Eksekusi takeover for future JE App work only; keep old Parent/task/issue/run history immutable. LOGOS is unaffected. No Release workflow modification or trigger is allowed until Code Full completes its exact approved package.