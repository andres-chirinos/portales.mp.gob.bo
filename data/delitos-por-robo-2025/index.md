---
okf_version: '0.3'
type: dcat:Dataset
id: delitos-por-robo-2025
nature: tabular
title: Delitos por Robo 2025 — Ministerio Público
description: Registros temporalizados y georreferenciados de delitos de robo y hurto
  denunciados ante el Ministerio Público de Bolivia en la gestión 2025.
license: CC0-1.0
status: active
tags:
- robo
- hurto
- georreferenciacion
- ministerio-publico
- bolivia
dimensions:
- delito
- hecho_departamento
- victima_sexo
- denunciado_sexo
- denuncia_fecha_hora
skos:
- http://www.w3.org/ns/dcat#Dataset
- https://schema.org/Dataset
- https://schema.org/Place
spatial:
  country: BO
  granularity: point
temporal:
  start: '2025-01-01T08:16:44Z'
  end: '2025-12-31T23:17:14Z'
  frequency: weekly
  timezone: America/La_Paz
generated:
  by: process:extract_datasets
  at: '2026-11-28T18:05:00Z'
freshness:
  cadence: P7D
sources:
- id: mp-datasets-delitos-por-robo-2025
  resource: https://portales.mp.gob.bo/datasets/delitos-por-robo-2025
  title: Portal Datos Abiertos Ministerio Público — Delitos por Robo 2025
contracts:
- type: datapackage
  path: ./datapackage.yaml
policy: allow_all
semantic_fields:
- field_name: hash
  concept_id: delitos-por-robo-2025:concepts/identificador_caso.md
  rdf_type: https://schema.org/identifier
  aggregation_behavior: count
- field_name: delito
  concept_id: delitos-por-robo-2025:concepts/delito.md
  rdf_type: https://schema.org/category
  aggregation_behavior: none
  value_labels:
  - raw_value: Robo, Art.331
    concept_id: delitos-por-robo-2025:concepts/delito_robo_art331.md
    pref_label: Robo (Art. 331 CP)
    alt_labels:
    - Robo Art.331
    notation: Robo, Art.331
  - raw_value: Hurto, Art.326
    concept_id: delitos-por-robo-2025:concepts/delito_hurto_art326.md
    pref_label: Hurto (Art. 326 CP)
    alt_labels:
    - Hurto Art.326
    notation: Hurto, Art.326
  - raw_value: Robo agravado, Art.332
    concept_id: delitos-por-robo-2025:concepts/delito_robo_agravado_art332.md
    pref_label: Robo agravado (Art. 332 CP)
    alt_labels:
    - Robo agravado Art.332
    notation: Robo agravado, Art.332
  - raw_value: Robo de minerales, Art. 331 Bis
    concept_id: delitos-por-robo-2025:concepts/delito_robo_minerales_art331bis.md
    pref_label: Robo de minerales (Art. 331 Bis CP)
    alt_labels:
    - Robo de minerales Art. 331 Bis
    notation: Robo de minerales, Art. 331 Bis
  - raw_value: Hurto de uso, Art.328
    concept_id: delitos-por-robo-2025:concepts/delito_hurto_uso_art328.md
    pref_label: Hurto de uso (Art. 328 CP)
    alt_labels:
    - Hurto de uso Art.328
    notation: Hurto de uso, Art.328
  - raw_value: Hurto de posesión, Art.329
    concept_id: delitos-por-robo-2025:concepts/delito_hurto_posesion_art329.md
    pref_label: Hurto de posesión (Art. 329 CP)
    alt_labels:
    - Hurto de posesión Art.329
    notation: Hurto de posesión, Art.329
  - raw_value: Hurto de Minerales, Art. 326 Bis
    concept_id: delitos-por-robo-2025:concepts/delito_hurto_minerales_art326bis.md
    pref_label: Hurto de minerales (Art. 326 Bis CP)
    alt_labels:
    - Hurto de Minerales Art. 326 Bis
    notation: Hurto de Minerales, Art. 326 Bis
  - raw_value: Robo agravado de minerales (332 bis)
    concept_id: delitos-por-robo-2025:concepts/delito_robo_agravado_minerales_art332bis.md
    pref_label: Robo agravado de minerales (Art. 332 Bis CP)
    alt_labels:
    - Robo agravado de minerales 332 bis
    notation: Robo agravado de minerales (332 bis)
  - raw_value: Hurto de cosa común, Art.327
    concept_id: delitos-por-robo-2025:concepts/delito_hurto_cosa_comun_art327.md
    pref_label: Hurto de cosa común (Art. 327 CP)
    alt_labels:
    - Hurto de cosa común Art.327
    notation: Hurto de cosa común, Art.327
  - raw_value: Hurto o robo de armas,  Art.141 Sexter
    concept_id: delitos-por-robo-2025:concepts/delito_hurto_robo_armas_art141sexter.md
    pref_label: Hurto o robo de armas (Art. 141 Sexter CP)
    alt_labels:
    - Hurto o robo de armas Art.141 Sexter
    notation: Hurto o robo de armas,  Art.141 Sexter
  - raw_value: Hurto o robo de armamento y munición de uso militar y policial, Art.141
      septer
    concept_id: delitos-por-robo-2025:concepts/delito_hurto_robo_armamento_art141septer.md
    pref_label: Hurto o robo de armamento militar/policial (Art. 141 Septer CP)
    alt_labels:
    - Hurto o robo armamento Art.141 septer
    notation: Hurto o robo de armamento y munición de uso militar y policial, Art.141
      septer
