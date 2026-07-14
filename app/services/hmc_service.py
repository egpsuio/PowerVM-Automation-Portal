import subprocess

from config.config import SSH_SCRIPT

try:
    from config.config_local import (
        HMC_HOST,
        HMC_USER,
        HMC_PASSWORD,
    )

except ImportError:
    raise RuntimeError(
        "\n"
        "config_local.py not found.\n"
        "Copy config_local.example.py to config_local.py\n"
        "and update your HMC credentials."
    )


def execute(cmd):

    result = subprocess.run(
        [
            SSH_SCRIPT,
            HMC_HOST,
            HMC_USER,
            HMC_PASSWORD,
            cmd
        ],
        capture_output=True,
        text=True
    )

    output = result.stdout.strip()

    if "HSCL05DF" in output:
        return ""

    return output

