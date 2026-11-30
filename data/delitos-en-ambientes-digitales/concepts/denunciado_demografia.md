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
- id: mp-datasets-delitos-en-ambientes-digitales
  resource: https://portales.mp.gob.bo/datasets/delitos-en-ambientes-digitales
  title: Portal Datos Abiertos Ministerio Público — Delitos en Ambientes Digitales
---

# Demografía del Denunciado (denunciado_sexo, denunciado_edad)

Variables demográficas de la persona sindicada o denunciada; presentan mayor nulabilidad cuando no se identifica al autor.[^mp-datasets-delitos-en-ambientes-digitales]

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

[^mp-datasets-delitos-en-ambientes-digitales]: Portal Datos Abiertos Ministerio Público — Delitos en Ambientes Digitales.