- field_name: robo_modalidad
  concept_id: delitos-por-robo-2025:concepts/robo_modalidad.md
  rdf_type: https://schema.org/category
  aggregation_behavior: none
- field_name: bien_sustraido
  concept_id: delitos-por-robo-2025:concepts/bien_sustraido.md
  rdf_type: https://schema.org/category
  aggregation_behavior: none
- field_name: hecho_gestion
  concept_id: delitos-por-robo-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_mes
  concept_id: delitos-por-robo-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_dia
  concept_id: delitos-por-robo-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_hora
  concept_id: delitos-por-robo-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_departamento
  concept_id: delitos-por-robo-2025:concepts/ubicacion_hecho.md
  rdf_type: https://schema.org/addressRegion
  aggregation_behavior: none
  value_labels:
  - raw_value: SANTA CRUZ
    concept_id: delitos-por-robo-2025:concepts/depto_santa_cruz.md
    pref_label: Santa Cruz
    alt_labels:
    - SANTA CRUZ
    - Departamento de Santa Cruz
    - BO-S
    notation: SANTA CRUZ
  - raw_value: LA PAZ
    concept_id: delitos-por-robo-2025:concepts/depto_la_paz.md
    pref_label: La Paz
    alt_labels:
    - LA PAZ
    - Departamento de La Paz
    - BO-L
    notation: LA PAZ
  - raw_value: COCHABAMBA
    concept_id: delitos-por-robo-2025:concepts/depto_cochabamba.md
    pref_label: Cochabamba
    alt_labels:
    - COCHABAMBA
    - Departamento de Cochabamba
    - BO-C
    notation: COCHABAMBA
  - raw_value: TARIJA
    concept_id: delitos-por-robo-2025:concepts/depto_tarija.md
    pref_label: Tarija
    alt_labels:
    - TARIJA
    - Departamento de Tarija
    - BO-T
    notation: TARIJA
  - raw_value: CHUQUISACA
    concept_id: delitos-por-robo-2025:concepts/depto_chuquisaca.md
    pref_label: Chuquisaca
    alt_labels:
    - CHUQUISACA
    - Departamento de Chuquisaca
    - BO-H
    notation: CHUQUISACA
  - raw_value: POTOSI
    concept_id: delitos-por-robo-2025:concepts/depto_potosi.md
    pref_label: Potosí
    alt_labels:
    - POTOSI
    - Departamento de Potosí
    - BO-P
    notation: POTOSI
  - raw_value: ORURO
    concept_id: delitos-por-robo-2025:concepts/depto_oruro.md
    pref_label: Oruro
    alt_labels:
    - ORURO
    - Departamento de Oruro
    - BO-O
    notation: ORURO
  - raw_value: BENI
    concept_id: delitos-por-robo-2025:concepts/depto_beni.md
    pref_label: Beni
    alt_labels:
    - BENI
    - Departamento de Beni
    - BO-B
    notation: BENI
  - raw_value: PANDO
    concept_id: delitos-por-robo-2025:concepts/depto_pando.md
    pref_label: Pando
    alt_labels:
    - PANDO
    - Departamento de Pando
    - BO-N
    notation: PANDO
