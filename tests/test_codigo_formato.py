from fastapi.testclient import TestClient

from main import app

cliente = TestClient(app)


def test_codigo_con_formato_invalido_devuelve_400_con_un_ejemplo():
    respuesta = cliente.get("/envios/12345")
    assert respuesta.status_code == 400
    assert "LIM-48213" in respuesta.json()["detail"]
