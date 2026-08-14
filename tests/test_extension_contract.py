import subprocess
import sys


def test_template_extension_contract_is_well_formed():
    completed = subprocess.run(
        [sys.executable, "scripts/validate_extension.py", "--template-ok"],
        check=False,
        capture_output=True,
        text=True,
    )
    assert completed.returncode == 0, completed.stderr
