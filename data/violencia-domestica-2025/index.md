---
okf_version: '0.3'
type: dcat:Dataset
id: violencia-domestica-2025
nature: tabular
title: Violencia Doméstica 2025 — Ministerio Público
description: Registros temporalizados de denuncias por violencia familiar o doméstica
  (Art. 272 Bis) publicados por el Ministerio Público de Bolivia en la gestión 2025.
license: CC0-1.0
status: active
tags:
- violencia-domestica
- ley-348
- justicia
- ministerio-publico
- bolivia
dimensions:
- hecho_departamento
- victima_sexo
- agresor_sexo
- victima_discapacidad
- victima_nivel_educacion
skos:
- http://www.w3.org/ns/dcat#Dataset
- https://schema.org/Dataset
- https://schema.org/Event
spatial:
  country: BO
  granularity: municipality
temporal:
  start: '2025-01-01T00:48:20Z'
  end: '2025-12-31T23:26:02Z'
  frequency: weekly
  timezone: America/La_Paz
generated:
  by: process:extract_datasets
  at: '2026-11-28T18:05:00Z'
freshness:
  cadence: P7D
sources:
- id: mp-datasets-violencia-domestica-2025
  resource: https://portales.mp.gob.bo/datasets/violencia-domestica-2025
  title: Portal Datos Abiertos Ministerio Público — Violencia Doméstica 2025
contracts:
- type: datapackage
  path: ./datapackage.yaml
policy: allow_all
semantic_fields:
- field_name: hash
  concept_id: violencia-domestica-2025:concepts/identificador_caso.md
  rdf_type: https://schema.org/identifier
  aggregation_behavior: count
- field_name: delito
  concept_id: violencia-domestica-2025:concepts/delito.md
  rdf_type: https://schema.org/category
  aggregation_behavior: none
  value_labels:
  - raw_value: Violencia Familiar o Doméstica, Art.272 Bis.
    concept_id: violencia-domestica-2025:concepts/delito_violencia_familiar_domestica.md
    pref_label: Violencia Familiar o Doméstica (Art. 272 Bis CP)
    alt_labels:
    - Violencia Doméstica Art.272 Bis
    - Violencia Familiar o Doméstica
    notation: Violencia Familiar o Doméstica, Art.272 Bis.
- field_name: hecho_gestion
  concept_id: violencia-domestica-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_mes
  concept_id: violencia-domestica-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_dia
  concept_id: violencia-domestica-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_dia_semana
  concept_id: violencia-domestica-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_hora
  concept_id: violencia-domestica-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_departamento
  concept_id: violencia-domestica-2025:concepts/ubicacion_hecho.md
  rdf_type: https://schema.org/addressRegion
  aggregation_behavior: none
  value_labels:
  - raw_value: SANTA CRUZ
    concept_id: violencia-domestica-2025:concepts/depto_santa_cruz.md
    pref_label: Santa Cruz
    alt_labels:
    - SANTA CRUZ
    - Departamento de Santa Cruz
    - BO-S
    notation: SANTA CRUZ
  - raw_value: LA PAZ
    concept_id: violencia-domestica-2025:concepts/depto_la_paz.md
    pref_label: La Paz
    alt_labels:
    - LA PAZ
    - Departamento de La Paz
    - BO-L
    notation: LA PAZ
  - raw_value: COCHABAMBA
    concept_id: violencia-domestica-2025:concepts/depto_cochabamba.md
    pref_label: Cochabamba
    alt_labels:
    - COCHABAMBA
    - Departamento de Cochabamba
    - BO-C
    notation: COCHABAMBA
  - raw_value: TARIJA
    concept_id: violencia-domestica-2025:concepts/depto_tarija.md
    pref_label: Tarija
    alt_labels:
    - TARIJA
    - Departamento de Tarija
    - BO-T
    notation: TARIJA
  - raw_value: CHUQUISACA
    concept_id: violencia-domestica-2025:concepts/depto_chuquisaca.md
    pref_label: Chuquisaca
    alt_labels:
    - CHUQUISACA
    - Departamento de Chuquisaca
    - BO-H
    notation: CHUQUISACA
  - raw_value: POTOSI
    concept_id: violencia-domestica-2025:concepts/depto_potosi.md
    pref_label: Potosí
    alt_labels:
    - POTOSI
    - Departamento de Potosí
    - BO-P
    notation: POTOSI
  - raw_value: ORURO
    concept_id: violencia-domestica-2025:concepts/depto_oruro.md
    pref_label: Oruro
    alt_labels:
    - ORURO
    - Departamento de Oruro
    - BO-O
    notation: ORURO
  - raw_value: BENI
    concept_id: violencia-domestica-2025:concepts/depto_beni.md
    pref_label: Beni
    alt_labels:
    - BENI
    - Departamento de Beni
    - BO-B
    notation: BENI
  - raw_value: PANDO
    concept_id: violencia-domestica-2025:concepts/depto_pando.md
    pref_label: Pando
    alt_labels:
    - PANDO
    - Departamento de Pando
    - BO-N
    notation: PANDO
