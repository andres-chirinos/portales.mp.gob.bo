---
type: concept
title: Demografía del Agresor (agresor_sexo, agresor_edad)
description: Atributos demográficos básicos (sexo y edad) de la persona agresora en
  casos de violencia doméstica.
status: active
pref_label: Demografía del agresor
alt_labels:
- agresor_sexo
- agresor_edad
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

# Demografía del Agresor (agresor_sexo, agresor_edad)

Variables demográficas del presunto agresor en denuncias bajo el Art. 272 Bis.[^mp-datasets-violencia-domestica-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `agresor_sexo` | `string` | Nullable (10.0% nulo) | Código de sexo del agresor (`F` o `M`). |
| `agresor_edad` | `integer` | Nullable (21.2% nulo) | Edad registrada del agresor (incluye atípicos negativos en origen). |

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `F` | **Femenino** | [sexo_femenino.md](sexo_femenino.md) | Agresor registrado con sexo femenino. |
| `M` | **Masculino** | [sexo_masculino.md](sexo_masculino.md) | Agresor registrado con sexo masculino. |

[^mp-datasets-violencia-domestica-2025]: Portal Datos Abiertos Ministerio Público — Violencia Doméstica 2025.
