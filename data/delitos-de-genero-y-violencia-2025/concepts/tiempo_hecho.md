---
type: concept
title: Desagregación Temporal del Hecho (hecho_*)
description: Componentes temporales (año, mes, día, día de semana y hora) reportados para la
  ocurrencia del hecho.
status: active
pref_label: Tiempo del hecho
alt_labels:
- hecho_gestion
- hecho_mes
- hecho_dia
- hecho_dia_semana
- hecho_hora
skos:
- https://schema.org/Date
- http://www.w3.org/2006/time#TemporalEntity
generated:
  by: agent:coordinator
  at: '2026-11-29T04:53:43Z'
sources:
- id: mp-datasets-delitos-de-genero-y-violencia-2025
  resource: https://portales.mp.gob.bo/datasets/delitos-de-genero-y-violencia-2025
  title: Portal Datos Abiertos Ministerio Público — Delitos de Género y Violencia 2025
---

# Desagregación Temporal del Hecho (hecho_*)

Conjunto de atributos enteros que descomponen la fecha y hora estimada del hecho investigado.[^mp-datasets-delitos-de-genero-y-violencia-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `hecho_gestion` | `integer` | Según cobertura del dataset | Año de ocurrencia del hecho (contiene valores atípicos históricos o de digitación en origen). |
| `hecho_mes` | `integer` | Según cobertura del dataset | Mes calendario de ocurrencia del hecho (1 a 12). |
| `hecho_dia` | `integer` | Según cobertura del dataset | Día del mes de ocurrencia del hecho (1 a 31). |
| `hecho_dia_semana` | `integer` | Según cobertura del dataset | Día de la semana de ocurrencia del hecho (1 a 7). |
| `hecho_hora` | `integer` | Según cobertura del dataset | Hora del día de ocurrencia del hecho (0 a 23). |

## Notas de Calidad y Dominio

- `hecho_gestion` puede contener valores atípicos heredados de captura en origen (por ejemplo `0`, `202`, `920`), por lo que no restringe `minimum`.
- En datasets con `hecho_hora`, las `08:00` suelen concentrar registros ingresados sin hora precisa del evento.

[^mp-datasets-delitos-de-genero-y-violencia-2025]: Portal Datos Abiertos Ministerio Público — Delitos de Género y Violencia 2025.