- field_name: hecho_municipio
  concept_id: violencia-domestica-2025:concepts/ubicacion_hecho.md
  rdf_type: https://schema.org/addressLocality
  aggregation_behavior: none
- field_name: denuncia_fecha_hora
  concept_id: violencia-domestica-2025:concepts/fecha_denuncia.md
  rdf_type: https://schema.org/DateTime
  aggregation_behavior: none
- field_name: agresor_sexo
  concept_id: violencia-domestica-2025:concepts/agresor_demografia.md
  rdf_type: https://schema.org/gender
  aggregation_behavior: none
  value_labels:
  - raw_value: F
    concept_id: violencia-domestica-2025:concepts/sexo_femenino.md
    pref_label: Femenino
    alt_labels:
    - Mujer
    - Femenina
    notation: F
    exact_match:
    - https://www.wikidata.org/wiki/Q6581072
  - raw_value: M
    concept_id: violencia-domestica-2025:concepts/sexo_masculino.md
    pref_label: Masculino
    alt_labels:
    - Hombre
    - Varón
    notation: M
    exact_match:
    - https://www.wikidata.org/wiki/Q6581097
- field_name: agresor_edad
  concept_id: violencia-domestica-2025:concepts/agresor_demografia.md
  rdf_type: https://schema.org/Number
  aggregation_behavior: none
- field_name: agresor_nivel_educacion
  concept_id: violencia-domestica-2025:concepts/nivel_educacion.md
  rdf_type: https://schema.org/educationalLevel
  aggregation_behavior: none
  value_labels:
  - raw_value: Analfabeto
    concept_id: violencia-domestica-2025:concepts/educacion_analfabeto.md
    pref_label: Sin instrucción / Analfabeto
    alt_labels: &id001
    - Analfabeto
    - Sin escolaridad
    notation: Analfabeto
  - raw_value: Primaria
    concept_id: violencia-domestica-2025:concepts/educacion_primaria.md
    pref_label: Educación Primaria
    alt_labels: &id002
    - Primaria
    - Nivel primario
    notation: Primaria
  - raw_value: Secundaria
    concept_id: violencia-domestica-2025:concepts/educacion_secundaria.md
    pref_label: Educación Secundaria
    alt_labels: &id003
    - Secundaria
    - Nivel secundario
    - Bachillerato
    notation: Secundaria
  - raw_value: Técnico
    concept_id: violencia-domestica-2025:concepts/educacion_tecnico.md
    pref_label: Formación Técnica
    alt_labels: &id004
    - Técnico
    - Técnico medio
    - Técnico superior
    notation: Técnico
  - raw_value: Licenciatura
    concept_id: violencia-domestica-2025:concepts/educacion_licenciatura.md
    pref_label: Licenciatura Universitaria
    alt_labels: &id005
    - Licenciatura
    - Universitario
    - Pregrado
    notation: Licenciatura
  - raw_value: Diplomado
    concept_id: violencia-domestica-2025:concepts/educacion_diplomado.md
    pref_label: Diplomado de Posgrado
    alt_labels: &id006
    - Diplomado
    - Posgrado
    notation: Diplomado
  - raw_value: Maestria
    concept_id: violencia-domestica-2025:concepts/educacion_maestria.md
    pref_label: Maestría
    alt_labels: &id007
    - Maestria
    - Maestría
    - Magíster
    notation: Maestria
  - raw_value: Doctorado
    concept_id: violencia-domestica-2025:concepts/educacion_doctorado.md
    pref_label: Doctorado
    alt_labels: &id008
    - Doctorado
    - PhD
    notation: Doctorado
- field_name: victima_sexo
  concept_id: violencia-domestica-2025:concepts/victima_demografia.md
  rdf_type: https://schema.org/gender
  aggregation_behavior: none
  value_labels:
  - raw_value: F
    concept_id: violencia-domestica-2025:concepts/sexo_femenino.md
    pref_label: Femenino
    alt_labels:
    - Mujer
    - Femenina
    notation: F
    exact_match:
    - https://www.wikidata.org/wiki/Q6581072
  - raw_value: M
    concept_id: violencia-domestica-2025:concepts/sexo_masculino.md
    pref_label: Masculino
    alt_labels:
    - Hombre
    - Varón
    notation: M
    exact_match:
    - https://www.wikidata.org/wiki/Q6581097
