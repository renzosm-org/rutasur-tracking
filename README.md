# RutaSur Tracking

API de rastreo de envíos de **RutaSur Courier**, operador logístico de última milla con operación en Lima, Arequipa y Trujillo. Empresa, personas y datos son **ficticios**: es el caso común del curso *DevOps & Project Management Fundamentals* (DMC).

## Funciones disponibles

| Historia | Método y ruta | Qué hace |
|---|---|---|
| Base | `GET /health` | Devuelve `{"estado": "ok"}` si la API está arriba |
| Base | `GET /envios/{codigo}` | Devuelve el envío con su estado actual, su distrito de destino y su historial |
| RST-2 | `GET /envios/{codigo}` | Explica el error si el código no existe (404) o tiene un formato inválido (400) |
| RST-12 | `POST /envios/{codigo}/eventos` | Registra un cambio de estado con fecha y hora |
| RST-6 | `POST /envios/{codigo}/eventos` | Rechaza los cambios de estado que no siguen el flujo (409) |

Ejemplo para registrar un cambio de estado de `LIM-48213`: enviar `{"estado": "En almacén"}` a `POST /envios/LIM-48213/eventos`.

Los envíos de ejemplo están en `datos/envios.json`. Los códigos tienen el formato `LIM-48213`, `AQP-10577` o `TRU-20931` (prefijo de ciudad, guion y 5 dígitos). El flujo es Registrado → En almacén → En ruta → Entregado; desde En ruta también se puede pasar a Incidencia y volver. Los cambios se guardan en memoria: al reiniciar la API vuelven los datos de ejemplo.

El backlog está en Jira, en el espacio **RutaSur Tracking** (clave `RST`). Los requerimientos están en [docs/requerimientos.md](docs/requerimientos.md).

## Convenciones (GitHub Flow)

1. Cada cambio sale de `main` en una rama con la clave de Jira en MAYÚSCULAS: `RST-12-registrar-evento`.
2. Cada commit empieza con la clave: `RST-12 Agrega POST /envios/{codigo}/eventos con sus tests`.
3. El cambio entra a `main` solo por un pull request con la clave en el título, con los tests en verde y aprobado por otra persona del equipo.
4. Después del merge, se borra la rama.

El detalle está en [docs/acuerdos-de-trabajo.md](docs/acuerdos-de-trabajo.md).

Tests: se ejecutan en cada PR con GitHub Actions (workflow CI, job `tests`).

## Cómo correrlo en tu equipo

Requiere **Python 3.11 o superior** (FastAPI 0.165 no funciona con versiones anteriores).

En Windows (PowerShell):

```powershell
py -m pip install -r requirements.txt
py -m pytest                      # corre los tests
py -m fastapi dev main.py         # levanta la API en http://127.0.0.1:8000 (documentación en /docs)
```

En Linux o macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
fastapi dev main.py
```

## Estructura

```text
main.py              la API (FastAPI)
datos/envios.json    envíos de ejemplo
tests/               tests con pytest y TestClient
docs/                requerimientos y acuerdos de trabajo
.github/workflows/   workflow de CI
requirements.txt     dependencias con versión fija
pyproject.toml       Python requerido y configuración de pytest
```
