---
okf_version: '0.3'
type: dcat:Dataset
id: casos-registrados-2025
nature: tabular
title: Casos Registrados 2025 — Ministerio Público
description: Registros temporalizados de denuncias y casos penales ingresados en el
  Ministerio Público de Bolivia durante la gestión 2025.
license: CC0-1.0
status: active
tags:
- casos-registrados
- denuncias
- justicia
- ministerio-publico
- bolivia
dimensions:
- hecho_departamento
- tipo_denuncia
- victima_sexo
- denunciado_sexo
- denuncia_fecha_hora
skos:
- http://www.w3.org/ns/dcat#Dataset
- https://schema.org/Dataset
- https://schema.org/Event
spatial:
  country: BO
  granularity: municipality
temporal:
  start: '2025-01-01T00:37:34Z'
  end: '2025-12-31T23:49:52Z'
  frequency: weekly
  timezone: America/La_Paz
generated:
  by: process:extract_datasets
  at: '2026-12-20T17:20:27Z'
freshness:
  cadence: P7D
sources:
- id: mp-datasets-casos-registrados-2025
  resource: https://portales.mp.gob.bo/datasets/casos-registrados-2025
  title: Portal Datos Abiertos Ministerio Público — Casos Registrados 2025
contracts:
- type: datapackage
  path: ./datapackage.yaml
policy: allow_all
semantic_fields:
- field_name: hash
  concept_id: casos-registrados-2025:concepts/identificador_caso.md
  rdf_type: https://schema.org/identifier
  aggregation_behavior: count
- field_name: delito
  concept_id: casos-registrados-2025:concepts/delito.md
  rdf_type: https://schema.org/category
  aggregation_behavior: none
- field_name: hecho_gestion
  concept_id: casos-registrados-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_mes
  concept_id: casos-registrados-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_dia
  concept_id: casos-registrados-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_dia_semana
  concept_id: casos-registrados-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_hora
  concept_id: casos-registrados-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_departamento
  concept_id: casos-registrados-2025:concepts/ubicacion_hecho.md
  rdf_type: https://schema.org/addressRegion
  aggregation_behavior: none
  value_labels:
  - raw_value: SANTA CRUZ
    concept_id: casos-registrados-2025:concepts/depto_santa_cruz.md
    pref_label: Santa Cruz
    alt_labels:
    - SANTA CRUZ
    - Departamento de Santa Cruz
    - BO-S
    notation: SANTA CRUZ
  - raw_value: LA PAZ
    concept_id: casos-registrados-2025:concepts/depto_la_paz.md
    pref_label: La Paz
    alt_labels:
    - LA PAZ
    - Departamento de La Paz
    - BO-L
    notation: LA PAZ
  - raw_value: COCHABAMBA
    concept_id: casos-registrados-2025:concepts/depto_cochabamba.md
    pref_label: Cochabamba
    alt_labels:
    - COCHABAMBA
    - Departamento de Cochabamba
    - BO-C
    notation: COCHABAMBA
  - raw_value: TARIJA
    concept_id: casos-registrados-2025:concepts/depto_tarija.md
    pref_label: Tarija
    alt_labels:
    - TARIJA
    - Departamento de Tarija
    - BO-T
    notation: TARIJA
  - raw_value: CHUQUISACA
    concept_id: casos-registrados-2025:concepts/depto_chuquisaca.md
    pref_label: Chuquisaca
    alt_labels:
    - CHUQUISACA
    - Departamento de Chuquisaca
    - BO-H
    notation: CHUQUISACA
  - raw_value: POTOSI
    concept_id: casos-registrados-2025:concepts/depto_potosi.md
    pref_label: Potosí
    alt_labels:
    - POTOSI
    - Departamento de Potosí
    - BO-P
    notation: POTOSI
  - raw_value: ORURO
    concept_id: casos-registrados-2025:concepts/depto_oruro.md
    pref_label: Oruro
    alt_labels:
    - ORURO
    - Departamento de Oruro
    - BO-O
    notation: ORURO
  - raw_value: BENI
    concept_id: casos-registrados-2025:concepts/depto_beni.md
    pref_label: Beni
    alt_labels:
    - BENI
    - Departamento de Beni
    - BO-B
    notation: BENI
  - raw_value: PANDO
    concept_id: casos-registrados-2025:concepts/depto_pando.md
    pref_label: Pando
    alt_labels:
    - PANDO
    - Departamento de Pando
    - BO-N
    notation: PANDO
- field_name: hecho_municipio
  concept_id: casos-registrados-2025:concepts/ubicacion_hecho.md
  rdf_type: https://schema.org/addressLocality
  aggregation_behavior: none
- field_name: hecho_direccion
  concept_id: casos-registrados-2025:concepts/ubicacion_hecho.md
  rdf_type: https://schema.org/streetAddress
  aggregation_behavior: none
- field_name: denuncia_fecha_hora
  concept_id: casos-registrados-2025:concepts/fecha_denuncia.md
  rdf_type: https://schema.org/DateTime
  aggregation_behavior: none
