---
okf_version: '0.3'
type: dcat:Dataset
id: delitos-en-ambientes-digitales
nature: tabular
title: Delitos en Ambientes Digitales — Ministerio Público
description: Registros temporalizados de denuncias por delitos cometidos contra niñas,
  niños y adolescentes en ambientes digitales publicados por el Ministerio Público
  de Bolivia.
license: CC0-1.0
status: active
tags:
- delitos-digitales
- ciberdelitos
- nna
- ministerio-publico
- bolivia
- justicia
dimensions:
- delito
- hecho_departamento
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
  start: '2025-09-09T13:16:14Z'
  end: '2025-12-30T15:44:07Z'
  frequency: weekly
  timezone: America/La_Paz
generated:
  by: process:extract_datasets
  at: '2026-11-29T04:53:43Z'
freshness:
  cadence: P7D
sources:
- id: mp-datasets-delitos-en-ambientes-digitales
  resource: https://portales.mp.gob.bo/datasets/delitos-en-ambientes-digitales
  title: Portal Datos Abiertos Ministerio Público — Delitos en Ambientes Digitales
contracts:
- type: datapackage
  path: ./datapackage.yaml
policy: allow_all
semantic_fields:
- field_name: hash
  concept_id: delitos-en-ambientes-digitales:concepts/identificador_caso.md
  rdf_type: https://schema.org/identifier
  aggregation_behavior: count
- field_name: delito
  concept_id: delitos-en-ambientes-digitales:concepts/delito.md
  rdf_type: https://schema.org/category
  aggregation_behavior: none
  value_labels:
  - raw_value: Contacto con niñas, niños o adolescentes con fines sexuales a través
      de Tecnologías de la Información y Comunicación
    concept_id: delitos-en-ambientes-digitales:concepts/delito_contacto_nna_tic.md
    pref_label: Contacto con NNA con fines sexuales vía TIC
    alt_labels:
    - Contacto NNA TIC
    - Grooming
    notation: Contacto con niñas, niños o adolescentes con fines sexuales a través
      de Tecnologías de la Información y Comunicación
  - raw_value: Producción de material de abuso sexual de niña, niño o adolescente
    concept_id: delitos-en-ambientes-digitales:concepts/delito_produccion_masnna.md
    pref_label: Producción de material de abuso sexual de NNA
    alt_labels:
    - Producción MASNNA
    notation: Producción de material de abuso sexual de niña, niño o adolescente
  - raw_value: Abuso sexual de niñas, niños o adolescentes por medios digitales
    concept_id: delitos-en-ambientes-digitales:concepts/delito_abuso_sexual_digital_nna.md
    pref_label: Abuso sexual de NNA por medios digitales
    alt_labels:
    - Abuso sexual medios digitales
    notation: Abuso sexual de niñas, niños o adolescentes por medios digitales
  - raw_value: Exposición a contenido sexual a niñas, niños o adolescentes
    concept_id: delitos-en-ambientes-digitales:concepts/delito_exposicion_contenido_sexual_nna.md
    pref_label: Exposición a contenido sexual a NNA
    alt_labels:
    - Exposición contenido sexual NNA
    notation: Exposición a contenido sexual a niñas, niños o adolescentes
  - raw_value: Posesión o comercialización de material de abuso y explotación sexual
      de niña, niño o adolescente
    concept_id: delitos-en-ambientes-digitales:concepts/delito_posesion_comercializacion_masnna.md
    pref_label: Posesión o comercialización de MASNNA
    alt_labels:
    - Posesión/comercialización MASNNA
    notation: Posesión o comercialización de material de abuso y explotación sexual
      de niña, niño o adolescente
