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


def cambiar_estado(codigo, estado):
    return cliente.post(f"/envios/{codigo}/eventos", json={"estado": estado})


def estado_actual(codigo):
    return cliente.get(f"/envios/{codigo}").json()["estado"]


def test_acepta_un_cambio_permitido():
    assert cambiar_estado("AQP-10577", "Entregado").status_code == 201
    assert estado_actual("AQP-10577") == "Entregado"


def test_rechaza_cambios_sobre_un_envio_entregado():
    assert cambiar_estado("TRU-20931", "En ruta").status_code == 409
    assert estado_actual("TRU-20931") == "Entregado"


def test_rechaza_saltarse_estados_del_flujo():
    assert cambiar_estado("LIM-48213", "En ruta").status_code == 409
    assert estado_actual("LIM-48213") == "Registrado"


def test_un_envio_en_incidencia_vuelve_a_ruta():
    assert cambiar_estado("AQP-10577", "Incidencia").status_code == 201
    assert cambiar_estado("AQP-10577", "En ruta").status_code == 201
    assert estado_actual("AQP-10577") == "En ruta"