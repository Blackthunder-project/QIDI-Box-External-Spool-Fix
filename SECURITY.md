# Security Policy

Blackthunder Project
QIDI Box External Spool Fix

## Supported versions

| Version | Status |
|---|---|
| v0.2.0-beta | Active experimental beta |
| v0.1.0-beta | Superseded |
| v1.0.0 | Not released |

## Supported environment

- QIDI Plus 4
- Official QIDI firmware 1.7.3
- One QIDI Box
- Validated firmware SHA256 checksums

Other printer models, firmware versions and multiple
QIDI Box configurations are not validated.

## Safety notice

This project is an unofficial firmware workaround.

It is not affiliated with or endorsed by QIDI Technology.

The software has been tested on one physical printer.
Independent thermal safety validation has not been performed.

## Installation precautions

- Never install or uninstall while printing.
- Disable all heaters and drying functions.
- Keep the printer idle and sufficiently cool.
- Never bypass firmware compatibility checks.
- Retain all configuration backups.
- Supervise initial printing tests.

## Reporting security vulnerabilities

For security-sensitive vulnerabilities, use GitHub's
private vulnerability reporting feature if available.

If private reporting is unavailable, contact the
repository maintainer privately.

Do not publish sensitive vulnerability details,
credentials or personal information in public issues.

For ordinary software bugs, use the Bug Report template
available in GitHub Issues.

Please include:

- Printer model and firmware version
- Installed workaround version
- Description of the issue
- Relevant logs
- Observed behavior
- Potential impact

Do not reproduce an issue if doing so could create
an unsafe operating condition.

## Unexpected behavior

If unexpected heating, persistent system warnings,
Klipper shutdowns or other unsafe conditions occur:

1. Stop the printing operation safely.
2. Disable heating and stop using the workaround.
3. Allow the printer to cool.
4. Preserve relevant logs.
5. Report the problem.
6. Follow the documented removal procedure when safe.

## Known observations

One temporary "System abnormal" warning was observed
during initial restart testing.

Subsequent restarts and printing tests were successful.
The exact cause remains unconfirmed.

## Firmware updates

Compatibility must be revalidated after firmware updates.

Uninstall the workaround before updating the printer
firmware, following the documented removal procedure.

Do not reinstall until compatibility has been confirmed.

## Disclaimer

This software is provided under the MIT License,
without warranty.

Automated tests and successful printing tests do not
constitute independent hardware safety certification.

---
Blackthunder Project
