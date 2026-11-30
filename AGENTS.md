# JE X FYZ — Agent Entry

Read [BRAIN_MEMORY.md](BRAIN_MEMORY.md) first. Tenzo Brain-Memory supplies the shared engineering baseline; this repository's MASTER_PROMPT.md and subject documents remain authoritative for JE product and safety details.

## Mandatory startup
1. Read 00_WORK_STATUS.md and the active CHAT_TRANSFER.md checkpoint.
2. Read MASTER_PROMPT.md and BRAIN_MEMORY.md; inspect the pinned Brain and current Brain main revision.
3. Read MEMORY_INDEX.md, PROJECT_STATE.md, HANDOVER.md and relevant subject references.
4. Verify live main HEAD/tree and exact file SHAs before writing.
5. Load only relevant skills from SKILLS_INDEX.md; also consult shared bug/tool registries when relevant.

## Three dedicated subchats
- `Diskusi!` — its own planning/research subchat; may update documentation, memory, prompts, tooling and other non-App/non-Firmware paths, and prepares the two execution lanes.
- `Eksekusi Code!` — its own Code/Firmware subchat; consumes only `CODE_EXECUTION_TASK` marked READY_FOR_EXECUTION. It must not edit App source or App tests.
- `Eksekusi App!` — its own App subchat; consumes only `APP_EXECUTION_TASK` marked READY_FOR_EXECUTION. It must not edit Firmware source or Firmware tests.
- These are three separate chats, not three commands inside one conversation. A task spanning both implementation lanes is split into linked, ordered packages.
- Parent Brain's one-chat/two-mode topology applies only to Brain-Memory and is not inherited here.
- No subchat authorizes physical device operation, flashing, OTA, production, signing or publication without explicit task-specific approval.

## Shared Brain duties
Evaluate shared bugs, tools/plugins and reusable process discoveries across LOGOS S10. Store durable findings in Brain-Memory and verify each affected body's adoption. Do not import LOGOS-specific hardware/safety or JE-specific BLE/OTA assumptions into the other body.
