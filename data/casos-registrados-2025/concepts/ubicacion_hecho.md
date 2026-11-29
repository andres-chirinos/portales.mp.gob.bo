---
type: concept
title: Ubicación Territorial del Hecho (hecho_departamento, hecho_municipio, hecho_direccion)
description: Desagregación geográfica administrativa (departamento, municipio y dirección)
  del lugar donde ocurrió el hecho.
status: active
pref_label: Ubicación del hecho
alt_labels:
- hecho_departamento
- hecho_municipio
- hecho_direccion
skos:
- https://schema.org/Place
- https://schema.org/addressRegion
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-casos-registrados-2025
  resource: https://portales.mp.gob.bo/datasets/casos-registrados-2025
  title: Portal Datos Abiertos Ministerio Público — Casos Registrados 2025
---

# Ubicación Territorial del Hecho (hecho_departamento, hecho_municipio, hecho_direccion)

Atributos territoriales del hecho denunciado según la división político-administrativa de Bolivia.[^mp-datasets-casos-registrados-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `hecho_departamento` | `string` | Según cobertura del dataset | Departamento de Bolivia donde ocurrió el hecho. |
| `hecho_municipio` | `string` | Según cobertura del dataset | Municipio donde ocurrió el hecho. |
| `hecho_direccion` | `string` | Según cobertura del dataset | Dirección o referencia textual del lugar donde ocurrió el hecho. |

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `SANTA CRUZ` | **Santa Cruz** | [depto_santa_cruz.md](depto_santa_cruz.md) | Departamento de Santa Cruz (BO-S). |
| `LA PAZ` | **La Paz** | [depto_la_paz.md](depto_la_paz.md) | Departamento de La Paz (BO-L). |
| `COCHABAMBA` | **Cochabamba** | [depto_cochabamba.md](depto_cochabamba.md) | Departamento de Cochabamba (BO-C). |
| `TARIJA` | **Tarija** | [depto_tarija.md](depto_tarija.md) | Departamento de Tarija (BO-T). |
| `CHUQUISACA` | **Chuquisaca** | [depto_chuquisaca.md](depto_chuquisaca.md) | Departamento de Chuquisaca (BO-H). |
| `POTOSI` | **Potosí** | [depto_potosi.md](depto_potosi.md) | Departamento de Potosí (BO-P). |
| `ORURO` | **Oruro** | [depto_oruro.md](depto_oruro.md) | Departamento de Oruro (BO-O). |
| `BENI` | **Beni** | [depto_beni.md](depto_beni.md) | Departamento de Beni (BO-B). |
| `PANDO` | **Pando** | [depto_pando.md](depto_pando.md) | Departamento de Pando (BO-N). |

[^mp-datasets-casos-registrados-2025]: Portal Datos Abiertos Ministerio Público — Casos Registrados 2025.
