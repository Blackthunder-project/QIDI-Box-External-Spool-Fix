#!/usr/bin/env bash
set -Eeuo pipefail
source "$(dirname -- "$0")/common.sh"
preflight
[[ $(grep -Ec '^\[box_temp_fix\][[:space:]]*$' "$CFG" || true) == 1 ]] || fail 'Expected exactly one standalone section; no change.'
"$PY" - "$CFG" <<'PY'
import sys
lines=open(sys.argv[1]).read().splitlines(); active=False
for line in lines:
    s=line.strip()
    if s.startswith('['): active=s=='[box_temp_fix]'; continue
    if active and s and not s.startswith(('#',';')): sys.exit('Unexpected section options; refusing removal')
PY
confirm
sudo -v
check_idle
backup
rollback(){ echo 'Removal failed; restoring immediate backup.' >&2; cp -a -- "$BACKUP/printer.cfg" "$CFG"; restart || echo "Recovery failed. Backup: $BACKUP" >&2; exit 1; }
trap rollback ERR
sed -i '/^\[box_temp_fix\][[:space:]]*$/d' "$CFG"
restart
trap - ERR
if [[ -f $MOD && -f $HERE/box_temp_fix.py ]] && cmp -s "$MOD" "$HERE/box_temp_fix.py"; then rm -- "$MOD"; else echo 'Module file retained (missing or differs from package); it is inactive. Inspect before deleting manually.'; fi
echo 'Removed config section; printer ready. Original external spool bug may return.'
