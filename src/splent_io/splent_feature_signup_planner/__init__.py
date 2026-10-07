"""Registro como en plannER: al crear la cuenta se entra directamente y se vuelve a donde se iba
(?next=, p. ej. un enlace de invitación a un calendario)."""

from flask import redirect, request
from splent_framework.blueprints.base_blueprint import create_blueprint
from splent_io.splent_feature_auth.routes import safe_next_url
from splent_io.splent_feature_planner_calendars.utils import registrar_traduccion

signup_planner_bp = create_blueprint(__name__)


def init_feature(app):
    registrar_traduccion(r"Email (.+) is already in use", r"El correo \1 ya está en uso.")
    registrar_traduccion(r"Error creating user", "No se ha podido crear la cuenta.")

    @app.after_request
    def volver_a_next(respuesta):
        # signup redirige siempre a la página de inicio; si se venía de un enlace, se vuelve a él
        if (request.endpoint == "signup.show_signup_form" and request.method == "POST"
                and respuesta.status_code in (301, 302, 303)):
            siguiente = safe_next_url(request.args.get("next"))
            if siguiente:
                return redirect(siguiente)
        return respuesta


def inject_context_vars(app):
    return {}
