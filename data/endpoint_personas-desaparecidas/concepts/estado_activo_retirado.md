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
  by: "agent:okf-docs"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: etl-personas-desaparecidas
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-desaparecidas"
    title: "Seguimiento histórico de bajas en la API del Ministerio Público"
---

# Retirado del portal (`activo = false`)

Estado derivado durante la sincronización incremental del repositorio que preserva registros históricos previamente observados que dejaron de aparecer en el listado público vigente (por ejemplo, por aparición de la persona, cierre o actualización de estado procesal).[^etl-personas-desaparecidas]

## Semántica Operacional

| Propiedad | Valor |
| :--- | :--- |
| **Código / Notación** | `false` |
| **Etiqueta Preferida** | Retirado del portal |
| **Concepto Padre (`skos:broader`)** | `concepts/estado_activo.md` |
| **Condición de Asignación** | `id` presente en histórico local y ausente en la extracción más reciente |

[^etl-personas-desaparecidas]: Seguimiento histórico de bajas en la API del Ministerio Público.