- field_name: registro_denuncia_gestion
  concept_id: casos-registrados-2025:concepts/fecha_denuncia.md
  rdf_type: https://schema.org/DateTime
  aggregation_behavior: none
- field_name: registro_denuncia_mes
  concept_id: casos-registrados-2025:concepts/fecha_denuncia.md
  rdf_type: https://schema.org/DateTime
  aggregation_behavior: none
- field_name: registro_denuncia_dia
  concept_id: casos-registrados-2025:concepts/fecha_denuncia.md
  rdf_type: https://schema.org/DateTime
  aggregation_behavior: none
- field_name: registro_denuncia_dia_semana
  concept_id: casos-registrados-2025:concepts/fecha_denuncia.md
  rdf_type: https://schema.org/DateTime
  aggregation_behavior: none
- field_name: registro_denuncia_hora
  concept_id: casos-registrados-2025:concepts/fecha_denuncia.md
  rdf_type: https://schema.org/DateTime
  aggregation_behavior: none
- field_name: tipo_denuncia
  concept_id: casos-registrados-2025:concepts/tipo_denuncia.md
  rdf_type: https://schema.org/category
  aggregation_behavior: none
  value_labels:
  - raw_value: Escrita
    concept_id: casos-registrados-2025:concepts/tipo_denuncia_escrita.md
    pref_label: Denuncia Escrita
    alt_labels:
    - Escrita
    - Memorial de denuncia
    notation: Escrita
  - raw_value: Verbal
    concept_id: casos-registrados-2025:concepts/tipo_denuncia_verbal.md
    pref_label: Denuncia Verbal
    alt_labels:
    - Verbal
    - Denuncia oral
    notation: Verbal
  - raw_value: Acción directa
    concept_id: casos-registrados-2025:concepts/tipo_denuncia_accion_directa.md
    pref_label: Acción Directa
    alt_labels:
    - Acción directa
    - Intervención policial directa
    notation: Acción directa
  - raw_value: De oficio
    concept_id: casos-registrados-2025:concepts/tipo_denuncia_de_oficio.md
    pref_label: Denuncia De Oficio
    alt_labels:
    - De oficio
    - Impulso fiscal
    notation: De oficio
  - raw_value: Querella
    concept_id: casos-registrados-2025:concepts/tipo_denuncia_querella.md
    pref_label: Querella
    alt_labels:
    - Querella
    - Acusación particular
    notation: Querella
- field_name: Flagrancia
  concept_id: casos-registrados-2025:concepts/flagrancia.md
  rdf_type: https://schema.org/Boolean
  aggregation_behavior: none
  value_labels:
  - raw_value: Si
    concept_id: casos-registrados-2025:concepts/indicador_si.md
    pref_label: Sí
    alt_labels:
    - Si
    - Verdadero
    notation: Si
- field_name: Menores
  concept_id: casos-registrados-2025:concepts/involucramiento_menores.md
  rdf_type: https://schema.org/Boolean
  aggregation_behavior: none
  value_labels:
  - raw_value: Si
    concept_id: casos-registrados-2025:concepts/indicador_si.md
    pref_label: Sí
    alt_labels:
    - Si
    - Verdadero
    notation: Si
- field_name: victima_sexo
  concept_id: casos-registrados-2025:concepts/victima_demografia.md
  rdf_type: https://schema.org/gender
  aggregation_behavior: none
  value_labels:
  - raw_value: F
    concept_id: casos-registrados-2025:concepts/sexo_femenino.md
    pref_label: Femenino
    alt_labels:
    - Mujer
    - Femenina
    notation: F
    exact_match:
    - https://www.wikidata.org/wiki/Q6581072
  - raw_value: M
    concept_id: casos-registrados-2025:concepts/sexo_masculino.md
    pref_label: Masculino
    alt_labels:
    - Hombre
    - Varón
    notation: M
    exact_match:
    - https://www.wikidata.org/wiki/Q6581097
- field_name: victima_edad
  concept_id: casos-registrados-2025:concepts/victima_demografia.md
  rdf_type: https://schema.org/Number
  aggregation_behavior: none
- field_name: denunciado_sexo
  concept_id: casos-registrados-2025:concepts/denunciado_demografia.md
  rdf_type: https://schema.org/gender
  aggregation_behavior: none
  value_labels:
  - raw_value: F
    concept_id: casos-registrados-2025:concepts/sexo_femenino.md
    pref_label: Femenino
    alt_labels:
    - Mujer
    - Femenina
    notation: F
    exact_match:
    - https://www.wikidata.org/wiki/Q6581072
  - raw_value: M
    concept_id: casos-registrados-2025:concepts/sexo_masculino.md
    pref_label: Masculino
    alt_labels:
    - Hombre
    - Varón
    notation: M
    exact_match:
    - https://www.wikidata.org/wiki/Q6581097
- field_name: denunciado_edad
  concept_id: casos-registrados-2025:concepts/denunciado_demografia.md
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

# Casos Registrados 2025 — Ministerio Público

## Description & Domain Context

