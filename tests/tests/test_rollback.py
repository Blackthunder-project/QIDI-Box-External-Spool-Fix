"""Exercise actual installer/remover mutation and ERR traps with fake common.sh.
Never touches /home/mks or a real service. Preflight/restart are simulated.
"""
import tempfile
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMMON = r'''set -Eeuo pipefail
HERE=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
CFG=$HERE/printer.cfg
MOD=$HERE/installed.py
PY=python3
fail(){ echo "$*" >&2; exit 1; }
preflight(){ :; }
confirm(){ :; }
check_idle(){ :; }
sudo(){ :; }
backup(){ BACKUP=$HERE/backup; mkdir -p "$BACKUP"; cp "$CFG" "$BACKUP/printer.cfg"; if [[ -f $MOD ]]; then cp "$MOD" "$BACKUP/box_temp_fix.py"; fi; }
restart(){ if [[ ! -f $HERE/restart_attempt ]]; then touch "$HERE/restart_attempt"; [[ ! -f $HERE/fail_restart ]]; else return 0; fi; }
get(){ echo '{"result":{"status":{"gcode":{"commands":{"BOX_TEMP_SET":{}}}}}}'; }
'''

class RollbackTests(unittest.TestCase):
    def run_case(self, removing=False, failure=False):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            for name in ('install.sh','uninstall.sh','box_temp_fix.py'):
                shutil.copy(ROOT / name, d / name)
            (d / 'common.sh').write_text(COMMON)
            original = '[printer]\nkinematics: corexy\n'
            if removing:
                original = '[box_temp_fix]\n\n' + original
                shutil.copy(d / 'box_temp_fix.py', d / 'installed.py')
            (d / 'printer.cfg').write_text(original)
            if failure:
                (d / 'fail_restart').touch()
            result = subprocess.run(['bash', str(d / ('uninstall.sh' if removing else 'install.sh'))], capture_output=True, text=True, timeout=10)
            self.assertEqual(result.returncode == 0, not failure, result.stdout + result.stderr)
            if failure:
                self.assertEqual((d / 'printer.cfg').read_text(), original)
                self.assertEqual((d / 'installed.py').exists(), removing)
            else:
                self.assertEqual('[box_temp_fix]' in (d / 'printer.cfg').read_text(), not removing)
                self.assertEqual((d / 'installed.py').exists(), not removing)
            self.assertEqual((d / 'backup/printer.cfg').read_text(), original)

    def test_install(self): self.run_case()
    def test_remove(self): self.run_case(removing=True)
    def test_install_rollback(self): self.run_case(failure=True)
    def test_remove_rollback(self): self.run_case(removing=True, failure=True)

if __name__ == '__main__': unittest.main()
