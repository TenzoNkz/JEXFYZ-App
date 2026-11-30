# JE X FYZ Chat Rules

This file is a compatibility pointer. The canonical workflow, permissions and safety policy is MASTER_PROMPT.md. The recursive loading map is REPOSITORY_LOAD_MANIFEST.md. Current work and task authorization are in CHAT_TRANSFER.md and 00_WORK_STATUS.md.

JE has three separate conversations:
- Diskusi! may directly edit ordinary repository files and non-App/non-Firmware code, but not App or Firmware implementation source.
- Eksekusi Code Full! consumes only CODE_WORK_PACKAGE.
- Eksekusi Build App! consumes only BUILD_APP_TASK and repairs fixable in-scope failures iteratively until acceptance or a genuine blocker.

Code and App each have a separate complete single-message starter in CHAT_TRANSFER_PROMPTS.md. Send the matching executor starter once, without a separate command, task title or appended words. Only the Diskusi starter accepts extra owner context.

A READY Parent Brain package may authorize exact JE paths without a duplicate local task slot for those exact paths. The Parent package and local Master Prompt cannot be used to bypass JE's product, testing or safety requirements.

## Prompt counter

Every project conversation is limited to 10 owner/user messages. Count once per separately sent user message; do not count assistant replies or tool calls. The first message pasting a starter is 1/10. Every assistant response ends with `PROMPT n/10 — STATUS`; warn at 8, prepare transfer at 9, and close/hand off at 10. Each lane has a separate counter. See the final section of MASTER_PROMPT.md for the full protocol.
