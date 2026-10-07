"""Al registrarse desde «Crear cuenta» se entra directamente, como en plannER.

auth crea las cuentas desactivadas para que confirmemail las active al confirmar el correo. Si
el producto no incluye confirmemail, nadie las activaría: aquí se activan y se inicia la sesión.
Con confirmemail en el producto no se toca nada (manda la confirmación por correo)."""

from flask import current_app, request
from flask_login import login_user
from splent_framework.db import db
from splent_framework.signals.signal_utils import connect_signal


@connect_signal("user-registered", "splent_feature_signup_planner")
def entrar_al_registrarse(sender, user, **kwargs):
    if not request or request.endpoint != "signup.show_signup_form":
        return
    if "confirmemail" in current_app.blueprints:
        return
    user.active = True
    db.session.commit()
    login_user(user)
