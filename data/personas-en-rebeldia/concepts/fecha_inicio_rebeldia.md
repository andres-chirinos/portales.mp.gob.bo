---
type: concept
title: Fecha de Inicio de Rebeldía (fecha_inicio)
description: Fecha de declaratoria de rebeldía procesal registrada en formato D/M/YYYY.
status: active
pref_label: Fecha de inicio de rebeldía
alt_labels:
- fecha_inicio
skos:
- https://schema.org/Date
exact_match:
- https://schema.org/Date
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-personas-en-rebeldia
  resource: https://portales.mp.gob.bo/datasets/personas-en-rebeldia
  title: Portal Datos Abiertos Ministerio Público — Personas en Rebeldía (Portal Datasets)
---

# Fecha de Inicio de Rebeldía (fecha_inicio)

Fecha obligatoria en formato sin ceros iniciales (`%d/%m/%Y`, ejemplo `23/5/2023`) que indica cuándo se declaró la rebeldía.[^mp-datasets-personas-en-rebeldia]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `fecha_inicio` | `date` | No nulo | Fecha en formato `%d/%m/%Y`. |

## Notas de Calidad y Dominio

- Presenta valores extremos históricos o futuros erróneos desde `1988-07-19` hasta `2029-03-17`.

[^mp-datasets-personas-en-rebeldia]: Portal Datos Abiertos Ministerio Público — Personas en Rebeldía (Portal Datasets).
