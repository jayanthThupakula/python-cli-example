from click.testing import CliRunner

import blkpy.main


def test_cli_displays_device_details(monkeypatch):
    calls = []

    def fake_run_lsblk(device):
        calls.append(device)
        return {"name": device}

    monkeypatch.setattr(blkpy.main, "run_lsblk", fake_run_lsblk)

    result = CliRunner().invoke(blkpy.main.main, ["--verbose", "sda"])

    assert result.exit_code == 0
    assert calls == ["sda"]
    assert "Device: sda" in result.output
    assert "Verbose: True" in result.output
    assert "{'name': 'sda'}" in result.output
