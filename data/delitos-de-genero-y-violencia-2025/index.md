---
okf_version: '0.3'
type: dcat:Dataset
id: delitos-de-genero-y-violencia-2025
nature: tabular
title: Delitos de Género y Violencia 2025 — Ministerio Público
description: Registros temporalizados de denuncias por delitos de género, violencia
  familiar y violencia sexual publicados por el Ministerio Público de Bolivia en la
  gestión 2025.
license: CC0-1.0
status: active
tags:
- violencia
- genero
- ley-348
- justicia
- ministerio-publico
- bolivia
dimensions:
- delito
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
  start: '2025-01-01T08:50:53Z'
  end: '2025-12-31T23:26:02Z'
  frequency: weekly
  timezone: America/La_Paz
generated:
  by: process:extract_datasets
  at: '2026-12-20T17:20:27Z'
freshness:
  cadence: P7D
sources:
- id: mp-datasets-delitos-de-genero-y-violencia-2025
  resource: https://portales.mp.gob.bo/datasets/delitos-de-genero-y-violencia-2025
  title: Portal Datos Abiertos Ministerio Público — Delitos de Género y Violencia
    2025
contracts:
- type: datapackage
  path: ./datapackage.yaml
policy: allow_all
semantic_fields:
- field_name: hash
  concept_id: delitos-de-genero-y-violencia-2025:concepts/identificador_caso.md
  rdf_type: https://schema.org/identifier
  aggregation_behavior: count
- field_name: delito
  concept_id: delitos-de-genero-y-violencia-2025:concepts/delito.md
  rdf_type: https://schema.org/category
  aggregation_behavior: none
  value_labels:
  - raw_value: Violencia Familiar o Doméstica, Art.272 Bis.
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_violencia_familiar_domestica.md
    pref_label: Violencia Familiar o Doméstica (Art. 272 Bis CP)
    alt_labels:
    - Violencia Doméstica Art.272 Bis
    - Violencia Familiar o Doméstica
    notation: Violencia Familiar o Doméstica, Art.272 Bis.
  - raw_value: Violación, Art.308
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_violacion_308.md
    pref_label: Violación (Art. 308 CP)
    alt_labels:
    - Violación Art. 308
    notation: Violación, Art.308
  - raw_value: Abuso sexual, Art.312 Mod.
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_abuso_sexual_312.md
    pref_label: Abuso Sexual (Art. 312 Mod. CP)
    alt_labels:
    - Abuso sexual Art. 312
    notation: Abuso sexual, Art.312 Mod.
  - raw_value: Violación de infante, niño, niña o adolescente, Art.308 bis
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_violacion_infante_nna_308_bis.md
    pref_label: Violación de Infante, Niño, Niña o Adolescente (Art. 308 Bis CP)
    alt_labels:
    - Violación NNA Art. 308 bis
    notation: Violación de infante, niño, niña o adolescente, Art.308 bis
  - raw_value: Estupro, Art.309
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_estupro_309.md
    pref_label: Estupro (Art. 309 CP)
    alt_labels:
    - Estupro Art. 309
    notation: Estupro, Art.309
  - raw_value: Trata de personas, Art. 281 Bis. Mod.
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_trata_personas_281_bis.md
    pref_label: Trata de Personas (Art. 281 Bis Mod. CP)
    alt_labels:
    - Trata de personas Art. 281 bis
    notation: Trata de personas, Art. 281 Bis. Mod.
  - raw_value: Corrupción Niño niña Adolescente, Art.318
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_corrupcion_nna_318.md
    pref_label: Corrupción de Niño, Niña o Adolescente (Art. 318 CP)
    alt_labels:
    - Corrupción NNA Art. 318
    notation: Corrupción Niño niña Adolescente, Art.318
  - raw_value: Feminicidio, Art.252 bis
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_feminicidio_252_bis.md
    pref_label: Feminicidio (Art. 252 Bis CP)
    alt_labels:
    - Feminicidio Art. 252 bis
    notation: Feminicidio, Art.252 bis
  - raw_value: Acoso Sexual, Art.312 quater
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_acoso_sexual_312_quater.md
    pref_label: Acoso Sexual (Art. 312 Quáter CP)
    alt_labels:
    - Acoso Sexual Art. 312 quater
    notation: Acoso Sexual, Art.312 quater
  - raw_value: Acoso Político contra Mujeres, Art.148 bis
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_acoso_politico_mujeres_148_bis.md
    pref_label: Acoso Político contra Mujeres (Art. 148 Bis CP)
    alt_labels:
    - Acoso Político contra Mujeres Art. 148 bis
    notation: Acoso Político contra Mujeres, Art.148 bis
  - raw_value: Contacto con niñas, niños o adolescentes con fines sexuales a través
      de Tecnologías de la Información y Comunicación, Art. 312 Quinquies
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_contacto_nna_tic_312_quinquies.md
    pref_label: Contacto NNA con Fines Sexuales vía TIC (Art. 312 Quinquies CP)
    alt_labels:
    - Grooming TIC Art. 312 Quinquies
    notation: Contacto con niñas, niños o adolescentes con fines sexuales a través
      de Tecnologías de la Información y Comunicación, Art. 312 Quinquies
  - raw_value: Lesiones graves y leves, (Razón de Genero) Art.271
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_lesiones_genero_271.md
    pref_label: Lesiones Graves y Leves por Razón de Género (Art. 271 CP)
    alt_labels:
    - Lesiones Razón de Género Art. 271
    notation: Lesiones graves y leves, (Razón de Genero) Art.271
  - raw_value: Exposición a contenido sexual a niñas, niños o adolescentes, Art. 318
      Bis
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_exposicion_sexual_nna_318_bis.md
    pref_label: Exposición a Contenido Sexual a NNA (Art. 318 Bis CP)
    alt_labels:
    - Exposición contenido sexual Art. 318 Bis
    notation: Exposición a contenido sexual a niñas, niños o adolescentes, Art. 318
      Bis
  - raw_value: Abuso sexual de niñas, niños o adolescentes por medios digitales, Art.
      312 Sexies
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_abuso_sexual_digital_312_sexies.md
    pref_label: Abuso Sexual NNA por Medios Digitales (Art. 312 Sexies CP)
    alt_labels:
    - Abuso sexual digital Art. 312 Sexies
    notation: Abuso sexual de niñas, niños o adolescentes por medios digitales, Art.
      312 Sexies
  - raw_value: Actos Sexuales Abusivos, Art.312 Bis.
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_actos_sexuales_abusivos_312_bis.md
    pref_label: Actos Sexuales Abusivos (Art. 312 Bis CP)
    alt_labels:
    - Actos Sexuales Abusivos Art. 312 Bis
    notation: Actos Sexuales Abusivos, Art.312 Bis.
  - raw_value: Acoso Político, Art.238 p
    concept_id: delitos-de-genero-y-violencia-2025:concepts/delito_acoso_politico_238.md
    pref_label: Acoso Político (Art. 238 CP)
    alt_labels:
    - Acoso Político Art. 238
    notation: Acoso Político, Art.238 p
