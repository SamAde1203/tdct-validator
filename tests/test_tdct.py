import json
import subprocess
import sys
from pathlib import Path

import pytest

from tdct import TDCTRunner, load_protocol

ROOT = Path(__file__).resolve().parent.parent


def codes(result):
    return sorted(f["code"] for f in result["findings"])


def run(name):
    return TDCTRunner().run(load_protocol(ROOT / "protocols" / f"{name}_protocol.yaml"))


def test_all_validators_are_loaded():
    assert len(TDCTRunner().validators) == 20


# Regression snapshots of what the rules currently report, not proof that the
# rules are clinically complete.
@pytest.mark.parametrize("name, trial_id, expected", [
    ("hunter", "HSE-T2D-001", [
        "ELG-COMORB-001", "ELG-NAIVE-001", "END-HBA1C-001", "END-SUB-001",
        "MEA-BIOM-001", "MEA-LIFE-001", "REG-PHASE-001", "SAF-AE-001",
        "SAF-DDI-001", "SAF-FIH-001"]),
    ("accord", "NCT00000620", [
        "ELG-COMORB-001", "END-SUB-001", "END-SUB-001", "SAF-AE-001",
        "SAF-HYPO-001"]),
    ("sprint", "NCT01206062", [
        "ELG-ELD-001", "ELG-HH-001", "END-ADAPT-001", "END-SUB-001",
        "MEA-BP-003", "REG-CONSENT-001", "SAF-AE-001"]),
])
def test_protocol_findings(name, trial_id, expected):
    result = run(name)
    assert result["trial_id"] == trial_id
    assert result["errors"] == []
    assert codes(result) == expected


def test_hypoglycaemia_rule_skips_non_glucose_lowering_trials():
    assert not any(c.startswith("SAF-HYPO") for c in codes(run("sprint")))


def test_validator_failure_is_reported():
    class Broken:
        id = "BROKEN"

        def validate(self, protocol):
            raise ValueError("boom")

    result = TDCTRunner([Broken()]).run({})
    assert result["errors"] == [{"validator_id": "BROKEN", "error": "boom"}]


def test_unsupported_layout_warns(capsys):
    TDCTRunner().run({"intervention": {"arms": []}})
    assert "WARNING" in capsys.readouterr().out


@pytest.mark.parametrize("command", [["-m", "tdct"], ["tdct/runner.py"]])
def test_command_line_matches_example_output(command, tmp_path):
    out = tmp_path / "out.json"
    subprocess.run(
        [sys.executable, *command, "--protocol", "examples/example_input.yaml", "--out", str(out)],
        cwd=ROOT, check=True)
    expected = json.loads((ROOT / "examples/example_output.json").read_text(encoding="utf-8"))
    assert json.loads(out.read_text(encoding="utf-8")) == expected