- field_name: victima_edad
  concept_id: violencia-domestica-2025:concepts/victima_demografia.md
  rdf_type: https://schema.org/Number
  aggregation_behavior: none
- field_name: victima_discapacidad
  concept_id: violencia-domestica-2025:concepts/victima_discapacidad.md
  rdf_type: https://schema.org/category
  aggregation_behavior: none
  value_labels:
  - raw_value: Visual
    concept_id: violencia-domestica-2025:concepts/discapacidad_visual.md
    pref_label: Discapacidad Visual
    alt_labels:
    - Visual
    - Ceguera o baja visión
    notation: Visual
  - raw_value: Intelectual
    concept_id: violencia-domestica-2025:concepts/discapacidad_intelectual.md
    pref_label: Discapacidad Intelectual
    alt_labels:
    - Intelectual
    - Cognitiva
    notation: Intelectual
  - raw_value: Mental o Psíquica
    concept_id: violencia-domestica-2025:concepts/discapacidad_mental_psiquica.md
    pref_label: Discapacidad Mental o Psíquica
    alt_labels:
    - Mental o Psíquica
    - Psicosocial
    notation: Mental o Psíquica
  - raw_value: Auditiva
    concept_id: violencia-domestica-2025:concepts/discapacidad_auditiva.md
    pref_label: Discapacidad Auditiva
    alt_labels:
    - Auditiva
    - Sordera o hipoacusia
    notation: Auditiva
  - raw_value: Física
    concept_id: violencia-domestica-2025:concepts/discapacidad_fisica.md
    pref_label: Discapacidad Física
    alt_labels:
    - Física
    - Motora
    notation: Física
- field_name: victima_nivel_educacion
  concept_id: violencia-domestica-2025:concepts/nivel_educacion.md
  rdf_type: https://schema.org/educationalLevel
  aggregation_behavior: none
  value_labels:
  - raw_value: Analfabeto
    concept_id: violencia-domestica-2025:concepts/educacion_analfabeto.md
    pref_label: Sin instrucción / Analfabeto
    alt_labels: *id001
    notation: Analfabeto
  - raw_value: Primaria
    concept_id: violencia-domestica-2025:concepts/educacion_primaria.md
    pref_label: Educación Primaria
    alt_labels: *id002
    notation: Primaria
  - raw_value: Secundaria
    concept_id: violencia-domestica-2025:concepts/educacion_secundaria.md
    pref_label: Educación Secundaria
    alt_labels: *id003
    notation: Secundaria
  - raw_value: Técnico
    concept_id: violencia-domestica-2025:concepts/educacion_tecnico.md
    pref_label: Formación Técnica
    alt_labels: *id004
    notation: Técnico
  - raw_value: Licenciatura
    concept_id: violencia-domestica-2025:concepts/educacion_licenciatura.md
    pref_label: Licenciatura Universitaria
    alt_labels: *id005
    notation: Licenciatura
  - raw_value: Diplomado
    concept_id: violencia-domestica-2025:concepts/educacion_diplomado.md
    pref_label: Diplomado de Posgrado
    alt_labels: *id006
    notation: Diplomado
  - raw_value: Maestria
    concept_id: violencia-domestica-2025:concepts/educacion_maestria.md
    pref_label: Maestría
    alt_labels: *id007
    notation: Maestria
  - raw_value: Doctorado
    concept_id: violencia-domestica-2025:concepts/educacion_doctorado.md
    pref_label: Doctorado
    alt_labels: *id008
    notation: Doctorado
- field_name: relato_victima
  concept_id: violencia-domestica-2025:concepts/relato_victima.md
  rdf_type: https://schema.org/description
  aggregation_behavior: none
lineage:
  version: 1.0.0
  updated_at: '2026-11-28T18:05:00Z'
  transformations:
  - step: extract_datasets_portal
    tool: scripts/extract_datasets.py
    hash: sha256:d51a51398e3b45d5df5c1b2aa36882a914fe15bdea9211c03fcf9d2816437618
---

# Violencia Doméstica 2025 — Ministerio Público

## Description & Domain Context

