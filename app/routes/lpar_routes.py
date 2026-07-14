from flask import Blueprint, request, render_template

from app.services.lpar_service import (
    get_lpars,
    get_lpar_details,
    power_on,
    power_off,
    restart,
)
from app.services.profile_service import get_profile_details
from config.config import MANAGED_SYSTEM

lpar_bp = Blueprint("lpar", __name__)

@lpar_bp.route("/", methods=["GET"])

def home():

    lpars = get_lpars()

    selected_lpar = request.args.get("lpar")

    if not selected_lpar and lpars:
        selected_lpar = lpars[0]["name"]

    details = get_lpar_details(selected_lpar)
    profile = get_profile_details(selected_lpar)
     
    return render_template(
        "index.html",
        managed_system=MANAGED_SYSTEM,
        lpars=lpars,
        details=details,
        profile=profile,
        selected_lpar=selected_lpar,
        result=""
    )


@lpar_bp.route("/action", methods=["POST"])
def action():

    lpar = request.form["lpar"]
    op = request.form["op"]

    if op == "on":
        result = power_on(lpar)

    elif op == "off":
        result = power_off(lpar)

    elif op == "restart":
        result = restart(lpar)

    else:
        result = "Operación inválida"

    lpars = get_lpars()

    selected_lpar = lpar

    if not selected_lpar and lpars:
        selected_lpar = lpars[0]["name"]

    details = get_lpar_details(selected_lpar)
    profile = get_profile_details(selected_lpar)

    return render_template(
        "index.html",
        managed_system=MANAGED_SYSTEM,
        lpars=lpars,
        details=details,
        profile=profile,
        selected_lpar=selected_lpar,
        result=result
    )
