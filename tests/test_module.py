import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from box_temp_fix import BoxTempFix
from check_heaters import check
from unittest.mock import patch
import io
import json


class ModuleTests(unittest.TestCase):
    def setup_case(self, params=None, overrides=None, heater=True, original=True, saved=True):
        self.orig = Mock(return_value='original')
        self.gcode = Mock()
        self.gcode.ready_gcode_handlers = {'BOX_TEMP_SET': self.orig} if original else {}
        cmd = Mock()
        cmd.get_command_parameters.return_value = {'VT3': '0'} if params is None else params
        self.gcode._get_extended_params.return_value = cmd
        variables = {'enable_box': 0, 'box_count': 1, 'value_t3': ' '}
        variables.update(overrides or {})
        objects = {'gcode': self.gcode}
        if saved:
            objects['save_variables'] = SimpleNamespace(allVariables=variables)
        if heater:
            objects['heater_generic heater_box1'] = object()
        printer = Mock()
        printer.lookup_object.side_effect = lambda name, default=None: objects.get(name, default)
        config = Mock()
        config.get_printer.return_value = printer
        mod = BoxTempFix(config)
        mod.handle_ready()
        return mod, cmd

    def test_external(self):
        for mapping in (' ', '', '  '):
            with self.subTest(mapping=mapping):
                mod, cmd = self.setup_case(overrides={'value_t3': mapping})
                mod.handle_temp(cmd)
                self.orig.assert_not_called()
                self.gcode.run_script_from_command.assert_called_once_with('SET_HEATER_TEMPERATURE HEATER=heater_box1 TARGET=0')

    def test_delegation(self):
        for args in [dict(overrides={'enable_box': 1}), dict(overrides={'box_count': 2}), dict(overrides={'box_count': 0}), dict(overrides={'value_t3': 'slot3'}), dict(overrides={'value_t3': None}), dict(params={'VT3': '45'}), dict(params={'VT3': '0', 'VT1': '0'}), dict(params={'VT16': '0'}), dict(params={}), dict(heater=False), dict(saved=False), dict(params={'VT3': '0.0'})]:
            with self.subTest(args=args):
                mod, cmd = self.setup_case(**args)
                self.assertEqual(mod.handle_temp(cmd), 'original')
                self.orig.assert_called_once_with(cmd)
                self.gcode.run_script_from_command.assert_not_called()

    def test_no_box_command(self):
        mod, _ = self.setup_case(original=False)
        self.assertIsNone(mod.original)
        self.assertNotIn('BOX_TEMP_SET', self.gcode.ready_gcode_handlers)


class HeaterTests(unittest.TestCase):
    def run_case(self, target=0, power=0, missing=False, printing=False, count=1):
        names = ['extruder', 'heater_bed', 'heater_generic chamber', 'heater_generic heater_box1']
        first = {'print_stats': {'state': 'printing' if printing else 'standby'}, 'idle_timeout': {'state': 'Ready'}, 'heaters': {'available_heaters': names}, 'save_variables': {'variables': {'box_count': count}}}
        second = {n: {'target': 0, 'power': 0} for n in names}
        second[names[-1]] = {'target': target, 'power': power}
        if missing:
            del second[names[-1]]
        responses = [io.BytesIO(json.dumps({'result': {'status': x}}).encode()) for x in (first, second)]
        with patch('urllib.request.urlopen', side_effect=responses):
            check('http://127.0.0.1:7125')

    def test_idle(self):
        self.run_case()

    def test_active(self):
        for kwargs in [dict(target=45), dict(power=.1), dict(missing=True), dict(printing=True), dict(count=2)]:
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                self.run_case(**kwargs)


if __name__ == '__main__':
    unittest.main()
