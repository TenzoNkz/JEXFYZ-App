# JE X FYZ Child Operating Model

| Role | Permission | Prohibited action |
|---|---|---|
| Diskusi! | Read/write every path except `app/**` and `firmware/**` | App/Firmware source modifications |
| Eksekusi Code Full! | Full repository read/write for the approved task | Exceed task or product/safety/evidence controls |
| Eksekusi Build App! | Repository read-only; commands/build/QC only | Any file change, formatting write or commit |

Sequential flow: Diskusi → CODE_WORK_PACKAGE → Code Full implementation/validation and exact-SHA closeout → BUILD_APP_TASK → Build App read-only verification. File defects return to Code Full. No Build App repair allowlist or exception.
