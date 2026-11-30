---
type: concept
title: Fecha y Hora de Registro de la Denuncia (denuncia_fecha_hora)
description: Marca temporal de ingreso formal de la denuncia ante el Ministerio Público
  y sus componentes desagregados.
status: active
pref_label: Fecha de denuncia
alt_labels:
- denuncia_fecha_hora
skos:
- https://schema.org/DateTime
exact_match:
- https://schema.org/DateTime
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-violencia-domestica-2025
  resource: https://portales.mp.gob.bo/datasets/violencia-domestica-2025
  title: Portal Datos Abiertos Ministerio Público — Violencia Doméstica 2025
---

# Fecha y Hora de Registro de la Denuncia (denuncia_fecha_hora)

Registra el momento exacto en formato `DD-MM-YYYY HH:MM:SS` en que se formaliza la denuncia en sistema.[^mp-datasets-violencia-domestica-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `denuncia_fecha_hora` | `datetime` | No nulo | Fecha y hora de registro formal de la denuncia en formato DD-MM-YYYY HH:MM:SS. |

[^mp-datasets-violencia-domestica-2025]: Portal Datos Abiertos Ministerio Público — Violencia Doméstica 2025.