Registros temporalizados de denuncias por violencia familiar o doméstica (Art. 272 Bis) publicados por el Ministerio Público de Bolivia en la gestión 2025. Publicado en el portal de datos abiertos del Ministerio Público de Bolivia ([violencia-domestica-2025](https://portales.mp.gob.bo/datasets/violencia-domestica-2025)).[^mp-datasets-violencia-domestica-2025]

El corte actual contiene **34,536** registros distribuidos en **18** columnas tabulares (`completeness = 0.7547`). Para respetar el límite de archivos en GitHub (<100 MiB) y evitar duplicación binaria, el paquete local publica únicamente la distribución CSV normalizada:

- `VIOLENCIA_DOMESTICA 2025_publico__1.csv` (5.7 MiB, reflejado localmente)
- `VIOLENCIA_DOMESTICA 2025_publico_1.json` (20.3 MB, enlace de origen)
- `VIOLENCIA_DOMESTICA 2025_publico_1.xml` (25.1 MB, enlace de origen)

## Methodology, Scope & Biases

- **Campo `relato_victima` 100% vacío:** Las 34,536 filas tienen `relato_victima` nulo por anonimización institucional de narrativas sensibles.
- **Duplicados en `hash`:** Existen 9 hashes repetidos (`34,527` distintos sobre `34,536` filas); no se marca como clave primaria.
- **Valores atípicos en edades y año del hecho:** `victima_edad` (`-1049` a `95`, 13.3% nulo), `agresor_edad` (`-1045` a `94`, 21.2% nulo) y `hecho_gestion` (`920` a `2025`, 10.6% nulo) contienen errores de captura en origen.
- **Alta nulabilidad en educación y discapacidad:** `agresor_nivel_educacion` (84.7% nulo), `victima_nivel_educacion` (78.8% nulo) y `victima_discapacidad` (77.6% nulo) se registran de forma parcial.
- **Concentración en `hecho_hora = 8`:** El valor `8` aparece 11,515 veces como hora predeterminada de registro.

## Data Dictionary & Semantic Anchors

| Columna(s) | Tipo | Concepto Semántico | Descripción |
| :--- | :--- | :--- | :--- |
| `hash` | `string` | [identificador_caso.md](concepts/identificador_caso.md) | Identificador alfanumérico anonimizado del caso (no necesariamente único por desagregación de partes). |
| `delito` | `string` | [delito.md](concepts/delito.md) | Tipificación penal principal registrada en el caso. |
| `hecho_gestion`, `hecho_mes`, `hecho_dia`, `hecho_dia_semana`, `hecho_hora` | `integer` | [tiempo_hecho.md](concepts/tiempo_hecho.md) | Grupo semántico que cubre 5 columnas (Año de ocurrencia del hecho (contiene valores atípicos históricos o de digitación en origen).) |
| `hecho_departamento`, `hecho_municipio` | `string` | [ubicacion_hecho.md](concepts/ubicacion_hecho.md) | Grupo semántico que cubre 2 columnas (Departamento de Bolivia donde ocurrió el hecho.) |
| `denuncia_fecha_hora` | `datetime` | [fecha_denuncia.md](concepts/fecha_denuncia.md) | Fecha y hora de registro formal de la denuncia en formato DD-MM-YYYY HH:MM:SS. |
| `agresor_sexo`, `agresor_edad` | `integer`, `string` | [agresor_demografia.md](concepts/agresor_demografia.md) | Grupo semántico que cubre 2 columnas (Sexo registrado de la persona agresora (F o M).) |
| `agresor_nivel_educacion`, `victima_nivel_educacion` | `string` | [nivel_educacion.md](concepts/nivel_educacion.md) | Grupo semántico que cubre 2 columnas (Nivel de instrucción educativa de la persona agresora.) |
| `victima_sexo`, `victima_edad` | `integer`, `string` | [victima_demografia.md](concepts/victima_demografia.md) | Grupo semántico que cubre 2 columnas (Sexo registrado de la víctima (F o M).) |
| `victima_discapacidad` | `string` | [victima_discapacidad.md](concepts/victima_discapacidad.md) | Tipo de discapacidad registrada para la víctima. |
| `relato_victima` | `string` | [relato_victima.md](concepts/relato_victima.md) | Campo de relato de la víctima (100% nulo en el archivo público por anonimización). |

## Operational Interaction & Example Queries

### Consulta SQL con DataMesh SDK

```bash
DATAMESH_CATALOG_DIR=./data datamesh sql 'SELECT victima_sexo, COUNT(*) AS total FROM "violencia-domestica-2025:violencia_domestica_2025_csv" GROUP BY victima_sexo ORDER BY total DESC'
```

### Validación Local

```bash
okf validate --json data/violencia-domestica-2025
okf audit --json data/violencia-domestica-2025
frictionless validate data/violencia-domestica-2025/datapackage.yaml
```

[^mp-datasets-violencia-domestica-2025]: Portal Datos Abiertos Ministerio Público — Violencia Doméstica 2025.
