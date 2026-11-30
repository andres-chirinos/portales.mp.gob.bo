---
type: concept
title: Discapacidad de la Víctima (victima_discapacidad)
description: Tipo de discapacidad reportada para la víctima en denuncias de violencia
  familiar o doméstica.
status: active
pref_label: Discapacidad de la víctima
alt_labels:
- victima_discapacidad
skos:
- https://schema.org/category
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-violencia-domestica-2025
  resource: https://portales.mp.gob.bo/datasets/violencia-domestica-2025
  title: Portal Datos Abiertos Ministerio Público — Violencia Doméstica 2025
---

# Discapacidad de la Víctima (victima_discapacidad)

Variable categórica opcional (77.6% nula) que clasifica cinco tipos de discapacidad registrados.[^mp-datasets-violencia-domestica-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `victima_discapacidad` | `string` | Nullable (77.6% nulo) | Tipo de discapacidad reportada. |

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `Visual` | **Discapacidad Visual** | [discapacidad_visual.md](discapacidad_visual.md) | Limitación total o parcial de la función visual registrada en la víctima. |
| `Intelectual` | **Discapacidad Intelectual** | [discapacidad_intelectual.md](discapacidad_intelectual.md) | Limitación significativa en el funcionamiento intelectual y conducta adaptativa. |
| `Mental o Psíquica` | **Discapacidad Mental o Psíquica** | [discapacidad_mental_psiquica.md](discapacidad_mental_psiquica.md) | Afectación de salud mental o psíquica registrada en el formulario fiscal. |
| `Auditiva` | **Discapacidad Auditiva** | [discapacidad_auditiva.md](discapacidad_auditiva.md) | Limitación total o parcial de la audición. |
| `Física` | **Discapacidad Física** | [discapacidad_fisica.md](discapacidad_fisica.md) | Limitación física o motriz registrada en la víctima. |

[^mp-datasets-violencia-domestica-2025]: Portal Datos Abiertos Ministerio Público — Violencia Doméstica 2025.
