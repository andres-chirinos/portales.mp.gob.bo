---
type: concept
title: Indicador de Involucramiento de Menores (Menores)
description: Marca condicional que señala la participación o afectación de personas
  menores de edad en el caso.
status: active
pref_label: Involucramiento de menores
alt_labels:
- Menores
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

# Indicador de Involucramiento de Menores (Menores)

Campo disperso (~98.8% nulo) que registra el literal `Si` cuando existen menores involucrados en el expediente.[^mp-datasets-casos-registrados-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `Menores` | `string` | Nullable (~98.8% nulo) | Presenta valor `'Si'` cuando aplica. |

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `Si` | **Sí** | [indicador_si.md](indicador_si.md) | Condición afirmativa registrada en el campo. |

[^mp-datasets-casos-registrados-2025]: Portal Datos Abiertos Ministerio Público — Casos Registrados 2025.
