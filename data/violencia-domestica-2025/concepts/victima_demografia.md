---
type: concept
title: Demografía de la Víctima (victima_sexo, victima_edad)
description: Atributos demográficos básicos (sexo y edad) registrados para la víctima
  del hecho.
status: active
pref_label: Demografía de la víctima
alt_labels:
- victima_sexo
- victima_edad
skos:
- https://schema.org/Person
- https://schema.org/gender
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-violencia-domestica-2025
  resource: https://portales.mp.gob.bo/datasets/violencia-domestica-2025
  title: Portal Datos Abiertos Ministerio Público — Violencia Doméstica 2025
---

# Demografía de la Víctima (victima_sexo, victima_edad)

Variables demográficas de la víctima. El sexo se codifica como `F`/`M` y la edad como entero sujeto a anomalías de origen.[^mp-datasets-violencia-domestica-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `victima_sexo` | `string` | Nullable | Código de sexo de la víctima (`F` o `M`). |
| `victima_edad` | `integer` | Nullable | Edad registrada de la víctima (sin cota `minimum: 0` por errores históricos en origen). |

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `F` | **Femenino** | [sexo_femenino.md](sexo_femenino.md) | Víctima registrada con sexo femenino. |
| `M` | **Masculino** | [sexo_masculino.md](sexo_masculino.md) | Víctima registrada con sexo masculino. |

[^mp-datasets-violencia-domestica-2025]: Portal Datos Abiertos Ministerio Público — Violencia Doméstica 2025.
