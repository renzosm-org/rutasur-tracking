"""RutaSur Tracking: API de rastreo de envíos de RutaSur Courier (caso ficticio)."""

import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="RutaSur Tracking")

RUTA_DATOS = Path(__file__).parent / "datos" / "envios.json"
ENVIOS = json.loads(RUTA_DATOS.read_text(encoding="utf-8"))

FORMATO_CODIGO = re.compile(r"(LIM|AQP|TRU)-\d{5}")
MENSAJE_FORMATO = "Formato de código inválido. Usa el prefijo de la ciudad y 5 dígitos, por ejemplo LIM-48213."
HORA_PERU = timezone(timedelta(hours=-5))

TRANSICIONES = {
    "Registrado": ["En almacén"],
    "En almacén": ["En ruta"],
    "En ruta": ["Entregado", "Incidencia"],
    "Incidencia": ["En ruta"],
    "Entregado": [],
}


class NuevoEvento(BaseModel):
    estado: Literal["Registrado", "En almacén", "En ruta", "Entregado", "Incidencia"]


def buscar_envio(codigo: str):
    if not FORMATO_CODIGO.fullmatch(codigo):
        raise HTTPException(status_code=400, detail=MENSAJE_FORMATO)
    envio = ENVIOS.get(codigo)
    if envio is None:
        mensaje = f"No encontramos un envío con el código {codigo}. Revisa el código e inténtalo de nuevo."
        raise HTTPException(status_code=404, detail=mensaje)
    return envio


@app.get("/health")
def health():
    return {"estado": "ok"}


@app.get("/envios/{codigo}")
def consultar_envio(codigo: str):
    return buscar_envio(codigo)


@app.post("/envios/{codigo}/eventos", status_code=201)
def registrar_evento(codigo: str, evento: NuevoEvento):
    envio = buscar_envio(codigo)
    if evento.estado not in TRANSICIONES[envio["estado"]]:
        mensaje = f"No se puede pasar de {envio['estado']} a {evento.estado}."
        raise HTTPException(status_code=409, detail=mensaje)
    fecha = datetime.now(HORA_PERU).isoformat(timespec="seconds")
    envio["historial"].append({"estado": evento.estado, "fecha": fecha})
    envio["estado"] = evento.estado
    return envio