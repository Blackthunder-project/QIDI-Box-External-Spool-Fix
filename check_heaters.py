import json
import sys
import urllib.parse
import urllib.request


def check(api):
    def query(path):
        with urllib.request.urlopen(api + '/printer/objects/query?' + path, timeout=10) as response:
            return json.load(response)['result']['status']
    s = query('print_stats&idle_timeout&heaters&save_variables')
    if s['print_stats']['state'] not in ('standby', 'complete', 'cancelled', 'error') or s['idle_timeout']['state'] not in ('Ready', 'Idle'):
        raise ValueError('Printer is not idle')
    h = s['heaters']['available_heaters']
    if not isinstance(h, list) or not h or not all(isinstance(x, str) for x in h):
        raise ValueError('Invalid heater list')
    if not {'extruder', 'heater_bed', 'heater_generic chamber', 'heater_generic heater_box1'}.issubset(h):
        raise ValueError('Expected heater objects missing; power on the single Box and restart printer')
    if s['save_variables']['variables']['box_count'] != 1:
        raise ValueError('Exactly one connected Box required')
    status = query('&'.join(urllib.parse.quote(x, safe='') for x in h))
    for name in h:
        try:
            target = float(status[name]['target'])
            power = float(status[name]['power'])
        except (KeyError, TypeError, ValueError):
            raise ValueError('Cannot check heater: ' + name)
        if target != 0 or power != 0:
            raise ValueError('{} active: target={} C, power={}'.format(name, target, power))
        print('{}: OFF'.format(name))


if __name__ == '__main__':
    try:
        check(sys.argv[1])
    except Exception as exc:
        print('ERROR: heater/idle check failed: {}'.format(exc), file=sys.stderr)
        sys.exit(1)
