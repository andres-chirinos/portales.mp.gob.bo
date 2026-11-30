---
type: concept
title: "Estado Activo: Vigente en portal (true)"
description: "Indica que el registro estuvo presente en la última extracción exitosa del portal público del Ministerio Público."
status: active
pref_label: "Vigente en portal"
alt_labels:
  - "Activo"
  - "Publicado"
  - "true"
notation: "true"
broader:
  - "concepts/estado_activo.md"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: etl-mp-endpoints
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia"
    title: "Observación directa de presencia en la API del Ministerio Público"
---

# Vigente en portal (`activo = true`)

Estado derivado durante la sincronización incremental que indica que el identificador subrogado `row_hash` fue devuelto por el endpoint oficial en la ejecución más reciente.[^etl-mp-endpoints]

## Semántica Operacional

| Propiedad | Valor |
| :--- | :--- |
| **Código / Notación** | `true` |
| **Etiqueta Preferida** | Vigente en portal |
| **Concepto Padre (`skos:broader`)** | `concepts/estado_activo.md` |
| **Condición de Asignación** | Registro presente en la respuesta vigente de la API |

[^etl-mp-endpoints]: Observación directa de presencia en la API del Ministerio Público.
