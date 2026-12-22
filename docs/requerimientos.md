# Requerimientos — RutaSur Tracking (RST)

## 1. Problema de negocio

RutaSur Courier es un operador logístico de última milla con operación en Lima, Arequipa y Trujillo (empresa y datos ficticios). Hoy los cambios de estado de los envíos se anotan en papel y el comprador no puede ver dónde está su pedido. Eso genera consultas repetidas e información desactualizada.

RutaSur Tracking es una API que registra cada cambio de estado y permite consultar el envío con su historial.

## 2. Usuarios

| Usuario | Qué necesita |
|---|---|
| Comprador | Saber dónde está su envío |
| Vendedor | Compartir el seguimiento con el comprador |
| Operador de almacén | Registrar los cambios de estado sin usar papel |
| Repartidor | Registrar por qué no se pudo entregar |
| Coordinador de operaciones | Tener un historial confiable y atender las incidencias |

## 3. Requerimientos funcionales

| Código | Requerimiento | Historia en Jira | Épica |
|---|---|---|---|
| RF-01 | Mostrar un mensaje claro cuando el código de envío no existe | RST-2 | Consulta de envíos |
| RF-02 | Registrar un cambio de estado con fecha y hora | RST-12 | Registro de eventos |
| RF-03 | Rechazar los cambios de estado que no siguen el flujo | RST-6 | Registro de eventos |
| RF-04 | Registrar el motivo de una incidencia de entrega | RST-5 | Registro de eventos |
| RF-05 | Filtrar los envíos por ciudad | RST-4 | Consulta de envíos |
| RF-06 | Consultar un envío desde una página web | RST-7 | Consulta de envíos |
| RF-07 | Compartir un enlace de seguimiento con el comprador | RST-8 | Consulta de envíos |
| RF-08 | Ver los envíos en incidencia al inicio del día | RST-9 | Consulta de envíos |

Los criterios de aceptación de cada historia están en Jira, en el espacio RutaSur Tracking.

## 4. Reglas de negocio

- El código de envío tiene el prefijo de la ciudad (`LIM`, `AQP` o `TRU`), un guion y 5 dígitos.
- Un envío solo puede cambiar de estado según este flujo:

| Estado actual | Puede pasar a |
|---|---|
| Registrado | En almacén |
| En almacén | En ruta |
| En ruta | Entregado o Incidencia |
| Incidencia | En ruta |
| Entregado | Ninguno |

## 5. Requerimientos no funcionales

| Código | Requerimiento | Cómo se comprueba |
|---|---|---|
| RNF-01 | Los tests se ejecutan en cada pull request | Workflow CI, job `tests` |
| RNF-02 | Los mensajes de error propios de la API (400, 404 y 409) están en español | Tests y revisión del pull request |
| RNF-03 | El repositorio no contiene datos reales ni contraseñas | Revisión del pull request |

## 6. Fuera de alcance por ahora

- Base de datos: los envíos se cargan desde `datos/envios.json` y los cambios se guardan en memoria.
- Inicio de sesión y permisos por usuario.
