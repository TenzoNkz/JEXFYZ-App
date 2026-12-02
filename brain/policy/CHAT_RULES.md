# JE X FYZ Chat Rules

This file is a compatibility pointer. The canonical workflow, permissions and safety policy is MASTER_PROMPT.md. The recursive loading map is REPOSITORY_LOAD_MANIFEST.md. Current work and task authorization are in CHAT_TRANSFER.md and 00_WORK_STATUS.md.

JE has three separate conversations:
- Diskusi! may directly edit in-scope ordinary repository files and non-App/non-Firmware code, but not App/Firmware implementation source or App-owned implementation/verification code.
- Eksekusi Code Full! consumes only CODE_WORK_PACKAGE and implements approved Flutter App code plus Firmware .ino source.
- After successful Code Full closeout, Eksekusi Code Full! issues BUILD_APP_TASK for the App build/QC lane.
- Eksekusi Build App! consumes only BUILD_APP_TASK, runs the actual build and repairs fixable App-only failures within its explicit repair allowlist until acceptance or a genuine blocker.
- Firmware is a single .ino deliverable for manual owner compilation in ArduinoDroid; ChatGPT must not claim that manual compilation or flashing occurred.

Code and App each have a separate complete single-message starter in CHAT_TRANSFER_PROMPTS.md. Send the matching executor starter once, without a separate command, task title or appended words. Only the Diskusi starter accepts extra owner context.

A READY Parent Brain package may authorize exact JE paths without a duplicate local task slot for those exact paths. The Parent package and local Master Prompt cannot be used to bypass JE's product, testing or safety requirements.

## Prompt counter

Every project conversation is limited to 10 owner/user messages. Count once per separately sent user message; do not count assistant replies or tool calls. The first message pasting a starter is 1/10. Every assistant response ends with `PROMPT n/10 — STATUS`; warn at 8, prepare transfer at 9, and close/hand off at 10. Each lane has a separate counter. See the final section of MASTER_PROMPT.md for the full protocol.


## Owner-mandated role and hygiene override — 2026-12-02

This current owner-approved rule supersedes any conflicting earlier wording.

- Diskusi may edit all repository paths except `app/**` and `firmware/**`.
- Code Full has full repository read/write for the approved task; task objective, product requirements, safety boundaries and evidence gates remain binding.
- Build App is strictly repository read-only. It executes commands/build/QC only and MUST NOT create, edit, delete, move, format-in-place or commit any file. Every file defect returns to Code Full. No repair exception or allowlist.
- The common Parent/JE/LOGOS root skeleton and equivalent relative paths are defined by `docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md`.
- New/modified text uses UTF-8 without BOM, LF, one final newline, consistent Markdown indentation/headings/tables and no trailing whitespace.
