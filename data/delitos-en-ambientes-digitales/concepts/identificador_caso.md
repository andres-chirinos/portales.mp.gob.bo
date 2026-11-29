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
- id: mp-datasets-delitos-en-ambientes-digitales
  resource: https://portales.mp.gob.bo/datasets/delitos-en-ambientes-digitales
  title: Portal Datos Abiertos Ministerio Público — Delitos en Ambientes Digitales
---

# Identificador Anonimizado del Caso (hash)

Identificador opaco publicado por el Ministerio Público para agrupar o referenciar denuncias sin exponer el CUD interno.[^mp-datasets-delitos-en-ambientes-digitales]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `hash` | `string` | No nulo | Código hash del caso. |

## Notas de Calidad y Dominio

- En este corte de 65 registros todos los valores de `hash` son distintos (`65/65`), pero no se impone `unique: true` por compatibilidad con desagregaciones multi-sujeto.

[^mp-datasets-delitos-en-ambientes-digitales]: Portal Datos Abiertos Ministerio Público — Delitos en Ambientes Digitales.
