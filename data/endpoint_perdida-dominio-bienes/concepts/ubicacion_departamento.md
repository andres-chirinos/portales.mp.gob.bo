---
type: concept
title: "Departamento de Ubicación del Bien (ubicacion_departamento)"
description: "Departamento de Bolivia registrado en el subobjeto ubicacion del bien sujeto a pérdida de dominio."
status: active
pref_label: "Departamento de ubicación"
alt_labels:
  - "ubicacion_departamento"
  - "Departamento"
skos:
  - "https://schema.org/addressRegion"
exact_match:
  - "https://schema.org/addressRegion"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-perdida-dominio-bienes-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes"
    title: "API Portal Web Ministerio Público — Pérdida de Dominio de Bienes"
---

# Departamento de Ubicación (`ubicacion_departamento`)

Variable categórica nullable (`97.1 %` nula en el corte inicial de `450` filas; `13` registros poblados) que indica el departamento de Bolivia donde se ubica el bien.[^mp-perdida-dominio-bienes-api]

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Frecuencia (n=13 no nulos) |
| :--- | :--- | :--- | :--- |
| `TARIJA` | **Departamento de Tarija** | [depto_tarija.md](depto_tarija.md) | 4 |
| `BENI` | **Departamento del Beni** | [depto_beni.md](depto_beni.md) | 3 |
| `COCHABAMBA` | **Departamento de Cochabamba** | [depto_cochabamba.md](depto_cochabamba.md) | 3 |
| `SANTA CRUZ` | **Departamento de Santa Cruz** | [depto_santa_cruz.md](depto_santa_cruz.md) | 2 |
| `POTOSÍ` | **Departamento de Potosí** | [depto_potosi.md](depto_potosi.md) | 1 |

[^mp-perdida-dominio-bienes-api]: API Portal Web Ministerio Público — Pérdida de Dominio de Bienes.
