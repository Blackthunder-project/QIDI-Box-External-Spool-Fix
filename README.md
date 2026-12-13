# QIDI Box External Spool Fix

## Current Release

[![Release](https://img.shields.io/badge/Release-v0.2.0--beta-orange)](https://github.com/Blackthunder-project/QIDI-Box-External-Spool-Fix/releases/tag/v0.2.0-beta)
[![Tests](https://github.com/Blackthunder-project/QIDI-Box-External-Spool-Fix/actions/workflows/tests.yml/badge.svg?branch=beta)](https://github.com/Blackthunder-project/QIDI-Box-External-Spool-Fix/actions)
![License](https://img.shields.io/badge/License-MIT-green)
![Firmware](https://img.shields.io/badge/QIDI%20Firmware-1.7.3-blue)

### Download

[Download v0.2.0-beta installer package](https://github.com/Blackthunder-project/QIDI-Box-External-Spool-Fix/releases/tag/v0.2.0-beta)

[View current beta source code](https://github.com/Blackthunder-project/QIDI-Box-External-Spool-Fix/tree/beta)

### Current features

- Automatic installation and uninstallation
- Automatic configuration backups
- SHA256 firmware compatibility checks
- Heater and printer idle-state checks
- Automatic rollback attempts
- GitHub Actions: 9/9 automated tests passed
- English and Hungarian documentation

### Compatibility

- Printer: QIDI Plus 4
- Official firmware: 1.7.3
- QIDI Boxes: Single unit

**Experimental beta - not a stable release.**

Tested on one physical printer.
Independent thermal safety validation has not been performed.

The main branch contains the earlier development version.
Use the release link above for the current beta.

---


**v0.1.0-beta — experimental, unofficial, not approved by QIDI.**

A workaround for `Internal error on command: BOX_TEMP_SET` and `Unknown config object 'box_stepper  '` when using an external spool with a powered-on QIDI Box.

## Scope
Observed on one QIDI Plus 4 with one Box, Klipper `v0.12.0-65-g96ab9069-dirty`. Exact QIDI firmware version not yet documented. No other printer or firmware is claimed compatible.

The original command is retained for other cases. For a single `VTn=0` parameter, disabled Box, one connected Box, blank string mapping, and existing Box heater object, the module requests a zero target for `heater_box1`. It does not change thermal protection configuration. The proprietary command's complete behavior is unknown; this workaround is not a safety certification. A concurrent drying session may be stopped by the zero target. The module uses internal Klipper APIs and may break on updates.

## Installation (manual, for experienced testers only)
Do not install while printing or drying. Keep a working backup and physical access. Until all tests pass, prefer the existing workaround of powering off the Box before starting the printer for external-spool printing. Do not disconnect a Box during printing.

1. Copy `box_temp_fix.py` to your computer. In PowerShell, from that folder, run `scp box_temp_fix.py mks@PRINTER_IP:/home/mks/box_temp_fix.py` (replace PRINTER_IP).
2. SSH into the printer. Inspect `cat /home/mks/box_temp_fix.py` and confirm your firmware and paths match. If already installed, do not overwrite it.
3. Run the following only if the module and config section are not already present:

```sh
python3 -m py_compile /home/mks/box_temp_fix.py
cp -a /home/mks/printer_data/config/printer.cfg /home/mks/printer.cfg.before_box_temp_fix
cp /home/mks/box_temp_fix.py /home/mks/klipper/klippy/extras/box_temp_fix.py
sed -i '1i[box_temp_fix]\n' /home/mks/printer_data/config/printer.cfg
sudo systemctl restart klipper
```

4. Check `curl -s http://127.0.0.1:7125/printer/info` and `grep -a 'BOX_TEMP_FIX:' /home/mks/printer_data/logs/klippy.log | tail -n 10`. Verify ready state and expected installation log. With Box off the module may report inactive if the original command is absent.
5. Follow the supervised test checklist in TEST_REPORT.md. Stop on any unexpected motion, heating, or error. Do not disable thermal protections.

## Removal
When idle and not drying, remove only the `[box_temp_fix]` line from printer.cfg (the module's section has no options), restart Klipper, and verify ready state. Keep the module file until the config removal and restart succeed. Then remove the added module file if desired. If startup fails immediately after installation, restore the pre-install configuration backup, provided no other settings have changed since that backup, and restart Klipper.

Firmware updates may remove or invalidate this workaround. Reassess compatibility before reinstalling. Never publish your own printer.cfg, device serials, full logs, credentials or proprietary binaries.

See TEST_REPORT.md and README_HU.md.