Registros temporalizados de denuncias y casos penales ingresados en el Ministerio Público de Bolivia durante la gestión 2025. Publicado en el portal de datos abiertos del Ministerio Público de Bolivia ([casos-registrados-2025](https://portales.mp.gob.bo/datasets/casos-registrados-2025)).[^mp-datasets-casos-registrados-2025]

El corte actual contiene **161,135** registros distribuidos en **23** columnas tabulares (`completeness = 0.8274`). Para respetar el límite de archivos en GitHub (<100 MiB) y evitar duplicación binaria, el paquete local publica únicamente la distribución CSV normalizada:

- `CASOS_REGISTRADOS 2025_publico__1.csv` (31.3 MiB, reflejado localmente)
- `CASOS_REGISTRADOS 2025_publico_1.json` (113.8 MiB, solo en portal origen)
- `CASOS_REGISTRADOS 2025_publico_1.xml` (154.1 MiB, solo en portal origen)

## Methodology, Scope & Biases

- **Duplicados en `hash`:** Se observan 22 hashes repetidos sobre 161,135 filas (`161,113` distintos), por lo que `hash` no se declara como `unique` ni `primaryKey`.
- **Valores atípicos en edades y año del hecho:** `victima_edad` (`-1790` a `2025`, 24.6% nulo), `denunciado_edad` (`-1784` a `2025`, 47.5% nulo) y `hecho_gestion` (`202` a `2026`, 13.2% nulo, con errores como `202`, `219`, `920`, `1019`) permanecen sin cota `minimum`.
- **Nulabilidad territorial parcial:** `hecho_departamento` y `hecho_municipio` presentan 491 nulos (0.3%), y `hecho_direccion` 13,459 nulos (8.4%).
- **Indicadores `Flagrancia` y `Menores`:** Con 99.0% y 98.8% de valores nulos respectivamente, codifican únicamente la presencia (`Si`) de la condición.

## Data Dictionary & Semantic Anchors

| Columna(s) | Tipo | Concepto Semántico | Descripción |
| :--- | :--- | :--- | :--- |
| `hash` | `string` | [identificador_caso.md](concepts/identificador_caso.md) | Identificador alfanumérico anonimizado del caso (no necesariamente único por desagregación de partes). |
| `delito` | `string` | [delito.md](concepts/delito.md) | Tipificación penal principal registrada en el caso. |
| `hecho_gestion`, `hecho_mes`, `hecho_dia`, `hecho_dia_semana`, `hecho_hora` | `integer` | [tiempo_hecho.md](concepts/tiempo_hecho.md) | Grupo semántico que cubre 5 columnas (Año de ocurrencia del hecho (contiene valores atípicos históricos o de digitación en origen).) |
| `hecho_departamento`, `hecho_municipio`, `hecho_direccion` | `string` | [ubicacion_hecho.md](concepts/ubicacion_hecho.md) | Grupo semántico que cubre 3 columnas (Departamento de Bolivia donde ocurrió el hecho.) |
| `denuncia_fecha_hora`, `registro_denuncia_gestion`, `registro_denuncia_mes`, `registro_denuncia_dia`, `registro_denuncia_dia_semana`, `registro_denuncia_hora` | `datetime`, `integer` | [fecha_denuncia.md](concepts/fecha_denuncia.md) | Grupo semántico que cubre 6 columnas (Fecha y hora de registro formal de la denuncia en formato DD-MM-YYYY HH:MM:SS.) |
| `tipo_denuncia` | `string` | [tipo_denuncia.md](concepts/tipo_denuncia.md) | Modalidad procesal de ingreso de la denuncia ante el Ministerio Público. |
| `Flagrancia` | `string` | [flagrancia.md](concepts/flagrancia.md) | Indicador de delito flagrante ('Si' cuando aplica; vacío en caso contrario). |
| `Menores` | `string` | [involucramiento_menores.md](concepts/involucramiento_menores.md) | Indicador de involucramiento de niñas, niños o adolescentes ('Si' cuando aplica; vacío en caso contrario). |
| `victima_sexo`, `victima_edad` | `integer`, `string` | [victima_demografia.md](concepts/victima_demografia.md) | Grupo semántico que cubre 2 columnas (Sexo registrado de la víctima (F o M).) |
| `denunciado_sexo`, `denunciado_edad` | `integer`, `string` | [denunciado_demografia.md](concepts/denunciado_demografia.md) | Grupo semántico que cubre 2 columnas (Sexo registrado de la persona denunciada (F o M).) |

## Operational Interaction & Example Queries

### Consulta SQL con DataMesh SDK

```bash
DATAMESH_CATALOG_DIR=./data datamesh sql 'SELECT tipo_denuncia, COUNT(*) AS total FROM "casos-registrados-2025:casos_registrados_2025_csv" GROUP BY tipo_denuncia ORDER BY total DESC'
```

### Validación Local

```bash
okf validate --json data/casos-registrados-2025
okf audit --json data/casos-registrados-2025
frictionless validate data/casos-registrados-2025/datapackage.yaml
```

[^mp-datasets-casos-registrados-2025]: Portal Datos Abiertos Ministerio Público — Casos Registrados 2025.
