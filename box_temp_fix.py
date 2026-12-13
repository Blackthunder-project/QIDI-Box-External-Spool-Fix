import logging
import re


class BoxTempFix:
    def __init__(self, config):
        self.printer = config.get_printer()
        self.gcode = self.printer.lookup_object("gcode")
        self.original = None

        self.printer.register_event_handler(
            "klippy:ready", self.handle_ready)

    def handle_ready(self):
        handlers = self.gcode.ready_gcode_handlers
        self.original = handlers.get("BOX_TEMP_SET")

        if self.original is None:
            logging.info("BOX_TEMP_FIX: inactive, no Box command")
            return

        handlers["BOX_TEMP_SET"] = self.handle_temp
        logging.info("BOX_TEMP_FIX: installed successfully")

    def handle_temp(self, gcmd):
        gcmd = self.gcode._get_extended_params(gcmd)
        params = gcmd.get_command_parameters()

        sv = self.printer.lookup_object(
            "save_variables", None)

        if sv is not None and len(params) == 1:
            variables = sv.allVariables
            key, value = next(iter(params.items()))
            match = re.fullmatch(r"VT([0-9]|1[0-5])", key)

            if (
                match
                and value == "0"
                and variables.get("enable_box") == 0
                and variables.get("box_count") == 1
            ):
                tool = int(match.group(1))
                mapping = variables.get("value_t%d" % tool)

                heater = self.printer.lookup_object(
                    "heater_generic heater_box1", None)

                if (
                    isinstance(mapping, str)
                    and not mapping.strip()
                    and heater is not None
                ):
                    self.gcode.run_script_from_command(
                        "SET_HEATER_TEMPERATURE "
                        "HEATER=heater_box1 TARGET=0")

                    logging.info(
                        "BOX_TEMP_FIX: external spool VT%d",
                        tool)

                    return

        return self.original(gcmd)


def load_config(config):
    return BoxTempFix(config)
