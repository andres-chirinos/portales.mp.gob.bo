---
okf_version: '0.3'
type: dcat:Dataset
id: personas-en-rebeldia
nature: tabular
title: Personas en Rebeldía (Portal Datasets) — Ministerio Público
description: Listado público descargable de personas declaradas en rebeldía procesal
  publicado en la sección de Datasets del Ministerio Público de Bolivia.
license: CC0-1.0
status: active
tags:
- rebeldia
- procesos-penales
- justicia
- ministerio-publico
- bolivia
dimensions:
- fecha_inicio
- persona_edad
skos:
- http://www.w3.org/ns/dcat#Dataset
- https://schema.org/Dataset
- https://schema.org/Person
spatial:
  country: BO
  granularity: country
temporal:
  start: '1988-07-19T00:00:00Z'
  end: '2029-03-17T00:00:00Z'
  frequency: weekly
  timezone: America/La_Paz
generated:
  by: process:extract_datasets
  at: '2026-12-20T17:20:27Z'
freshness:
  cadence: P7D
sources:
- id: mp-datasets-personas-en-rebeldia
  resource: https://portales.mp.gob.bo/datasets/personas-en-rebeldia
  title: Portal Datos Abiertos Ministerio Público — Personas en Rebeldía (Portal Datasets)
contracts:
- type: datapackage
  path: ./datapackage.yaml
policy: allow_all
semantic_fields:
- field_name: fecha_inicio
  concept_id: personas-en-rebeldia:concepts/fecha_inicio_rebeldia.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: caso_cud
  concept_id: personas-en-rebeldia:concepts/caso_cud.md
  rdf_type: https://schema.org/identifier
  aggregation_behavior: count
- field_name: nombre_completo
  concept_id: personas-en-rebeldia:concepts/identidad_persona_rebelde.md
  rdf_type: https://schema.org/name
  aggregation_behavior: none
- field_name: persona_ci
  concept_id: personas-en-rebeldia:concepts/identidad_persona_rebelde.md
  rdf_type: https://schema.org/identifier
  aggregation_behavior: none
- field_name: persona_edad
  concept_id: personas-en-rebeldia:concepts/identidad_persona_rebelde.md
  rdf_type: https://schema.org/Number
  aggregation_behavior: none
lineage:
  version: 1.0.0
  updated_at: '2026-12-20T17:20:27Z'
  transformations:
  - step: extract_datasets_portal
    tool: scripts/extract_datasets.py
    hash: sha256:de9942be31013ecd15bbc477464bafc43a0a42e7dcccf9b8ed21185140e4d8eb
---

# Personas en Rebeldía (Portal Datasets) — Ministerio Público

## Description & Domain Context

Listado público descargable de personas declaradas en rebeldía procesal publicado en la sección de Datasets del Ministerio Público de Bolivia. Publicado en el portal de datos abiertos del Ministerio Público de Bolivia ([personas-en-rebeldia](https://portales.mp.gob.bo/datasets/personas-en-rebeldia)).[^mp-datasets-personas-en-rebeldia]

El corte actual contiene **29,838** registros distribuidos en **5** columnas tabulares (`completeness = 0.9984`). Para respetar el límite de archivos en GitHub (<100 MiB) y evitar duplicación binaria, el paquete local publica únicamente la distribución CSV normalizada:

- `PERSONAS_EN REBELDIA_publico__1.csv` (2.0 MiB, reflejado localmente)
- `PERSONAS_EN REBELDIA_publico_1.json` (5.3 MB, enlace de origen)
- `PERSONAS_EN REBELDIA_publico_1.xml` (7.1 MB, enlace de origen)

## Methodology, Scope & Biases

- **Enmascaramiento parcial de identificadores:** Los campos `caso_cud` (ej. `201************`, 380 prefijos distintos) y `persona_ci` (ej. `481****`, 1,497 prefijos distintos) están truncados/ofuscados con asteriscos por privacidad, impidiendo su uso como claves únicas.
- **Formato de fecha sin ceros iniciales:** `fecha_inicio` utiliza formato `D/M/YYYY` sin relleno (ej. `23/5/2023`) e incluye fechas extremas o futuras erróneas (`1988-07-19` hasta `2029-03-17`).
- **Valores atípicos en `persona_edad`:** Se observan edades inválidas en origen entre `-5` y `826` (0.8% nulo), por lo que no se impone `minimum: 0`.
- **Diferencia respecto al endpoint dinámico:** Este archivo proviene del portal `portales.mp.gob.bo/datasets/personas-en-rebeldia` y es complementario al bundle `data/endpoint_personas-rebeldia/`.

## Data Dictionary & Semantic Anchors

| Columna(s) | Tipo | Concepto Semántico | Descripción |
| :--- | :--- | :--- | :--- |
| `fecha_inicio` | `date` | [fecha_inicio_rebeldia.md](concepts/fecha_inicio_rebeldia.md) | Fecha de declaratoria de rebeldía en formato D/M/YYYY sin ceros iniciales. |
| `caso_cud` | `string` | [caso_cud.md](concepts/caso_cud.md) | Código Único de Denuncia (CUD) parcialmente enmascarado con asteriscos por privacidad. |
| `nombre_completo`, `persona_ci`, `persona_edad` | `integer`, `string` | [identidad_persona_rebelde.md](concepts/identidad_persona_rebelde.md) | Grupo semántico que cubre 3 columnas (Nombre completo de la persona declarada en rebeldía.) |

## Operational Interaction & Example Queries

### Consulta SQL con DataMesh SDK

```bash
DATAMESH_CATALOG_DIR=./data datamesh sql 'SELECT COUNT(*) AS total_registros, COUNT(DISTINCT nombre_completo) AS personas_distintas FROM "personas-en-rebeldia:personas_en_rebeldia_csv"'
```

### Validación Local

```bash
okf validate --json data/personas-en-rebeldia
okf audit --json data/personas-en-rebeldia
frictionless validate data/personas-en-rebeldia/datapackage.yaml
```

[^mp-datasets-personas-en-rebeldia]: Portal Datos Abiertos Ministerio Público — Personas en Rebeldía (Portal Datasets).