- field_name: hecho_gestion
  concept_id: delitos-de-genero-y-violencia-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_mes
  concept_id: delitos-de-genero-y-violencia-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_dia
  concept_id: delitos-de-genero-y-violencia-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_dia_semana
  concept_id: delitos-de-genero-y-violencia-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_hora
  concept_id: delitos-de-genero-y-violencia-2025:concepts/tiempo_hecho.md
  rdf_type: https://schema.org/Date
  aggregation_behavior: none
- field_name: hecho_departamento
  concept_id: delitos-de-genero-y-violencia-2025:concepts/ubicacion_hecho.md
  rdf_type: https://schema.org/addressRegion
  aggregation_behavior: none
  value_labels:
  - raw_value: SANTA CRUZ
    concept_id: delitos-de-genero-y-violencia-2025:concepts/depto_santa_cruz.md
    pref_label: Santa Cruz
    alt_labels:
    - SANTA CRUZ
    - Departamento de Santa Cruz
    - BO-S
    notation: SANTA CRUZ
  - raw_value: LA PAZ
    concept_id: delitos-de-genero-y-violencia-2025:concepts/depto_la_paz.md
    pref_label: La Paz
    alt_labels:
    - LA PAZ
    - Departamento de La Paz
    - BO-L
    notation: LA PAZ
  - raw_value: COCHABAMBA
    concept_id: delitos-de-genero-y-violencia-2025:concepts/depto_cochabamba.md
    pref_label: Cochabamba
    alt_labels:
    - COCHABAMBA
    - Departamento de Cochabamba
    - BO-C
    notation: COCHABAMBA
  - raw_value: TARIJA
    concept_id: delitos-de-genero-y-violencia-2025:concepts/depto_tarija.md
    pref_label: Tarija
    alt_labels:
    - TARIJA
    - Departamento de Tarija
    - BO-T
    notation: TARIJA
  - raw_value: CHUQUISACA
    concept_id: delitos-de-genero-y-violencia-2025:concepts/depto_chuquisaca.md
    pref_label: Chuquisaca
    alt_labels:
    - CHUQUISACA
    - Departamento de Chuquisaca
    - BO-H
    notation: CHUQUISACA
  - raw_value: POTOSI
    concept_id: delitos-de-genero-y-violencia-2025:concepts/depto_potosi.md
    pref_label: Potosí
    alt_labels:
    - POTOSI
    - Departamento de Potosí
    - BO-P
    notation: POTOSI
  - raw_value: ORURO
    concept_id: delitos-de-genero-y-violencia-2025:concepts/depto_oruro.md
    pref_label: Oruro
    alt_labels:
    - ORURO
    - Departamento de Oruro
    - BO-O
    notation: ORURO
  - raw_value: BENI
    concept_id: delitos-de-genero-y-violencia-2025:concepts/depto_beni.md
    pref_label: Beni
    alt_labels:
    - BENI
    - Departamento de Beni
    - BO-B
    notation: BENI
  - raw_value: PANDO
    concept_id: delitos-de-genero-y-violencia-2025:concepts/depto_pando.md
    pref_label: Pando
    alt_labels:
    - PANDO
    - Departamento de Pando
    - BO-N
    notation: PANDO
