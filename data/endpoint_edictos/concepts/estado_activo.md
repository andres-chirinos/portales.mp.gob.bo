---
type: concept
title: "Estado Activo en el Portal (activo)"
description: "Indicador booleano de trazabilidad histórica que distingue edictos vigentes en la extracción de registros retirados o desplazados."
status: active
pref_label: "Estado activo en el portal"
alt_labels:
  - "activo"
  - "Vigencia en el portal"
skos:
  - "https://schema.org/Boolean"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: etl-mp-endpoints
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos"
    title: "Proceso de extracción incremental y retención histórica"
---

# Estado Activo en el Portal (`activo`)

Indicador booleano generado por el pipeline de extracción para preservar registros históricos observados en particiones mensuales cuando no figuran en el barrido vigente.[^etl-mp-endpoints]

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `true` | **Vigente en portal** | [estado_activo_vigente.md](estado_activo_vigente.md) | Registro observado en la extracción vigente. |
| `false` | **Retirado del portal** | [estado_activo_retirado.md](estado_activo_retirado.md) | Registro observado previamente pero ausente en la ventana más reciente. |

[^etl-mp-endpoints]: Proceso de extracción incremental y retención histórica.
