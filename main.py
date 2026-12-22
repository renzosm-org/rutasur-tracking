"""RutaSur Tracking: API de rastreo de envíos de RutaSur Courier (caso ficticio)."""

import json
import re
from pathlib import Path

from fastapi import FastAPI, HTTPException

app = FastAPI(title="RutaSur Tracking")

RUTA_DATOS = Path(__file__).parent / "datos" / "envios.json"
ENVIOS = json.loads(RUTA_DATOS.read_text(encoding="utf-8"))

FORMATO_CODIGO = re.compile(r"(LIM|AQP|TRU)-\d{5}")
MENSAJE_FORMATO = "Formato de código inválido."


@app.get("/health")
def health():
    return {"estado": "ok"}


@app.get("/envios/{codigo}")
def consultar_envio(codigo: str):
    if not FORMATO_CODIGO.fullmatch(codigo):
        raise HTTPException(status_code=400, detail=MENSAJE_FORMATO)
    envio = ENVIOS.get(codigo)
    if envio is None:
        mensaje = f"No encontramos un envío con el código {codigo}. Revisa el código e inténtalo de nuevo."
        raise HTTPException(status_code=404, detail=mensaje)
    return envio