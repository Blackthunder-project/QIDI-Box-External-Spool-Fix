# QIDI Box External Spool Fix

**v0.2.0-beta — public beta (same executable files as beta.2); unofficial and not approved by QIDI. Do not treat as a stable release.**

Workaround for `BOX_TEMP_SET VT3=0` causing `Unknown config object 'box_stepper  '` when an external spool is selected with a powered-on QIDI Box.

## Compatibility
Observed on one QIDI Plus 4, firmware **1.7.3** (operator confirmed), one QIDI Box, Klipper `v0.12.0-65-g96ab9069-dirty`, Python 3.7, ARM64. The four measured firmware file fingerprints are listed in `firmware.sha256`. Matching hashes are necessary for this installer, but not proof of full compatibility. The firmware version is confirmed manually, not detected automatically. Other models, firmware, multiple Boxes and custom firmware are unverified.

The 2067-byte `box_temp_fix.py` is byte-identical to the operator-tested module. It delegates other cases to the original command. When one Box is present, Box use is disabled, a single VT0–VT15 parameter equals `0`, its mapping is blank and the Box heater object exists, it requests a zero target for that heater. Concurrent drying may be interrupted. Thermal protection configuration is not changed, but full proprietary behavior and thermal safety are not independently validated.

## Installation and verification
If the identical fix is already installed and working, no reinstall is needed. Copy the extracted folder to `/home/mks` on the printer. From that folder, as `mks`, with Box powered on, printer idle/cool and all heating and drying off:

```sh
(cd /home/mks && sha256sum --strict -c /home/mks/QIDI-Box-External-Spool-Fix-v0.2.0-beta/firmware.sha256)
/home/mks/klippy-env/bin/python check_heaters.py http://127.0.0.1:7125

```

Adjust the folder path if necessary. Only after these checks pass and with physical supervision, run `bash install.sh` for a fresh installation. To remove an existing matching installation, run `bash uninstall.sh`. Confirm with uppercase `YES`. Both scripts create private backups and attempt rollback on restart failure. The installer refuses an existing module or section. The uninstaller removes the standalone config section and removes the module only when byte-identical; a differing module is left inactive. Never delete an unknown file. The installer is intentionally restricted to a powered-on single Box; powered-off printing was reported working after reboot on the tested machine. Do not disconnect a Box during printing.

Check fresh `BOX_TEMP_FIX:` log entries and `/printer/info` ready state. Follow TEST_REPORT.md. Stop on unexpected motion or heating. Do not bypass thermal protection. Do not deliberately induce a failure on the real printer to test rollback.

## Recovery
If a script reports failed recovery, retain its printed backup directory and stop using the printer. With the printer idle/cool, inspect the current configuration and immediate backup. Restore that backup's `printer.cfg` only if no unrelated settings have changed since the backup; if restoring a previously installed fix, ensure its matching module is present before restarting Klipper. If the printer cannot be made ready, seek qualified support. Firmware updates may invalidate or remove the fix. Never assume compatibility on a new firmware.

Do not publish private backups, printer configuration, credentials, device IDs, logs or proprietary binaries. See README_HU.md, TEST_REPORT.md and INSTALLER_TESTING.md.

## Known observation
One initial restart displayed “System abnormal”; subsequent restarts and printing succeeded. The cause was not established. Temporary Moonraker 503 errors were observed during service restarts, but causation is unconfirmed. Do not print if a warning persists, the printer is not ready, or the expected fresh activation log is absent with the Box powered on. A missing Box command at startup leaves the module inactive until a Klipper restart; hot-plug behavior is unverified.
