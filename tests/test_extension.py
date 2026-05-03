from pathlib import Path

from fava_timesheets.extension import Timesheets


class DummyLedger:
    def __init__(self, beancount_file_path: str):
        self.beancount_file_path = beancount_file_path


def test_get_config_path_prefers_adjacent_config(tmp_path: Path):
    ledger_dir = tmp_path / "beanfiles"
    ledger_dir.mkdir(parents=True)
    ledger_file = ledger_dir / "tycho.beancount"
    ledger_file.write_text("option \"title\" \"x\"\n")

    nearby = ledger_dir / "beancount-timesheets-config.yml"
    nearby.write_text("timesheetPath: ./timesheet.beancount\n")

    ext = Timesheets(DummyLedger(str(ledger_file)))
    assert ext._get_config_path() == str(nearby)


def test_get_config_path_falls_back_to_util_config(tmp_path: Path):
    root = tmp_path
    ledger_dir = root / "beanfiles"
    util_dir = root / "util"
    ledger_dir.mkdir(parents=True)
    util_dir.mkdir(parents=True)

    ledger_file = ledger_dir / "tycho.beancount"
    ledger_file.write_text("option \"title\" \"x\"\n")

    fallback = util_dir / "config.yml"
    fallback.write_text("customers: {}\n")

    ext = Timesheets(DummyLedger(str(ledger_file)))
    assert ext._get_config_path() == str(fallback)


def test_get_config_normalizes_missing_customers(tmp_path: Path):
    ledger_dir = tmp_path / "beanfiles"
    ledger_dir.mkdir(parents=True)
    ledger_file = ledger_dir / "tycho.beancount"
    ledger_file.write_text("option \"title\" \"x\"\n")

    config_file = ledger_dir / "beancount-timesheets-config.yml"
    config_file.write_text("timesheetPath: ./timesheet.beancount\n")

    ext = Timesheets(DummyLedger(str(ledger_file)))
    config = ext.get_config()

    assert config["timesheetPath"] == "./timesheet.beancount"
    assert config["customers"] == {}
