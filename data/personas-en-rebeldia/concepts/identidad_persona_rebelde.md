---
type: concept
title: Identidad de la Persona Declarada en Rebeldía (nombre_completo, persona_ci,
  persona_edad)
description: Atributos nominales, documento de identidad enmascarado y edad de la
  persona declarada en rebeldía.
status: active
pref_label: Identidad de persona rebelde
alt_labels:
- nombre_completo
- persona_ci
- persona_edad
skos:
- https://schema.org/Person
- https://schema.org/name
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-personas-en-rebeldia
  resource: https://portales.mp.gob.bo/datasets/personas-en-rebeldia
  title: Portal Datos Abiertos Ministerio Público — Personas en Rebeldía (Portal Datasets)
---

# Identidad de la Persona Declarada en Rebeldía (nombre_completo, persona_ci, persona_edad)

Conjunto de tres campos de identificación publicados en el dataset de personas en rebeldía.[^mp-datasets-personas-en-rebeldia]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `nombre_completo` | `string` | No nulo | Nombre completo de la persona. |
| `persona_ci` | `string` | No nulo | Cédula de identidad enmascarada con asteriscos (ej. `481****`). |
| `persona_edad` | `integer` | Nullable (0.8% nulo) | Edad registrada en fecha de denuncia (rango observado `-5` a `826`). |

[^mp-datasets-personas-en-rebeldia]: Portal Datos Abiertos Ministerio Público — Personas en Rebeldía (Portal Datasets).
