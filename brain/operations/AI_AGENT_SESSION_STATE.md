# JEXFYZ-App AI Agent Session State

| Field | Value |
|---|---|
| Repository | TenzoNkz/JEXFYZ-App / main |
| Decision | DEC-BRAIN-031 |
| CHAT_CREATED | false |
| SESSION_STATUS | NOT STARTED |
| SESSION_LABEL | JEXFYZ_APP_LOCAL_AGENT |
| PROMPT_COUNTER | 0 |
| ACTIVE_MODE | NONE |
| Current objective | NONE |
| Active local tasks | Read live CODE_WORK_PACKAGE / BUILD_APP_TASK / Firmware task slots from current status/checkpoint; do not infer |
| Last verified repository main at setup | 97d6b58fb9f36aea783f088933c9f5fd2161e463 — re-fetch before use |

The first separately submitted owner message after the owner actually creates this JEXFYZ-App Agent chat becomes prompt 1. Count each owner message once across this repository's internal local modes. Assistant/tool activity and mode switches do not count. The counter is monotonic and has no fixed 10-message cap; platform context, usage, tool, runtime and permission limits remain binding.

This state belongs only to JEXFYZ-App. Do not borrow or update Parent or another Child Agent state. ChatGPT's three existing Child conversations retain their own independent maximum-10 counters.

## Session history

- NOT STARTED. This package has not created or claimed an Agent chat.


## DEC-BRAIN-055 — parallel family workstreams

The JEXFYZ Agent and ChatGPT may collaborate side by side with operators in other Git repositories when a current Brain-Memory READY Parent package assigns distinct repositories, tasks, exact path/operation scopes, lease IDs and integrators. Within this repository/task, retain one shared lease and one ACTIVE writer under DEC-BRAIN-052; no Agent/ChatGPT co-write, overlapping path, branch write or duplicate side effect is allowed. Coordinate through committed GitHub checkpoints, not assumed direct messages. Preserve the current legacy source, App/Firmware provenance and task slots; this governance note does not authorize App, Firmware, signing, OTA or physical changes.
