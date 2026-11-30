---
type: concept
title: Indicador de Flagrancia (Flagrancia)
description: Marca condicional que indica si el hecho fue atendido en situación de
  flagrancia delictiva.
status: active
pref_label: Flagrancia
alt_labels:
- Flagrancia
- Delito flagrante
skos:
- https://schema.org/Boolean
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-casos-registrados-2025
  resource: https://portales.mp.gob.bo/datasets/casos-registrados-2025
  title: Portal Datos Abiertos Ministerio Público — Casos Registrados 2025
---

# Indicador de Flagrancia (Flagrancia)

Campo disperso (mayormente nulo) que adopta el valor `Si` únicamente cuando existe flagrancia registrada.[^mp-datasets-casos-registrados-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `Flagrancia` | `string` | Nullable (>97% nulo) | Presenta valor `'Si'` cuando aplica. |

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `Si` | **Sí** | [indicador_si.md](indicador_si.md) | Condición afirmativa registrada en el campo. |

[^mp-datasets-casos-registrados-2025]: Portal Datos Abiertos Ministerio Público — Casos Registrados 2025.
