"""Crear cuenta: aspecto de plannER, se entra directamente, se vuelve a ?next= y se crean el
perfil y el calendario «Personal»."""

from splent_io.splent_feature_auth.models import User
from splent_io.splent_feature_planner_calendars.models import Calendario


def datos(email="eva@example.com"):
    return {"name": "Eva", "surname": "Pérez", "email": email, "password": "Unaclave-larga-99"}


def test_pagina_de_registro(test_client):
    html = test_client.get("/signup/?next=/notas/").data.decode()
    assert "<h1>Crear cuenta</h1>" in html and "Registrarme" in html
    assert '/login?next=/notas/' in html


def test_registro_entra_y_vuelve_al_enlace(test_client):
    r = test_client.post("/signup/?next=/unirse/abc/", data=datos())
    assert r.status_code == 302 and r.headers["Location"].endswith("/unirse/abc/")
    assert test_client.get("/tareas/").status_code == 200  # ya con la sesión iniciada
    with test_client.application.app_context():
        eva = User.query.filter_by(email="eva@example.com").first()
        assert eva.profile.name == "Eva"
        assert [c.nombre for c in Calendario.query.filter_by(user_id=eva.id)] == ["Personal"]


def test_correo_repetido(test_client):
    test_client.post("/signup/", data=datos())
    test_client.get("/logout")
    r = test_client.post("/signup/", data=datos(), follow_redirects=True)
    assert "El correo eva@example.com ya está en uso." in r.data.decode()
