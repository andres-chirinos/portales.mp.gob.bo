---
type: concept
title: Demografía del Denunciado (denunciado_sexo, denunciado_edad)
description: Atributos demográficos básicos (sexo y edad) de la persona denunciada.
status: active
pref_label: Demografía del denunciado
alt_labels:
- denunciado_sexo
- denunciado_edad
skos:
- https://schema.org/Person
- https://schema.org/gender
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-casos-registrados-2025
  resource: https://portales.mp.gob.bo/datasets/casos-registrados-2025
  title: Portal Datos Abiertos Ministerio Público — Casos Registrados 2025
---

# Demografía del Denunciado (denunciado_sexo, denunciado_edad)

Variables demográficas de la persona sindicada o denunciada; presentan mayor nulabilidad cuando no se identifica al autor.[^mp-datasets-casos-registrados-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `denunciado_sexo` | `string` | Nullable | Código de sexo del denunciado (`F` o `M`). |
| `denunciado_edad` | `integer` | Nullable | Edad registrada del denunciado (sin cota `minimum: 0` por anomalías en origen). |

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `F` | **Femenino** | [sexo_femenino.md](sexo_femenino.md) | Denunciado registrado con sexo femenino. |
| `M` | **Masculino** | [sexo_masculino.md](sexo_masculino.md) | Denunciado registrado con sexo masculino. |

[^mp-datasets-casos-registrados-2025]: Portal Datos Abiertos Ministerio Público — Casos Registrados 2025.
