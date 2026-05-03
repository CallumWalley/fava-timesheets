"""Fava Timesheets Extension."""
from fava.ext import FavaExtensionBase, extension_endpoint
from flask import request, redirect, url_for
import os
import yaml
import beancount_timesheets.core as timesheets_core
from beancount_timesheets.file_period import file_period as _file_period


class Timesheets(FavaExtensionBase):
    report_title = "Timesheets"

    def get_config(self):
        with open(self._get_config_path()) as f:
            data = yaml.safe_load(f) or {}
        customers = data.get("customers")
        if not isinstance(customers, dict):
            customers = {}
        data["customers"] = customers
        return data

    @extension_endpoint("file_timesheet", ["POST"])
    def file_timesheet(self):
        messages = []

        def reporter(level, message):
            messages.append((level, message))

        timesheets_core.set_reporter(reporter)
        status = "ok"
        status_msg = "Timesheet filed."
        try:
            _file_period(config=self._get_config_path())
        except Exception as e:
            status = "error"
            status_msg = str(e)
        finally:
            timesheets_core.set_reporter(None)
        extra = [(lvl, msg) for lvl, msg in messages]
        msgs_param = "|".join(f"{lvl}:{msg}" for lvl, msg in extra)
        return redirect(url_for("extension_report", extension_name="Timesheets",
                                bfile=request.view_args["bfile"],
                                status=status, status_msg=status_msg,
                                msgs=msgs_param))

    @extension_endpoint("update_timesheet_path", ["POST"])
    def update_timesheet_path(self):
        new_path = request.form.get("timesheetPath", "")
        config_path = self._get_config_path()
        with open(config_path) as f:
            raw = yaml.safe_load(f) or {}
        raw["timesheetPath"] = new_path
        with open(config_path, "w") as f:
            yaml.dump(raw, f)
        return redirect(url_for("extension_report", extension_name="Timesheets",
                                bfile=request.view_args["bfile"],
                                status="ok", status_msg="timesheetPath updated."))

    def _get_config_path(self):
        ledger_file = self.ledger.beancount_file_path
        ledger_dir = os.path.dirname(ledger_file)
        candidates = [
            os.path.join(ledger_dir, "beancount-timesheets-config.yml"),
            os.path.normpath(os.path.join(ledger_dir, "..", "util", "config.yml")),
        ]
        for candidate in candidates:
            if os.path.exists(candidate):
                return candidate
        return candidates[0]