- field_name: hecho_municipio
  concept_id: delitos-de-genero-y-violencia-2025:concepts/ubicacion_hecho.md
  rdf_type: https://schema.org/addressLocality
  aggregation_behavior: none
- field_name: denuncia_fecha_hora
  concept_id: delitos-de-genero-y-violencia-2025:concepts/fecha_denuncia.md
  rdf_type: https://schema.org/DateTime
  aggregation_behavior: none
- field_name: agresor_sexo
  concept_id: delitos-de-genero-y-violencia-2025:concepts/agresor_demografia.md
  rdf_type: https://schema.org/gender
  aggregation_behavior: none
  value_labels:
  - raw_value: F
    concept_id: delitos-de-genero-y-violencia-2025:concepts/sexo_femenino.md
    pref_label: Femenino
    alt_labels:
    - Mujer
    - Femenina
    notation: F
    exact_match:
    - https://www.wikidata.org/wiki/Q6581072
  - raw_value: M
    concept_id: delitos-de-genero-y-violencia-2025:concepts/sexo_masculino.md
    pref_label: Masculino
    alt_labels:
    - Hombre
    - Varón
    notation: M
    exact_match:
    - https://www.wikidata.org/wiki/Q6581097
- field_name: agresor_edad
  concept_id: delitos-de-genero-y-violencia-2025:concepts/agresor_demografia.md
  rdf_type: https://schema.org/Number
  aggregation_behavior: none
- field_name: agresor_nivel_educacion
  concept_id: delitos-de-genero-y-violencia-2025:concepts/nivel_educacion.md
  rdf_type: https://schema.org/educationalLevel
  aggregation_behavior: none
  value_labels:
  - raw_value: Analfabeto
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_analfabeto.md
    pref_label: Sin instrucción / Analfabeto
    alt_labels: &id001
    - Analfabeto
    - Sin escolaridad
    notation: Analfabeto
  - raw_value: Primaria
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_primaria.md
    pref_label: Educación Primaria
    alt_labels: &id002
    - Primaria
    - Nivel primario
    notation: Primaria
  - raw_value: Secundaria
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_secundaria.md
    pref_label: Educación Secundaria
    alt_labels: &id003
    - Secundaria
    - Nivel secundario
    - Bachillerato
    notation: Secundaria
  - raw_value: Técnico
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_tecnico.md
    pref_label: Formación Técnica
    alt_labels: &id004
    - Técnico
    - Técnico medio
    - Técnico superior
    notation: Técnico
  - raw_value: Licenciatura
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_licenciatura.md
    pref_label: Licenciatura Universitaria
    alt_labels: &id005
    - Licenciatura
    - Universitario
    - Pregrado
    notation: Licenciatura
  - raw_value: Diplomado
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_diplomado.md
    pref_label: Diplomado de Posgrado
    alt_labels: &id006
    - Diplomado
    - Posgrado
    notation: Diplomado
  - raw_value: Maestria
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_maestria.md
    pref_label: Maestría
    alt_labels: &id007
    - Maestria
    - Maestría
    - Magíster
    notation: Maestria
  - raw_value: Doctorado
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_doctorado.md
    pref_label: Doctorado
    alt_labels: &id008
    - Doctorado
    - PhD
    notation: Doctorado
  - raw_value: Post Doctorado
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_post_doctorado.md
    pref_label: Post Doctorado
    alt_labels:
    - Post Doctorado
    - Posdoctorado
    notation: Post Doctorado
