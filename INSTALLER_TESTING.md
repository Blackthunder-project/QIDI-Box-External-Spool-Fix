# Developer testing

Run `python3 -m unittest discover -s tests -v` on a development computer. Shell rollback tests require Bash and GNU utilities (Linux/WSL). Run `bash -n` separately for each shell script. No real printer files or service are accessed by these tests.

The firmware manifest compares four actual file hashes measured on the operator's 1.7.3 machine. The module hash is also checked at installation. The manual firmware confirmation remains required. The heater checker refuses missing expected objects, multiple Boxes, non-idle states, nonzero targets or nonzero power; it names active heaters. The check is repeated after confirmation before modifications. The checks cannot prevent a concurrent external print request; keep physical control and do not initiate any other operation.

On hardware first run read-only checks in README.md; do not install over the current module. Then perform supervised remove/install only if idle, cool and all heaters off. Verify fresh logs and ready state. Test powered-off Box operation, external spool, normal Box printing and filament changes separately. Do not deliberately trigger startup failure on hardware. Simulated rollback does not certify real recovery.
