---
type: concept
title: "Departamento de Emisión del Edicto (ubicacion_departamento)"
description: "Departamento de Bolivia donde se emite o radica la fiscalía que publica el edicto."
status: active
pref_label: "Departamento de emisión"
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
  - id: mp-edictos-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos"
    title: "API Portal Web Ministerio Público — Edictos"
---

# Departamento de Emisión (`ubicacion_departamento`)

Variable categórica obligatoria (`string`, proveniente de `ubicacion.departamento`) con `6` departamentos observados en el corte inicial de `59` edictos.[^mp-edictos-api]

## Categorías y Valores Observados

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Frecuencia (muestra n=59) |
| :--- | :--- | :--- | :--- |
| `CHUQUISACA` | **Departamento de Chuquisaca** | [depto_chuquisaca.md](depto_chuquisaca.md) | 18 |
| `ORURO` | **Departamento de Oruro** | [depto_oruro.md](depto_oruro.md) | 14 |
| `LA PAZ` | **Departamento de La Paz** | [depto_la_paz.md](depto_la_paz.md) | 14 |
| `POTOSÍ` | **Departamento de Potosí** | [depto_potosi.md](depto_potosi.md) | 5 |
| `COCHABAMBA` | **Departamento de Cochabamba** | [depto_cochabamba.md](depto_cochabamba.md) | 5 |
| `SANTA CRUZ` | **Departamento de Santa Cruz** | [depto_santa_cruz.md](depto_santa_cruz.md) | 3 |

[^mp-edictos-api]: API Portal Web Ministerio Público — Edictos.
