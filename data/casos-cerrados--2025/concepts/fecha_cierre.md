---
type: concept
title: Fecha y Hora de Cierre del Caso (fecha_hora_cierre)
description: Marca temporal del cierre procesal o administrativo del caso en formato
  DD-MM-YYYY HH:MM:SS.
status: active
pref_label: Fecha y hora de cierre
alt_labels:
- fecha_hora_cierre
skos:
- https://schema.org/DateTime
exact_match:
- https://schema.org/DateTime
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-casos-cerrados-2025
  resource: https://portales.mp.gob.bo/datasets/casos-cerrados-2025
  title: Portal Datos Abiertos Ministerio Público — Casos Cerrados 2025
---

# Fecha y Hora de Cierre del Caso (fecha_hora_cierre)

Timestamp obligatorio que marca el cierre del caso en la gestión 2025.[^mp-datasets-casos-cerrados-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `fecha_hora_cierre` | `datetime` | No nulo | Fecha y hora de cierre en formato `%d-%m-%Y %H:%M:%S`. |

[^mp-datasets-casos-cerrados-2025]: Portal Datos Abiertos Ministerio Público — Casos Cerrados 2025.