- field_name: victima_sexo
  concept_id: delitos-de-genero-y-violencia-2025:concepts/victima_demografia.md
  rdf_type: https://schema.org/gender
  aggregation_behavior: none
  value_labels:
  - raw_value: F
    concept_id: delitos-de-genero-y-violencia-2025:concepts/sexo_femenino.md
    pref_label: Femenino
    alt_labels:
    - Mujer
    - Femenina
    notation: F
    exact_match:
    - https://www.wikidata.org/wiki/Q6581072
  - raw_value: M
    concept_id: delitos-de-genero-y-violencia-2025:concepts/sexo_masculino.md
    pref_label: Masculino
    alt_labels:
    - Hombre
    - Varón
    notation: M
    exact_match:
    - https://www.wikidata.org/wiki/Q6581097
- field_name: victima_edad
  concept_id: delitos-de-genero-y-violencia-2025:concepts/victima_demografia.md
  rdf_type: https://schema.org/Number
  aggregation_behavior: none
- field_name: victima_discapacidad
  concept_id: delitos-de-genero-y-violencia-2025:concepts/victima_discapacidad.md
  rdf_type: https://schema.org/category
  aggregation_behavior: none
  value_labels:
  - raw_value: Visual
    concept_id: delitos-de-genero-y-violencia-2025:concepts/discapacidad_visual.md
    pref_label: Discapacidad Visual
    alt_labels:
    - Visual
    - Ceguera o baja visión
    notation: Visual
  - raw_value: Intelectual
    concept_id: delitos-de-genero-y-violencia-2025:concepts/discapacidad_intelectual.md
    pref_label: Discapacidad Intelectual
    alt_labels:
    - Intelectual
    - Cognitiva
    notation: Intelectual
  - raw_value: Mental o Psíquica
    concept_id: delitos-de-genero-y-violencia-2025:concepts/discapacidad_mental_psiquica.md
    pref_label: Discapacidad Mental o Psíquica
    alt_labels:
    - Mental o Psíquica
    - Psicosocial
    notation: Mental o Psíquica
  - raw_value: Auditiva
    concept_id: delitos-de-genero-y-violencia-2025:concepts/discapacidad_auditiva.md
    pref_label: Discapacidad Auditiva
    alt_labels:
    - Auditiva
    - Sordera o hipoacusia
    notation: Auditiva
  - raw_value: Física
    concept_id: delitos-de-genero-y-violencia-2025:concepts/discapacidad_fisica.md
    pref_label: Discapacidad Física
    alt_labels:
    - Física
    - Motora
    notation: Física
- field_name: victima_nivel_educacion
  concept_id: delitos-de-genero-y-violencia-2025:concepts/nivel_educacion.md
  rdf_type: https://schema.org/educationalLevel
  aggregation_behavior: none
  value_labels:
  - raw_value: Analfabeto
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_analfabeto.md
    pref_label: Sin instrucción / Analfabeto
    alt_labels: *id001
    notation: Analfabeto
  - raw_value: Primaria
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_primaria.md
    pref_label: Educación Primaria
    alt_labels: *id002
    notation: Primaria
  - raw_value: Secundaria
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_secundaria.md
    pref_label: Educación Secundaria
    alt_labels: *id003
    notation: Secundaria
  - raw_value: Técnico
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_tecnico.md
    pref_label: Formación Técnica
    alt_labels: *id004
    notation: Técnico
  - raw_value: Licenciatura
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_licenciatura.md
    pref_label: Licenciatura Universitaria
    alt_labels: *id005
    notation: Licenciatura
  - raw_value: Diplomado
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_diplomado.md
    pref_label: Diplomado de Posgrado
    alt_labels: *id006
    notation: Diplomado
  - raw_value: Maestria
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_maestria.md
    pref_label: Maestría
    alt_labels: *id007
    notation: Maestria
  - raw_value: Doctorado
    concept_id: delitos-de-genero-y-violencia-2025:concepts/educacion_doctorado.md
    pref_label: Doctorado
    alt_labels: *id008
    notation: Doctorado
lineage:
  version: 1.0.0
  updated_at: '2026-12-20T17:20:27Z'
  transformations:
  - step: extract_datasets_portal
    tool: scripts/extract_datasets.py
    hash: sha256:de9942be31013ecd15bbc477464bafc43a0a42e7dcccf9b8ed21185140e4d8eb
---

# Delitos de Género y Violencia 2025 — Ministerio Público

## Description & Domain Context

