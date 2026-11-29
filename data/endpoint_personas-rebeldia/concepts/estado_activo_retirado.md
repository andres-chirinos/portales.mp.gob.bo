---
type: concept
title: "Estado Activo: Retirado del portal (false)"
description: "Indica que el registro fue observado históricamente pero ya no aparece en la respuesta vigente del portal público."
status: active
pref_label: "Retirado del portal"
alt_labels:
  - "Inactivo"
  - "No listado"
  - "false"
notation: "false"
broader:
  - "concepts/estado_activo.md"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: etl-mp-endpoints
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia"
    title: "Seguimiento histórico de bajas en la API del Ministerio Público"
---

# Retirado del portal (`activo = false`)

Estado derivado durante la sincronización incremental que preserva registros históricos previamente observados que dejaron de aparecer en el listado público vigente (por ejemplo, por revocatoria de rebeldía o conclusión del acto procesal).[^etl-mp-endpoints]

## Semántica Operacional

| Propiedad | Valor |
| :--- | :--- |
| **Código / Notación** | `false` |
| **Etiqueta Preferida** | Retirado del portal |
| **Concepto Padre (`skos:broader`)** | `concepts/estado_activo.md` |
| **Condición de Asignación** | `row_hash` presente en histórico local y ausente en la extracción más reciente |

[^etl-mp-endpoints]: Seguimiento histórico de bajas en la API del Ministerio Público.