- field_name: hecho_municipio
  concept_id: delitos-por-robo-2025:concepts/ubicacion_hecho.md
  rdf_type: https://schema.org/addressLocality
  aggregation_behavior: none
- field_name: hecho_direccion
  concept_id: delitos-por-robo-2025:concepts/ubicacion_hecho.md
  rdf_type: https://schema.org/streetAddress
  aggregation_behavior: none
- field_name: hecho_latitud
  concept_id: delitos-por-robo-2025:concepts/coordenadas_hecho.md
  rdf_type: https://schema.org/latitude
  aggregation_behavior: none
- field_name: hecho_longitud
  concept_id: delitos-por-robo-2025:concepts/coordenadas_hecho.md
  rdf_type: https://schema.org/longitude
  aggregation_behavior: none
- field_name: denuncia_fecha_hora
  concept_id: delitos-por-robo-2025:concepts/fecha_denuncia.md
  rdf_type: https://schema.org/DateTime
  aggregation_behavior: none
- field_name: victima_sexo
  concept_id: delitos-por-robo-2025:concepts/victima_demografia.md
  rdf_type: https://schema.org/gender
  aggregation_behavior: none
  value_labels:
  - raw_value: F
    concept_id: delitos-por-robo-2025:concepts/sexo_femenino.md
    pref_label: Femenino
    alt_labels:
    - Mujer
    - Femenina
    notation: F
    exact_match:
    - https://www.wikidata.org/wiki/Q6581072
  - raw_value: M
    concept_id: delitos-por-robo-2025:concepts/sexo_masculino.md
    pref_label: Masculino
    alt_labels:
    - Hombre
    - Varón
    notation: M
    exact_match:
    - https://www.wikidata.org/wiki/Q6581097
- field_name: victima_edad
  concept_id: delitos-por-robo-2025:concepts/victima_demografia.md
  rdf_type: https://schema.org/Number
  aggregation_behavior: none
- field_name: denunciado_sexo
  concept_id: delitos-por-robo-2025:concepts/denunciado_demografia.md
  rdf_type: https://schema.org/gender
  aggregation_behavior: none
  value_labels:
  - raw_value: F
    concept_id: delitos-por-robo-2025:concepts/sexo_femenino.md
    pref_label: Femenino
    alt_labels:
    - Mujer
    - Femenina
    notation: F
    exact_match:
    - https://www.wikidata.org/wiki/Q6581072
  - raw_value: M
    concept_id: delitos-por-robo-2025:concepts/sexo_masculino.md
    pref_label: Masculino
    alt_labels:
    - Hombre
    - Varón
    notation: M
    exact_match:
    - https://www.wikidata.org/wiki/Q6581097
- field_name: denunciado_edad
  concept_id: delitos-por-robo-2025:concepts/denunciado_demografia.md
  rdf_type: https://schema.org/Number
  aggregation_behavior: none
lineage:
  version: 1.0.0
  updated_at: '2026-11-28T18:05:00Z'
  transformations:
  - step: extract_datasets_portal
    tool: scripts/extract_datasets.py
    hash: sha256:d51a51398e3b45d5df5c1b2aa36882a914fe15bdea9211c03fcf9d2816437618
---

# Delitos por Robo 2025 — Ministerio Público

## Description & Domain Context

