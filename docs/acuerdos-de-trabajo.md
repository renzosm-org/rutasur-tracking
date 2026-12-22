# Acuerdos de trabajo — RutaSur Tracking (RST)

## 1. Workflow del tablero

El tablero de Jira está en español: Por hacer, En curso y Listo equivalen a To Do, In Progress y Done.

| Estado | Qué significa | Quién mueve la tarjeta y cuándo |
|---|---|---|
| Por hacer | La historia tiene criterios de aceptación y puntos, y nadie la ha empezado | Entra así al crearla |
| En curso | Alguien está trabajando en ella | Quien la toma, al empezar |
| Listo | Su PR está fusionado en `main` y cumple la Definition of Done | Jira, al fusionar el PR |

No usamos un estado "In Review": el pull request ya muestra que el cambio está en revisión.

Automatizaciones activas:

- `RST - Bug entra priorizado`: al crear un bug, le pone prioridad alta y una etiqueta.
- `RST – Tomar historia`: cuando una historia pasa a En curso, la asigna a quien la movió y comenta el nombre de rama sugerido.
- `RST – PR fusionado → Done`: al fusionar un PR con la clave, pasa el elemento a Listo si no tiene otro PR abierto. Antes de revisar esa condición vuelve a leer los datos tres veces, porque Jira tarda un momento en enterarse de que el PR se cerró.

## 2. Definition of Done

Una historia está en Listo solo cuando:

- [ ] Cada criterio de aceptación tiene al menos un test.
- [ ] El check `tests` está en verde.
- [ ] Un colaborador aprobó el PR.
- [ ] El PR está fusionado en `main`.
- [ ] El README describe la función nueva.

**Qué se comprueba solo:** GitHub exige el check `tests` y la aprobación para fusionar en `main`, también al dueño del repo. Jira pasa la historia a Listo al fusionar.

**Qué depende de mí:** que haya un test por criterio y que el README esté al día. Lo reviso antes de pedir la aprobación.

**Si una historia no cumple la DoD:** no se da por terminada y vuelve al backlog. Si el faltante se descubre después de cerrarla, se corrige en el siguiente PR con la clave de esa historia.

## 3. Convenciones de nombres

| Dónde | Formato | Ejemplo |
|---|---|---|
| Rama | `RST-<n>-<descripcion-corta>` | `RST-6-validar-transiciones` |
| Commit | `RST-<n> <Verbo en presente> <qué cambia>` | `RST-13 Agrega el workflow de CI que corre los tests` |
| Título del PR | `RST-<n> <título en Jira>` | `RST-6 Rechazar cambios de estado que no siguen el flujo` |

La clave va siempre en mayúsculas: es lo que usa Jira para vincular ramas, commits, PR y builds.

**Smart commits:** son opcionales y solo se usan con `#comment`. Jira los registra únicamente si el correo del commit es el mismo de la cuenta de Atlassian. No usamos `#done`, porque de eso se encarga la automatización.

## 4. Backlog

- **Quién lo mantiene y lo prioriza:** Renzo Suárez, como Product Owner. El orden es por valor para el negocio.
- **Cómo se escribe una historia:** "Como <rol>, quiero <acción>, para <beneficio>", con criterios de aceptación en escenarios Dado / Cuando / Entonces.
- **Qué se estima:** las historias, en story points con la escala 1, 2, 3, 5 y 8. Una historia de 8 se divide en dos. Las tasks y los bugs no llevan puntos.
- **Durante un sprint activo** no se agregan elementos: lo nuevo entra al backlog.

## 5. Lectura de las métricas del Sprint 1

El sprint se planificó del 14 al 28 de diciembre de 2026 y se cerró el 22.

- **Velocity:** 9 puntos comprometidos y 9 completados (RST-2, RST-12 y RST-6). Una task (RST-10) y un bug (RST-11) volvieron al backlog; no se ven en la velocity porque no llevan puntos.
- **Burndown:** línea plana en 9 puntos hasta el 22 de diciembre y caída ese mismo día (9 → 2 → 0). El trabajo se cerró de golpe, no de forma gradual.
- **Lead time y cycle time** (en días calendario):

| Historia | Lead time | Espera en Por hacer | Cycle time |
|---|---|---|---|
| RST-2 | 14.5 días | 7.0 días | 7.5 días |
| RST-12 | 7.6 días | 0.1 días | 7.5 días |
| RST-6 | 8.0 días | 7.9 días | 50 minutos |

RST-2 y RST-12 se empezaron con un minuto de diferencia y quedaron abiertas más de una semana. RST-6 se tomó sola y se terminó en 50 minutos.

- **Conclusión accionable para el Sprint 2:** tener como máximo una historia En curso a la vez. No se toma la siguiente hasta fusionar el PR de la anterior.
- **Límite de esta lectura:** es un solo sprint con tres historias. La velocity tiene un único punto y los promedios no muestran una tendencia. Además, el código de RST-6 se preparó antes de mover la tarjeta, así que sus 50 minutos no incluyen todo el trabajo. Estos datos sirven para empezar a medir y no se comparan con otros proyectos.
