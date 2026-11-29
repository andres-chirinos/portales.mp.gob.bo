---
type: concept
title: "Trazabilidad Temporal de Observación (primera_vez_visto, ultima_vez_visto)"
description: "Marcas temporales ISO 8601 UTC generadas por el pipeline para registrar la primera y última vez que cada registro fue observado."
status: active
pref_label: "Trazabilidad temporal de observación"
alt_labels:
  - "primera_vez_visto"
  - "ultima_vez_visto"
skos:
  - "http://www.w3.org/ns/prov#generatedAtTime"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: etl-mp-endpoints
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia"
    title: "Pipeline de monitoreo histórico del portal del Ministerio Público"
---

# Trazabilidad Temporal (`primera_vez_visto`, `ultima_vez_visto`)

Par de columnas temporales (`datetime` en formato ISO 8601 UTC con sufijo `Z`) añadidas por el proceso de extracción para monitorear la permanencia de cada declaratoria de rebeldía en el listado público.[^etl-mp-endpoints]

## Campos Cubiertos

| Columna | Tipo | Regla de Actualización |
| :--- | :--- | :--- |
| `primera_vez_visto` | `datetime` (UTC `Z`) | Se fija la primera vez que el `row_hash` aparece en el repositorio y no se sobreescribe en ejecuciones posteriores. |
| `ultima_vez_visto` | `datetime` (UTC `Z`) | Se actualiza en cada ejecución mientras el registro siga activo (`activo = true`); se congela cuando pasa a `activo = false`. |

[^etl-mp-endpoints]: Pipeline de monitoreo histórico del portal del Ministerio Público.
