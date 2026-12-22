import copy

import pytest
from fastapi.testclient import TestClient

from main import ENVIOS, app

cliente = TestClient(app)


@pytest.fixture(autouse=True)
def restaurar_envios():
    """Deja los envíos como estaban, para que un test no afecte a otro."""
    copia = copy.deepcopy(ENVIOS)
    yield
    ENVIOS.clear()
    ENVIOS.update(copia)


def test_registrar_evento_cambia_el_estado_y_el_historial():
    respuesta = cliente.post("/envios/LIM-48213/eventos", json={"estado": "En almacén"})
    assert respuesta.status_code == 201

    envio = cliente.get("/envios/LIM-48213").json()
    assert envio["estado"] == "En almacén"
    assert len(envio["historial"]) == 2
    assert envio["historial"][-1]["estado"] == "En almacén"
    assert envio["historial"][-1]["fecha"]


def test_registrar_evento_en_envio_inexistente_devuelve_404():
    respuesta = cliente.post("/envios/LIM-99999/eventos", json={"estado": "En almacén"})
    assert respuesta.status_code == 404
    assert "LIM-99999" in respuesta.json()["detail"]
    assert "LIM-99999" not in ENVIOS


def test_registrar_estado_desconocido_se_rechaza():
    respuesta = cliente.post("/envios/LIM-48213/eventos", json={"estado": "Perdido"})
    assert respuesta.status_code == 422
    assert cliente.get("/envios/LIM-48213").json()["estado"] == "Registrado"