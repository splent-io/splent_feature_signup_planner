"""Traducciones que registra el refinamiento del registro."""

from splent_io.splent_feature_planner_calendars.utils import registrar_traduccion, traducir_aviso


def test_traduce_el_correo_repetido():
    registrar_traduccion(r"Email (.+) is already in use", r"El correo \1 ya está en uso.")
    assert traducir_aviso("Email ana@example.com is already in use") == "El correo ana@example.com ya está en uso."
    assert traducir_aviso("Otra cosa") == "Otra cosa"
