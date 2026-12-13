# Firmware Compatibility

Blackthunder Project
QIDI Box External Spool Fix v0.2.0-beta

## Validated environment

| Component | Version |
|---|---|
| Printer | QIDI Plus 4 |
| Official firmware | 1.7.3 |
| Klipper | v0.12.0-65-g96ab9069-dirty |
| Python | 3.7 |
| QIDI Boxes | 1 |
| Physical test printers | 1 |

## Compatibility matrix

| Firmware | Status |
|---|---|
| Official QIDI 1.7.3 | Hardware-tested beta |
| Other official QIDI versions | Not validated |
| Valve Oil | Not validated |
| FreeDi | Not validated |
| Other custom firmware | Not validated |
| Multiple QIDI Boxes | Not validated |
| Other QIDI printer models | Not validated |

## Hardware test results

| Test | Result |
|---|---|
| External spool printing | PASS |
| Printing with Box powered off | PASS |
| Printing from QIDI Box | PASS |
| Automatic filament changes | PASS |
| Box heating control | PASS |
| Automatic installation | PASS |
| Automatic uninstallation | PASS |
| Multiple printer restarts | PASS with observation |
| Original monitored file integrity | PASS |

## Automated testing

GitHub Actions: 9/9 tests passed.

Tests include module behavior, heater-state checks,
installation, uninstallation and simulated rollback.

Automated tests do not replace physical hardware
validation or independent thermal safety testing.

## Known observations

A temporary "System abnormal" warning appeared during
one initial restart.

Subsequent restarts and printing tests were successful.
The exact cause has not been confirmed.

## Firmware verification

The installer verifies SHA256 checksums for:

- box_extras.so
- box_detect.so
- box_stepper.so
- gcode.py

Expected checksums are stored in firmware.sha256.

Do not bypass compatibility checks.

Matching checksums alone do not guarantee compatibility
with an unsupported configuration.

## Requesting additional firmware support

Open a Firmware Compatibility Report through GitHub Issues.

Do not install this workaround on unsupported firmware
until that environment has been separately validated.

## Release status

This is an experimental, unofficial beta release.

Compatibility has been validated on one physical printer.
Broader community testing is required before a stable release.

---
Blackthunder Project
