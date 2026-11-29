---
type: concept
title: Fecha y Hora de Registro de la Denuncia (denuncia_fecha_hora)
description: Marca temporal de ingreso formal de la denuncia ante el Ministerio Público
  y sus componentes desagregados.
status: active
pref_label: Fecha de denuncia
alt_labels:
- denuncia_fecha_hora
- registro_denuncia_gestion
- registro_denuncia_mes
- registro_denuncia_dia
- registro_denuncia_dia_semana
- registro_denuncia_hora
skos:
- https://schema.org/DateTime
exact_match:
- https://schema.org/DateTime
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-casos-registrados-2025
  resource: https://portales.mp.gob.bo/datasets/casos-registrados-2025
  title: Portal Datos Abiertos Ministerio Público — Casos Registrados 2025
---

# Fecha y Hora de Registro de la Denuncia (denuncia_fecha_hora)

Registra el momento exacto en formato `DD-MM-YYYY HH:MM:SS` en que se formaliza la denuncia en sistema.[^mp-datasets-casos-registrados-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `denuncia_fecha_hora` | `datetime` | No nulo | Fecha y hora de registro formal de la denuncia en formato DD-MM-YYYY HH:MM:SS. |
| `registro_denuncia_gestion` | `integer` | No nulo | Año de registro formal de la denuncia. |
| `registro_denuncia_mes` | `integer` | No nulo | Mes de registro formal de la denuncia (1 a 12). |
| `registro_denuncia_dia` | `integer` | No nulo | Día del mes de registro formal de la denuncia (1 a 31). |
| `registro_denuncia_dia_semana` | `integer` | No nulo | Día de la semana de registro formal de la denuncia (1 a 7). |
| `registro_denuncia_hora` | `integer` | No nulo | Hora del día de registro formal de la denuncia (0 a 23). |

[^mp-datasets-casos-registrados-2025]: Portal Datos Abiertos Ministerio Público — Casos Registrados 2025.
