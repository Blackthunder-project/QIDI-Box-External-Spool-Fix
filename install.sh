#!/usr/bin/env bash
set -Eeuo pipefail
source "$(dirname -- "$0")/common.sh"
preflight
[[ ! -e $MOD && ! -L $MOD ]] || fail 'Module already exists; no files changed. For a manual installation use the removal instructions first.'
if grep -Eq '^\s*\[box_temp_fix\]' "$CFG"; then fail 'Config section already exists.'; fi
[[ -f $HERE/box_temp_fix.py ]] || fail 'Missing module.'
echo "1988a2f0639d0046c7fe1f9a2ebdab57b2085fc157679a5f8777efeb67b2a02b  $HERE/box_temp_fix.py" | sha256sum --strict -c - || fail 'Module fingerprint mismatch.'
"$PY" -c 'import ast,sys; ast.parse(open(sys.argv[1]).read())' "$HERE/box_temp_fix.py"
confirm
sudo -v
check_idle
backup
rollback(){ echo 'Installation failed; restoring immediate backup.' >&2; cp -a -- "$BACKUP/printer.cfg" "$CFG"; if restart; then rm -f -- "$MOD"; else echo "Recovery failed. Keep backup: $BACKUP" >&2; fi; exit 1; }
trap rollback ERR
cp -- "$HERE/box_temp_fix.py" "$MOD"
sed -i '1i[box_temp_fix]\n' "$CFG"
restart
get 'printer/objects/query?gcode' | "$PY" -c 'import json,sys; s=json.load(sys.stdin)["result"]["status"]; assert "BOX_TEMP_SET" in s["gcode"]["commands"]'
trap - ERR
echo 'Installed. Verify fresh BOX_TEMP_FIX log entries and perform supervised tests before use.'
