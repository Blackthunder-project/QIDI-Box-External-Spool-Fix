# Test report — v0.2.0-beta (tested beta.2 executables)

Operator reports, December 12–13, 2026: one Plus 4, firmware 1.7.3, one Box. Previous installer preview with the byte-identical 2067-byte module (after local file synchronization). No independent hardware validation.

| Hardware test | Result |
|---|---|
| Original external-spool G-code starts, Box on | Reported PASS |
| Box heating control idle / during print | Reported PASS (switching) |
| Active drying blocks installer | PASS |
| Duplicate installation blocked, before and after reinstall | PASS |
| Lowercase confirmation rejected | PASS |
| Removal, config and module absent, Klipper ready | PASS |
| Installation, matching file, log, Klipper ready | PASS |
| Reinstalled module handles VT3=0 | PASS (log) |
| Full external spool print after reinstall | Operator reported PASS |
| Box physically off after restart | Operator reported PASS; inactive log observed |
| Normal Box print / automatic filament changes | Operator reported PASS |
| Actual heating/cooling quantitative validation | Not performed |
| New beta.2 installer on printer | PASS (install, uninstall, ready, matching module, four firmware hashes unchanged) |

## Local automated tests (beta.2)
Nine unittest methods passed, including multiple subcases: module matching/delegation, missing command, heater/idle checks, installation/removal and their simulated restart-failure rollback. The shell rollback tests use a substitute common.sh in temporary directories, not a real service or printer; real preflight and hardware recovery remain unverified. These tests are not thermal safety validation.

## Final hardware observations — December 13, 2026
Read-only checks passed (four hashes, four heater states, module equality, three shell syntax checks). Removal and reinstall succeeded, fresh activation was logged after 13:21:23, both services were active. Operator reported final prints successful. One initial restart displayed System abnormal; subsequent restarts succeeded; cause unconfirmed. No new internal errors were shown by the supplied filtered current Klipper log. No independent hardware, thermal safety, multi-Box, other firmware or hot-plug validation. Hardware rollback was not deliberately induced.

## Release verification
All nine local unittest methods rerun successfully; all three shell files pass bash -n. Executables are unchanged from beta.2.
