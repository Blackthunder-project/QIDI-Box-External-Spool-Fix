#!/usr/bin/env bash
set -Eeuo pipefail
BASE=/home/mks
CFG=$BASE/printer_data/config/printer.cfg
MOD=$BASE/klipper/klippy/extras/box_temp_fix.py
API=http://127.0.0.1:7125
HERE=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
PY=$BASE/klippy-env/bin/python
fail(){ echo "ERROR: $*" >&2; exit 1; }
get(){ curl --fail --silent --show-error --max-time 10 "$API/$1"; }
ready(){ get printer/info | "$PY" -c 'import json,sys; sys.exit(json.load(sys.stdin)["result"]["state"] != "ready")'; }
wait_ready(){ for ((i=0;i<60;i++)); do if ready 2>/dev/null; then return 0; fi; sleep 2; done; return 1; }
preflight(){
 [[ $(id -un) == mks ]] || fail 'Run as mks, not root.'
 [[ -f $CFG && ! -L $CFG && -x $PY && -d $(dirname "$MOD") ]] || fail 'Unexpected printer paths.'
 command -v curl >/dev/null; command -v flock >/dev/null
 exec 9>"$BASE/.box_temp_fix.lock"; flock -n 9 || fail 'Another installer is running.'
 get printer/info | "$PY" -c 'import json,sys; r=json.load(sys.stdin)["result"]; assert r["state"]=="ready"; assert r["config_file"]=="/home/mks/printer_data/config/printer.cfg"; assert r["software_version"]=="v0.12.0-65-g96ab9069-dirty"' || fail 'Printer not ready or untested Klipper version.'
 (cd "$BASE" && sha256sum --strict -c "$HERE/firmware.sha256") || fail 'Firmware file fingerprint mismatch.'
 check_idle
}
check_idle(){ "$PY" "$HERE/check_heaters.py" "$API" || fail 'Printer not safe for installer operation.'; }
confirm(){ echo 'Experimental workaround: only QIDI Plus 4, one Box, QIDI firmware 1.7.3 only.'; echo 'No printing or drying; stay at printer. Firmware warranty/support may be affected.'; read -r -p 'Confirm Plus 4 firmware 1.7.3, idle/cool machine, drying OFF, and accept risk (type YES): ' answer; [[ $answer == YES ]] || fail 'Cancelled.'; }
backup(){ BACKUP=$(mktemp -d "$BASE/box_temp_fix_backup.XXXXXXXX"); chmod 700 "$BACKUP"; cp -a -- "$CFG" "$BACKUP/printer.cfg"; if [[ -f $MOD ]]; then cp -a -- "$MOD" "$BACKUP/box_temp_fix.py"; fi; echo "Backup: $BACKUP"; }
restart(){ sudo systemctl restart klipper && wait_ready; }
