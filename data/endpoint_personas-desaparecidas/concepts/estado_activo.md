---
type: concept
title: "Estado Activo en el Portal (activo)"
description: "Indicador booleano de trazabilidad histórica que distingue registros vigentes de registros retirados del portal público."
status: active
pref_label: "Estado activo en el portal"
alt_labels:
  - "activo"
  - "Estado de publicación"
skos:
  - "https://schema.org/Boolean"
generated:
  by: "agent:okf-docs"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: etl-personas-desaparecidas
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-desaparecidas"
    title: "Proceso de extracción incremental y retención histórica"
---

# Estado Activo en el Portal (`activo`)

Indicador booleano generado por el pipeline de extracción para evitar la pérdida silenciosa de registros históricos cuando un caso desaparece del endpoint público.[^etl-personas-desaparecidas]

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `true` | **Vigente en portal** | [estado_activo_vigente.md](estado_activo_vigente.md) | Registro devuelto en la última extracción exitosa. |
| `false` | **Retirado del portal** | [estado_activo_retirado.md](estado_activo_retirado.md) | Registro observado previamente pero ausente en la extracción más reciente. |

[^etl-personas-desaparecidas]: Proceso de extracción incremental y retención histórica.