Registros temporalizados y georreferenciados de delitos de robo y hurto denunciados ante el Ministerio Público de Bolivia en la gestión 2025. Publicado en el portal de datos abiertos del Ministerio Público de Bolivia ([delitos-por-robo-2025](https://portales.mp.gob.bo/datasets/delitos-por-robo-2025)).[^mp-datasets-delitos-por-robo-2025]

El corte actual contiene **29,143** registros distribuidos en **18** columnas tabulares (`completeness = 0.8946`). Para respetar el límite de archivos en GitHub (<100 MiB) y evitar duplicación binaria, el paquete local publica únicamente la distribución CSV normalizada:

- `DELITOS_POR ROBO 2025_publico__1.csv` (5.9 MiB, reflejado localmente)
- `DELITOS_POR ROBO 2025_publico_1.json` (17.6 MB, enlace de origen)
- `DELITOS_POR ROBO 2025_publico_1.xml` (22.8 MB, enlace de origen)

## Methodology, Scope & Biases

- **Columnas con marcador `'Proximamente'`:** Tanto `robo_modalidad` como `bien_sustraido` contienen el valor literal único `'Proximamente'` en el 100% de las 29,143 filas.
- **Duplicados en `hash`:** Existen 4 hashes duplicados (`29,139` distintos sobre `29,143` filas); no se aplica restricción `unique`.
- **Valores atípicos numéricos y coordenadas:** `victima_edad` (`-1790` a `99`), `denunciado_edad` (`-1784` a `85`) y `hecho_gestion` (`202` a `2025`) incluyen errores de registro en origen; `hecho_latitud` y `hecho_longitud` (13.0% nulos) incluyen puntos atípicos fuera de Bolivia (`lat` hasta `39.07`, `lon` hasta `-102.55`).
- **Alta ausencia en perfil del denunciado:** `denunciado_sexo` (69.7% nulo) y `denunciado_edad` (71.7% nulo) reflejan denuncias contra autor desconocido.

## Data Dictionary & Semantic Anchors

| Columna(s) | Tipo | Concepto Semántico | Descripción |
| :--- | :--- | :--- | :--- |
| `hash` | `string` | [identificador_caso.md](concepts/identificador_caso.md) | Identificador alfanumérico anonimizado del caso (no necesariamente único por desagregación de partes). |
| `delito` | `string` | [delito.md](concepts/delito.md) | Tipificación penal principal registrada en el caso. |
| `robo_modalidad` | `string` | [robo_modalidad.md](concepts/robo_modalidad.md) | Modus operandi del robo (actualmente poblado con marcador 'Proximamente' en origen). |
| `bien_sustraido` | `string` | [bien_sustraido.md](concepts/bien_sustraido.md) | Tipo de objeto o bien sustraído (actualmente poblado con marcador 'Proximamente' en origen). |
| `hecho_gestion`, `hecho_mes`, `hecho_dia`, `hecho_hora` | `integer` | [tiempo_hecho.md](concepts/tiempo_hecho.md) | Grupo semántico que cubre 4 columnas (Año de ocurrencia del hecho (contiene valores atípicos históricos o de digitación en origen).) |
| `hecho_departamento`, `hecho_municipio`, `hecho_direccion` | `string` | [ubicacion_hecho.md](concepts/ubicacion_hecho.md) | Grupo semántico que cubre 3 columnas (Departamento de Bolivia donde ocurrió el hecho.) |
| `hecho_latitud`, `hecho_longitud` | `number` | [coordenadas_hecho.md](concepts/coordenadas_hecho.md) | Grupo semántico que cubre 2 columnas (Coordenada geográfica (latitud decimal) registrada para el lugar del hecho.) |
| `denuncia_fecha_hora` | `datetime` | [fecha_denuncia.md](concepts/fecha_denuncia.md) | Fecha y hora de registro formal de la denuncia en formato DD-MM-YYYY HH:MM:SS. |
| `victima_sexo`, `victima_edad` | `integer`, `string` | [victima_demografia.md](concepts/victima_demografia.md) | Grupo semántico que cubre 2 columnas (Sexo registrado de la víctima (F o M).) |
| `denunciado_sexo`, `denunciado_edad` | `integer`, `string` | [denunciado_demografia.md](concepts/denunciado_demografia.md) | Grupo semántico que cubre 2 columnas (Sexo registrado de la persona denunciada (F o M).) |

## Operational Interaction & Example Queries

### Consulta SQL con DataMesh SDK

```bash
DATAMESH_CATALOG_DIR=./data datamesh sql 'SELECT delito, COUNT(*) AS total FROM "delitos-por-robo-2025:delitos_por_robo_2025_csv" GROUP BY delito ORDER BY total DESC'
```

### Validación Local

```bash
okf validate --json data/delitos-por-robo-2025
okf audit --json data/delitos-por-robo-2025
frictionless validate data/delitos-por-robo-2025/datapackage.yaml
```

[^mp-datasets-delitos-por-robo-2025]: Portal Datos Abiertos Ministerio Público — Delitos por Robo 2025.
