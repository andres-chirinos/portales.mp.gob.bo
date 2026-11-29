---
type: concept
title: Identificador Anonimizado del Caso (hash)
description: Código alfanumérico anonimizado que identifica cada caso publicado en
  los datasets abiertos del Ministerio Público.
status: active
pref_label: Identificador anonimizado del caso
alt_labels:
- hash
- Código de caso
skos:
- https://schema.org/identifier
exact_match:
- https://schema.org/identifier
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-violencia-domestica-2025
  resource: https://portales.mp.gob.bo/datasets/violencia-domestica-2025
  title: Portal Datos Abiertos Ministerio Público — Violencia Doméstica 2025
---

# Identificador Anonimizado del Caso (hash)

Identificador opaco publicado por el Ministerio Público para agrupar o referenciar denuncias sin exponer el CUD interno.[^mp-datasets-violencia-domestica-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `hash` | `string` | No nulo | Código hash del caso. |

## Notas de Calidad y Dominio

- El campo presenta hashes repetidos cuando un mismo caso agrupa múltiples víctimas o denunciados, por lo que no se declara como clave primaria ni única.

[^mp-datasets-violencia-domestica-2025]: Portal Datos Abiertos Ministerio Público — Violencia Doméstica 2025.
