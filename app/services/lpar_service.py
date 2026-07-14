from app.services.hmc_service import execute
from config.config import MANAGED_SYSTEM
from app.services.parser import parse_key_value


def get_lpars():
    cmd = f"lssyscfg -r lpar -m {MANAGED_SYSTEM} -F name,state"
    output = execute(cmd)

    lpars = []

    for line in output.splitlines():

        line = line.strip()

        if not line:
            continue

        if line.startswith("spawn ssh"):
            continue

        if "Password:" in line:
            continue

        if line.startswith("**"):
            continue

        if "," not in line:
            continue

        name, state = line.split(",", 1)

        lpars.append({
            "name": name.strip(),
            "state": state.strip()
        })

    return lpars


def power_on(lpar):
    cmd = f"chsysstate -r lpar -o on -m {MANAGED_SYSTEM} -n {lpar}"
    return execute(cmd)

def power_off(lpar):
    cmd = f"chsysstate -r lpar -o shutdown -m {MANAGED_SYSTEM} -n {lpar}"
    return execute(cmd)

def restart(lpar):
    power_off(lpar)
    return power_on(lpar)

def get_lpar_details(lpar_name):

    cmd = (
        f'lssyscfg -r lpar '
        f'-m {MANAGED_SYSTEM} '
        f'--filter "lpar_names={lpar_name}"'
    )

    output = execute(cmd).strip()

    if not output:
        return None

    return parse_key_value(output)
