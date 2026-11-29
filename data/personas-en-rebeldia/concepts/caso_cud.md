---
type: concept
title: Código Único de Denuncia Enmascarado (caso_cud)
description: Código Único de Denuncia (CUD) del caso penal con los dígitos finales
  ocultos mediante asteriscos.
status: active
pref_label: Caso CUD enmascarado
alt_labels:
- caso_cud
- CUD
skos:
- https://schema.org/identifier
exact_match:
- https://schema.org/identifier
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-personas-en-rebeldia
  resource: https://portales.mp.gob.bo/datasets/personas-en-rebeldia
  title: Portal Datos Abiertos Ministerio Público — Personas en Rebeldía (Portal Datasets)
---

# Código Único de Denuncia Enmascarado (caso_cud)

Identificador del expediente penal enmascarado en origen (por ejemplo `201************`), con 380 prefijos visibles sobre 29,838 filas.[^mp-datasets-personas-en-rebeldia]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `caso_cud` | `string` | No nulo | CUD parcialmente enmascarado. |

[^mp-datasets-personas-en-rebeldia]: Portal Datos Abiertos Ministerio Público — Personas en Rebeldía (Portal Datasets).
