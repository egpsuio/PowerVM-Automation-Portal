from app.services.hmc_service import execute
from app.services.parser import parse_key_value
from config import config


def get_profile_details(lpar):

    cmd = (
        f'lssyscfg -r prof '
        f'-m {config.MANAGED_SYSTEM} '
        f'--filter "lpar_names={lpar}"'
    )

    output = execute(cmd)
    
    if not output:
        return {}

    #
    # La HMC devuelve dos perfiles.
    # Nos interesa el primero (el perfil activo).
    #

    line = output.splitlines()[0]

    return parse_key_value(line)