- field_name: hecho_gestion
  concept_id: delitos-en-ambientes-digitales:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_mes
  concept_id: delitos-en-ambientes-digitales:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_dia
  concept_id: delitos-en-ambientes-digitales:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_hora
  concept_id: delitos-en-ambientes-digitales:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_departamento
  concept_id: delitos-en-ambientes-digitales:concepts/ubicacion_hecho.md
  rdf_type: https://schema.org/addressRegion
  aggregation_behavior: none
  value_labels:
  - raw_value: SANTA CRUZ
    concept_id: delitos-en-ambientes-digitales:concepts/depto_santa_cruz.md
    pref_label: Santa Cruz
    alt_labels:
    - SANTA CRUZ
    - Departamento de Santa Cruz
    - BO-S
    notation: SANTA CRUZ
  - raw_value: LA PAZ
    concept_id: delitos-en-ambientes-digitales:concepts/depto_la_paz.md
    pref_label: La Paz
    alt_labels:
    - LA PAZ
    - Departamento de La Paz
    - BO-L
    notation: LA PAZ
  - raw_value: COCHABAMBA
    concept_id: delitos-en-ambientes-digitales:concepts/depto_cochabamba.md
    pref_label: Cochabamba
    alt_labels:
    - COCHABAMBA
    - Departamento de Cochabamba
    - BO-C
    notation: COCHABAMBA
  - raw_value: TARIJA
    concept_id: delitos-en-ambientes-digitales:concepts/depto_tarija.md
    pref_label: Tarija
    alt_labels:
    - TARIJA
    - Departamento de Tarija
    - BO-T
    notation: TARIJA
  - raw_value: CHUQUISACA
    concept_id: delitos-en-ambientes-digitales:concepts/depto_chuquisaca.md
    pref_label: Chuquisaca
    alt_labels:
    - CHUQUISACA
    - Departamento de Chuquisaca
    - BO-H
    notation: CHUQUISACA
  - raw_value: ORURO
    concept_id: delitos-en-ambientes-digitales:concepts/depto_oruro.md
    pref_label: Oruro
    alt_labels:
    - ORURO
    - Departamento de Oruro
    - BO-O
    notation: ORURO
  - raw_value: BENI
    concept_id: delitos-en-ambientes-digitales:concepts/depto_beni.md
    pref_label: Beni
    alt_labels:
    - BENI
    - Departamento de Beni
    - BO-B
    notation: BENI
- field_name: hecho_municipio
  concept_id: delitos-en-ambientes-digitales:concepts/ubicacion_hecho.md
  rdf_type: https://schema.org/addressLocality
  aggregation_behavior: none
- field_name: hecho_direccion
  concept_id: delitos-en-ambientes-digitales:concepts/ubicacion_hecho.md
  rdf_type: https://schema.org/streetAddress
  aggregation_behavior: none
- field_name: denuncia_fecha_hora
  concept_id: delitos-en-ambientes-digitales:concepts/fecha_denuncia.md
  rdf_type: https://schema.org/DateTime
  aggregation_behavior: none
- field_name: victima_sexo
  concept_id: delitos-en-ambientes-digitales:concepts/victima_demografia.md
  rdf_type: https://schema.org/gender
  aggregation_behavior: none
  value_labels:
  - raw_value: F
    concept_id: delitos-en-ambientes-digitales:concepts/sexo_femenino.md
    pref_label: Femenino
    alt_labels:
    - Mujer
    - Femenina
    notation: F
    exact_match:
    - https://www.wikidata.org/wiki/Q6581072
  - raw_value: M
    concept_id: delitos-en-ambientes-digitales:concepts/sexo_masculino.md
    pref_label: Masculino
    alt_labels:
    - Hombre
    - Varón
    notation: M
    exact_match:
    - https://www.wikidata.org/wiki/Q6581097
- field_name: victima_edad
  concept_id: delitos-en-ambientes-digitales:concepts/victima_demografia.md
  rdf_type: https://schema.org/Number
  aggregation_behavior: none
- field_name: denunciado_sexo
  concept_id: delitos-en-ambientes-digitales:concepts/denunciado_demografia.md
  rdf_type: https://schema.org/gender
  aggregation_behavior: none
  value_labels:
  - raw_value: F
    concept_id: delitos-en-ambientes-digitales:concepts/sexo_femenino.md
    pref_label: Femenino
    alt_labels:
    - Mujer
    - Femenina
    notation: F
    exact_match:
    - https://www.wikidata.org/wiki/Q6581072
  - raw_value: M
    concept_id: delitos-en-ambientes-digitales:concepts/sexo_masculino.md
    pref_label: Masculino
    alt_labels:
    - Hombre
    - Varón
    notation: M
    exact_match:
    - https://www.wikidata.org/wiki/Q6581097
- field_name: denunciado_edad
  concept_id: delitos-en-ambientes-digitales:concepts/denunciado_demografia.md
  rdf_type: https://schema.org/Number
  aggregation_behavior: none
lineage:
  version: 1.0.0
  updated_at: '2026-11-29T04:53:43Z'
  transformations:
  - step: extract_datasets_portal
    tool: scripts/extract_datasets.py
    hash: sha256:d51a51398e3b45d5df5c1b2aa36882a914fe15bdea9211c03fcf9d2816437618
---

# Delitos en Ambientes Digitales — Ministerio Público

