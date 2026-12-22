from fastapi.testclient import TestClient

from main import app

cliente = TestClient(app)


def test_health_responde_ok():
    respuesta = cliente.get("/health")
    assert respuesta.status_code == 200
    assert respuesta.json() == {"estado": "ok"}

def test_consulta_de_envio_existente():
    respuesta = cliente.get("/envios/LIM-48213")
    assert respuesta.status_code == 200
    assert respuesta.json()["codigo"] == "LIM-48213"
