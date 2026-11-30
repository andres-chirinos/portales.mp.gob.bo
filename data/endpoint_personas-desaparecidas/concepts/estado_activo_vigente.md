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
  by: "agent:okf-docs"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: etl-personas-desaparecidas
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-desaparecidas"
    title: "Observación directa de presencia en la API del Ministerio Público"
---

# Vigente en portal (`activo = true`)

Estado derivado durante la sincronización incremental del repositorio que indica que el identificador `id` fue devuelto por el endpoint oficial en la ejecución más reciente.[^etl-personas-desaparecidas]

## Semántica Operacional

| Propiedad | Valor |
| :--- | :--- |
| **Código / Notación** | `true` |
| **Etiqueta Preferida** | Vigente en portal |
| **Concepto Padre (`skos:broader`)** | `concepts/estado_activo.md` |
| **Condición de Asignación** | Registro presente en la respuesta vigente de la API |

[^etl-personas-desaparecidas]: Observación directa de presencia en la API del Ministerio Público.
