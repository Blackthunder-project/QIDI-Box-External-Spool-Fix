---
name: Firmware Compatibility Report
about: Report firmware compatibility or request support for another firmware version
title: "[COMPATIBILITY] "
labels: ''
assignees: ''
---

## Printer information

- Printer model:
- QIDI firmware version:
- Klipper version:
- Python version:
- QIDI Box firmware version:
- Number of QIDI Boxes:
- Fix version:

## Firmware type

- [ ] Official QIDI firmware
- [ ] Valve Oil
- [ ] FreeDi
- [ ] Other custom firmware

## Compatibility status

- [ ] Firmware checksum verification passed
- [ ] Firmware checksum verification failed
- [ ] Firmware support requested
- [ ] Not tested

## Original problem

- [ ] External spool printing fails
- [ ] BOX_TEMP_SET internal error
- [ ] Klipper shutdown
- [ ] Other problem
- [ ] Problem not present

## SHA256 checksums

Provide the output of the following read-only SSH command
if these files exist on your printer:

```bash
sha256sum /home/mks/klipper/klippy/extras/box_extras.so \
/home/mks/klipper/klippy/extras/box_detect.so \
/home/mks/klipper/klippy/extras/box_stepper.so \
/home/mks/klipper/klippy/gcode.py
```

## Installation and testing

Describe any installation results or compatibility findings.

Do not bypass firmware compatibility checks.
Do not install the workaround on unsupported firmware.

## Logs and additional information

Attach relevant logs and error messages if available.
Remove passwords, tokens, serial numbers and other
private information before uploading.

## Safety notice

Unsupported firmware versions require separate validation.
Matching checksums alone do not guarantee compatibility.

---
Thank you for supporting Blackthunder Project!