## Description & Domain Context

Registros temporalizados de denuncias por delitos cometidos contra niñas, niños y adolescentes en ambientes digitales publicados por el Ministerio Público de Bolivia. Publicado en el portal de datos abiertos del Ministerio Público de Bolivia ([delitos-en-ambientes-digitales](https://portales.mp.gob.bo/datasets/delitos-en-ambientes-digitales)).[^mp-datasets-delitos-en-ambientes-digitales]

El corte actual contiene **65** registros distribuidos en **14** columnas tabulares (`completeness = 0.8418`). Para respetar el límite de archivos en GitHub (<100 MiB) y evitar duplicación binaria, el paquete local publica únicamente la distribución CSV normalizada:

- `DELITOS_EN AMBIENTES DIGITALES_publico__1.csv` (14.9 KB, reflejado localmente)
- `DELITOS_EN AMBIENTES DIGITALES_publico_1.json` (34.3 KB, enlace de origen)
- `DELITOS_EN AMBIENTES DIGITALES_publico_1.xml` (42.6 KB, enlace de origen)

## Methodology, Scope & Biases

- **Tamaño muestral reducido (65 filas):** Abarca denuncias formalizadas entre septiembre y diciembre de 2025; no representa la totalidad anual ni casos no denunciados.
- **Cobertura departamental parcial:** Solo se observan 7 departamentos (`BENI`, `CHUQUISACA`, `COCHABAMBA`, `LA PAZ`, `ORURO`, `SANTA CRUZ`, `TARIJA`); `POTOSI` y `PANDO` no registran casos en este corte.
- **Corrección de metadatos de origen:** El `datapackage.json` original heredaba etiquetas erróneas (`domestica`, `violencia`) y descripciones de `victima_*` referidas a robo; este paquete corrige ambos defectos.
- **Nulabilidad en fecha del hecho y demografía:** `hecho_gestion/mes/dia/hora` son nulos en 20.0% de los casos (13/65), `victima_edad` en 35.4% y `denunciado_edad` en 47.7%.

## Data Dictionary & Semantic Anchors

| Columna(s) | Tipo | Concepto Semántico | Descripción |
| :--- | :--- | :--- | :--- |
| `hash` | `string` | [identificador_caso.md](concepts/identificador_caso.md) | Identificador alfanumérico anonimizado del caso (no necesariamente único por desagregación de partes). |
| `delito` | `string` | [delito.md](concepts/delito.md) | Tipificación penal principal registrada en el caso. |
| `hecho_gestion`, `hecho_mes`, `hecho_dia`, `hecho_hora` | `integer` | [tiempo_hecho.md](concepts/tiempo_hecho.md) | Grupo semántico que cubre 4 columnas (Año de ocurrencia del hecho (contiene valores atípicos históricos o de digitación en origen).) |
| `hecho_departamento`, `hecho_municipio`, `hecho_direccion` | `string` | [ubicacion_hecho.md](concepts/ubicacion_hecho.md) | Grupo semántico que cubre 3 columnas (Departamento de Bolivia donde ocurrió el hecho.) |
| `denuncia_fecha_hora` | `datetime` | [fecha_denuncia.md](concepts/fecha_denuncia.md) | Fecha y hora de registro formal de la denuncia en formato DD-MM-YYYY HH:MM:SS. |
| `victima_sexo`, `victima_edad` | `integer`, `string` | [victima_demografia.md](concepts/victima_demografia.md) | Grupo semántico que cubre 2 columnas (Sexo registrado de la víctima (F o M).) |
| `denunciado_sexo`, `denunciado_edad` | `integer`, `string` | [denunciado_demografia.md](concepts/denunciado_demografia.md) | Grupo semántico que cubre 2 columnas (Sexo registrado de la persona denunciada (F o M).) |

## Operational Interaction & Example Queries

### Consulta SQL con DataMesh SDK

```bash
DATAMESH_CATALOG_DIR=./data datamesh sql 'SELECT delito, COUNT(*) AS total FROM "delitos-en-ambientes-digitales:delitos_ambientes_digitales_csv" GROUP BY delito ORDER BY total DESC'
```

### Validación Local

```bash
okf validate --json data/delitos-en-ambientes-digitales
okf audit --json data/delitos-en-ambientes-digitales
frictionless validate data/delitos-en-ambientes-digitales/datapackage.yaml
```

[^mp-datasets-delitos-en-ambientes-digitales]: Portal Datos Abiertos Ministerio Público — Delitos en Ambientes Digitales.