Registros temporalizados de denuncias por delitos de género, violencia familiar y violencia sexual publicados por el Ministerio Público de Bolivia en la gestión 2025 ([delitos-de-genero-y-violencia-2025](https://portales.mp.gob.bo/datasets/delitos-de-genero-y-violencia-2025)).[^mp-datasets-delitos-de-genero-y-violencia-2025]

El corte actual contiene **39,572** registros distribuidos en **17** columnas tabulares (`completeness = 0.8351`), reflejando localmente la distribución CSV normalizada (`DELITOS_DE GÃNERO Y VIOLENCIA 2025_publico__1.csv`, 6.4 MiB).

## Methodology, Scope & Biases

- **Nombre de archivo con codificación heredada de origen:** La API del portal entrega el atributo `fileName` literal `DELITOS_DE GÃNERO Y VIOLENCIA 2025_publico__1.csv`; se preserva exactamente en disco y en `datapackage` para mantener la trazabilidad e idempotencia con el servidor.
- **Duplicados en `hash`:** Existen 10 hashes repetidos (`39,562` distintos sobre `39,572` filas); no se marca como clave primaria.
- **Valores atípicos en edad de víctima y año del hecho:** `victima_edad` presenta rango `-2` a `99` (1 valor negativo en origen, 4.1% nulo), `agresor_edad` `0` a `94` (14.6% nulo) y `hecho_gestion` `1991` a `2025` (0% nulo).
- **Alta nulabilidad en educación y discapacidad:** `agresor_nivel_educacion` (86.4% nulo, 9 categorías incluyendo `Post Doctorado`), `victima_nivel_educacion` (80.3% nulo) y `victima_discapacidad` (79.1% nulo) se registran parcialmente.
- **Concentración en `hecho_hora = 8`:** El valor `8` aparece 15,772 veces como hora predeterminada de registro.

## Data Dictionary & Semantic Anchors

| Columna(s) | Tipo | Concepto Semántico | Descripción |
| :--- | :--- | :--- | :--- |
| `hash` | `string` | [identificador_caso.md](concepts/identificador_caso.md) | Identificador alfanumérico anonimizado del caso (no necesariamente único). |
| `delito` | `string` | [delito.md](concepts/delito.md) | Tipificación penal principal registrada en el caso (16 tipos penales). |
| `hecho_gestion`, `hecho_mes`, `hecho_dia`, `hecho_dia_semana`, `hecho_hora` | `integer` | [tiempo_hecho.md](concepts/tiempo_hecho.md) | Grupo semántico temporal del hecho (año, mes, día, día de semana y hora). |
| `hecho_departamento`, `hecho_municipio` | `string` | [ubicacion_hecho.md](concepts/ubicacion_hecho.md) | Departamento y municipio de Bolivia donde ocurrió el hecho. |
| `denuncia_fecha_hora` | `datetime` | [fecha_denuncia.md](concepts/fecha_denuncia.md) | Fecha y hora de registro formal de la denuncia (`DD-MM-YYYY HH:MM:SS`). |
| `agresor_sexo`, `agresor_edad` | `string`, `integer` | [agresor_demografia.md](concepts/agresor_demografia.md) | Sexo (`F` o `M`) y edad de la persona agresora. |
| `agresor_nivel_educacion`, `victima_nivel_educacion` | `string` | [nivel_educacion.md](concepts/nivel_educacion.md) | Nivel de instrucción educativa del agresor y de la víctima. |
| `victima_sexo`, `victima_edad` | `string`, `integer` | [victima_demografia.md](concepts/victima_demografia.md) | Sexo (`F` o `M`) y edad de la víctima. |
| `victima_discapacidad` | `string` | [victima_discapacidad.md](concepts/victima_discapacidad.md) | Tipo de discapacidad registrada para la víctima. |

## Operational Interaction & Example Queries

### Consulta SQL con DataMesh SDK

```bash
DATAMESH_CATALOG_DIR=./data datamesh sql 'SELECT delito, COUNT(*) AS total FROM "delitos-de-genero-y-violencia-2025:delitos_de_genero_y_violencia_2025_csv" GROUP BY delito ORDER BY total DESC LIMIT 5'
```

### Validación Local

```bash
okf validate --json data/delitos-de-genero-y-violencia-2025
okf audit --json data/delitos-de-genero-y-violencia-2025
frictionless validate data/delitos-de-genero-y-violencia-2025/datapackage.yaml
```

[^mp-datasets-delitos-de-genero-y-violencia-2025]: Portal Datos Abiertos Ministerio Público — Delitos de Género y Violencia 2025.
