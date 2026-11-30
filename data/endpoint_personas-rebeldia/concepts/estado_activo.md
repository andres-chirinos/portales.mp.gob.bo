---
type: concept
title: "Estado Activo en el Portal (activo)"
description: "Indicador booleano de trazabilidad histórica que distingue registros vigentes en el portal de registros retirados."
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
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia"
    title: "Proceso de extracción incremental y retención histórica"
---

# Estado Activo en el Portal (`activo`)

Indicador booleano generado por el pipeline de extracción para evitar la pérdida silenciosa de registros históricos cuando una declaratoria de rebeldía deja de figurar en el endpoint público.[^etl-mp-endpoints]

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `true` | **Vigente en portal** | [estado_activo_vigente.md](estado_activo_vigente.md) | Registro devuelto en la última extracción exitosa. |
| `false` | **Retirado del portal** | [estado_activo_retirado.md](estado_activo_retirado.md) | Registro observado previamente pero ausente en la extracción más reciente. |

[^etl-mp-endpoints]: Proceso de extracción incremental y retención histórica.
