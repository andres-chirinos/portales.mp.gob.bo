---
okf_version: "0.3"
type: dcat:Dataset
id: edictos
nature: tabular
title: "Edictos — Ministerio Público"
description: "Registro público de notificaciones y citaciones por edicto del Ministerio Público de Bolivia, particionado mensualmente en CSV con diccionario semántico OKF/SKOS."
license: "CC0-1.0"
status: active
tags:
  - justicia
  - edictos
  - notificaciones
  - bolivia
  - ministerio-publico
  - datos-abiertos
dimensions:
  - creadoEn
  - caso_actividad
  - ubicacion_departamento
  - activo
skos:
  - "http://www.w3.org/ns/dcat#Dataset"
  - "https://schema.org/Dataset"
  - "https://schema.org/GovernmentService"
spatial:
  country: BO
  granularity: municipality
temporal:
  start: "2026-03-27T17:40:45Z"
  frequency: daily
  timezone: "America/La_Paz"
generated:
  by: "process:extract_mp_endpoints"
  at: "2026-11-28T18:53:00Z"
freshness:
  cadence: P1D
sources:
  - id: mp-edictos-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos"
    title: "API Portal Web Ministerio Público — Edictos"
contracts:
  - type: datapackage
    path: "./datapackage.yaml"
policy: allow_all
semantic_fields:
  - field_name: id
    concept_id: "endpoint_edictos:concepts/id_edicto.md"
    rdf_type: "https://schema.org/identifier"
    aggregation_behavior: count
  - field_name: creadoEn
    concept_id: "endpoint_edictos:concepts/fecha_creacion.md"
    rdf_type: "https://schema.org/dateCreated"
    aggregation_behavior: none
  - field_name: sujeto_nombreCompleto
    concept_id: "endpoint_edictos:concepts/sujeto_edicto.md"
    rdf_type: "https://schema.org/Person"
    aggregation_behavior: none
  - field_name: solicitante_nombreCompleto
    concept_id: "endpoint_edictos:concepts/actores_procesales.md"
    rdf_type: "https://schema.org/Person"
    aggregation_behavior: none
  - field_name: notificador_nombreCompleto
    concept_id: "endpoint_edictos:concepts/actores_procesales.md"
    rdf_type: "https://schema.org/Person"
    aggregation_behavior: none
  - field_name: caso_cud
    concept_id: "endpoint_edictos:concepts/caso_cud.md"
    rdf_type: "https://schema.org/identifier"
    aggregation_behavior: count
  - field_name: caso_actividad
    concept_id: "endpoint_edictos:concepts/caso_actividad.md"
    rdf_type: "https://schema.org/category"
    aggregation_behavior: none
    value_labels:
      - raw_value: "Resolución Fiscal Rechazo 304 inc 3"
        concept_id: "endpoint_edictos:concepts/actividad_rechazo_304_3.md"
        pref_label: "Rechazo fiscal (Art. 304 inc. 3 CPP)"
        notation: "Resolución Fiscal Rechazo 304 inc 3"
      - raw_value: "Citación"
        concept_id: "endpoint_edictos:concepts/actividad_citacion.md"
        pref_label: "Citación procesal"
        notation: "Citación"
      - raw_value: "Resolución Fiscal Rechazo 304 inc 4"
        concept_id: "endpoint_edictos:concepts/actividad_rechazo_304_4.md"
        pref_label: "Rechazo fiscal (Art. 304 inc. 4 CPP)"
        notation: "Resolución Fiscal Rechazo 304 inc 4"
      - raw_value: "Objeción a Rechazo"
        concept_id: "endpoint_edictos:concepts/actividad_objecion_rechazo.md"
        pref_label: "Objeción a resolución de rechazo"
        notation: "Objeción a Rechazo"
      - raw_value: "Resolución de Sobreseimiento"
        concept_id: "endpoint_edictos:concepts/actividad_sobreseimiento.md"
        pref_label: "Resolución de sobreseimiento"
        notation: "Resolución de Sobreseimiento"
      - raw_value: "Resolución Fiscal Rechazo 304 inc 2"
        concept_id: "endpoint_edictos:concepts/actividad_rechazo_304_2.md"
        pref_label: "Rechazo fiscal (Art. 304 inc. 2 CPP)"
        notation: "Resolución Fiscal Rechazo 304 inc 2"
      - raw_value: "Notificación por Edicto"
        concept_id: "endpoint_edictos:concepts/actividad_notificacion_edicto.md"
        pref_label: "Notificación genérica por edicto"
        notation: "Notificación por Edicto"
  - field_name: caso_descripcion
    concept_id: "endpoint_edictos:concepts/caso_descripcion.md"
    rdf_type: "https://schema.org/description"
    aggregation_behavior: none
  - field_name: caso_archivoId
    concept_id: "endpoint_edictos:concepts/caso_archivo_id.md"
    rdf_type: "https://schema.org/DigitalDocument"
    aggregation_behavior: none
  - field_name: caso_institucionId
    concept_id: "endpoint_edictos:concepts/caso_institucion_id.md"
    rdf_type: "https://schema.org/identifier"
    aggregation_behavior: none
  - field_name: ubicacion_id
    concept_id: "endpoint_edictos:concepts/ubicacion_geografica.md"
    rdf_type: "https://schema.org/identifier"
    aggregation_behavior: none
  - field_name: ubicacion_pais
    concept_id: "endpoint_edictos:concepts/ubicacion_geografica.md"
    rdf_type: "https://schema.org/addressCountry"
    aggregation_behavior: none
  - field_name: ubicacion_departamento
    concept_id: "endpoint_edictos:concepts/ubicacion_departamento.md"
    rdf_type: "https://schema.org/addressRegion"
    aggregation_behavior: none
    value_labels:
      - raw_value: "CHUQUISACA"
        concept_id: "endpoint_edictos:concepts/depto_chuquisaca.md"
        pref_label: "Chuquisaca"
        alt_labels: ["CHUQUISACA", "Departamento de Chuquisaca"]
        notation: "CHUQUISACA"
      - raw_value: "ORURO"
        concept_id: "endpoint_edictos:concepts/depto_oruro.md"
        pref_label: "Oruro"
        alt_labels: ["ORURO", "Departamento de Oruro"]
        notation: "ORURO"
      - raw_value: "LA PAZ"
        concept_id: "endpoint_edictos:concepts/depto_la_paz.md"
        pref_label: "La Paz"
        alt_labels: ["LA PAZ", "Departamento de La Paz"]
        notation: "LA PAZ"
      - raw_value: "POTOSÍ"
        concept_id: "endpoint_edictos:concepts/depto_potosi.md"
        pref_label: "Potosí"
        alt_labels: ["POTOSÍ", "POTOSI", "Departamento de Potosí"]
        notation: "POTOSÍ"
      - raw_value: "COCHABAMBA"
        concept_id: "endpoint_edictos:concepts/depto_cochabamba.md"
        pref_label: "Cochabamba"
        alt_labels: ["COCHABAMBA", "Departamento de Cochabamba"]
        notation: "COCHABAMBA"
      - raw_value: "SANTA CRUZ"
        concept_id: "endpoint_edictos:concepts/depto_santa_cruz.md"
        pref_label: "Santa Cruz"
        alt_labels: ["SANTA CRUZ", "Departamento de Santa Cruz"]
        notation: "SANTA CRUZ"
  - field_name: ubicacion_municipio
    concept_id: "endpoint_edictos:concepts/ubicacion_geografica.md"
    rdf_type: "https://schema.org/addressLocality"
    aggregation_behavior: none
  - field_name: ubicacion_codigoMunicipio
    concept_id: "endpoint_edictos:concepts/ubicacion_geografica.md"
    rdf_type: "https://schema.org/identifier"
    aggregation_behavior: none
  - field_name: ubicacion_oficina
    concept_id: "endpoint_edictos:concepts/ubicacion_oficina.md"
    rdf_type: "https://schema.org/GovernmentOrganization"
    aggregation_behavior: none
  - field_name: activo
    concept_id: "endpoint_edictos:concepts/estado_activo.md"
    rdf_type: "https://schema.org/Boolean"
    aggregation_behavior: none
    value_labels:
      - raw_value: "true"
        concept_id: "endpoint_edictos:concepts/estado_activo_vigente.md"
        pref_label: "Vigente en portal"
        notation: "true"
      - raw_value: "false"
        concept_id: "endpoint_edictos:concepts/estado_activo_retirado.md"
        pref_label: "Retirado del portal"
        notation: "false"
  - field_name: primera_vez_visto
    concept_id: "endpoint_edictos:concepts/trazabilidad_temporal.md"
    rdf_type: "http://www.w3.org/ns/prov#generatedAtTime"
    aggregation_behavior: none
  - field_name: ultima_vez_visto
    concept_id: "endpoint_edictos:concepts/trazabilidad_temporal.md"
    rdf_type: "http://www.w3.org/ns/prov#generatedAtTime"
    aggregation_behavior: none
lineage:
  version: "1.0.0"
  updated_at: "2026-11-28T18:53:00Z"
  transformations:
    - step: extract_api
      tool: "scripts/extract_mp_endpoints.py"
      hash: "sha256:aabec5232afc67a4ee737881dff2b71d31719be081412e3d8796ce8da2a50ccc"
---

# Edictos — Ministerio Público

## Description & Domain Context

Conjunto de datos tabulares particionado mensualmente extraído del portal público de edictos del Ministerio Público de Bolivia (`https://portales.mp.gob.bo/edictos`) mediante su API JSON (`POST https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos`).[^mp-edictos-api]

Cada registro documenta una notificación o citación pública por edicto emitida por una fiscalía o asiento fiscal, incluyendo el sujeto notificado, el fiscal solicitante, el notificador, el tipo de actuación procesal (`caso_actividad`), el identificador del documento PDF (`caso_archivoId`) y la jurisdicción territorial completa.

## Methodology, Scope & Biases

- **Escala de la API (`585,700+` registros) y particionado mensual:** El endpoint totaliza más de `585,709` edictos (`~11,715` páginas de 50 ítems). Un archivo único superaría el límite de `100 MiB` por archivo de GitHub (~197 MB en CSV y ~483 MB en JSON), por lo que el repositorio particiona los registros por mes de creación (`creadoEn[:7]` -> `edictos_YYYY-MM.csv`, iniciando con `edictos_2026-03.csv` como recurso `edictos_2026_03_csv`) y excluye el raw NDJSON completo del control de versiones.
- **Sincronización incremental (`--max-pages` / `--stop-after-seen-pages`):** La ejecución diaria en CI recorre las páginas más recientes y se detiene tras observar páginas consecutivas ya conocidas, capturando nuevas publicaciones sin re-descargar 11,700+ páginas diarias; esto implica que registros antiguos anteriores a la ventana de corte solo ingresan mediante ejecuciones de backfill segmentado.
- **Cobertura del corte inicial:** La partición `edictos_2026-03.csv` consolida `59` edictos únicos (IDs `608154`–`608212`) deduplicados a partir de las 5 páginas iniciales de referencia.
- **Texto libre y nulabilidad menor:** `caso_descripcion` carece de normalización tipográfica en origen, y `sujeto_nombreCompleto` presenta `1` valor nulo en `59` registros (`~1.7 %`).

## Data Dictionary & Semantic Anchors

| Columna(s) | Tipo | Concepto Semántico | Descripción |
| :--- | :--- | :--- | :--- |
| `id` | `integer` | [id_edicto.md](concepts/id_edicto.md) | Identificador único del edicto (`primaryKey`). |
| `creadoEn` | `datetime` | [fecha_creacion.md](concepts/fecha_creacion.md) | Fecha de emisión del edicto (ISO 8601 UTC; clave de partición mensual). |
| `sujeto_nombreCompleto` | `string` | [sujeto_edicto.md](concepts/sujeto_edicto.md) | Nombre completo de la persona notificada (nullable). |
| `solicitante_nombreCompleto`, `notificador_nombreCompleto` | `string` | [actores_procesales.md](concepts/actores_procesales.md) | Fiscal solicitante y oficial notificador intervinientes. |
| `caso_cud` | `string` | [caso_cud.md](concepts/caso_cud.md) | Código Único de Denuncia del expediente penal. |
| `caso_actividad` | `string` | [caso_actividad.md](concepts/caso_actividad.md) | Categoría procesal del edicto (Art. 304 CPP, citaciones, etc.). |
| `caso_descripcion` | `string` | [caso_descripcion.md](concepts/caso_descripcion.md) | Descripción libre de la resolución o actuación. |
| `caso_archivoId` | `string` | [caso_archivo_id.md](concepts/caso_archivo_id.md) | Identificador hexadecimal de 24 caracteres del documento PDF. |
| `caso_institucionId` | `integer` | [caso_institucion_id.md](concepts/caso_institucion_id.md) | Código entero de institución emisora (`1` = Ministerio Público). |
| `ubicacion_id`, `ubicacion_pais`, `ubicacion_municipio`, `ubicacion_codigoMunicipio` | `integer` / `string` | [ubicacion_geografica.md](concepts/ubicacion_geografica.md) | Jurisdicción municipal e INE de emisión. |
| `ubicacion_departamento` | `string` | [ubicacion_departamento.md](concepts/ubicacion_departamento.md) | Departamento de Bolivia de emisión. |
| `ubicacion_oficina` | `string` | [ubicacion_oficina.md](concepts/ubicacion_oficina.md) | Edificio, fiscalía o asiento fiscal de emisión. |
| `activo` | `boolean` | [estado_activo.md](concepts/estado_activo.md) | Vigencia histórica en la extracción (`true` / `false`). |
| `primera_vez_visto`, `ultima_vez_visto` | `datetime` | [trazabilidad_temporal.md](concepts/trazabilidad_temporal.md) | Marcas temporales UTC de monitoreo histórico. |

## Operational Interaction & Example Queries

### Consulta SQL con DataMesh SDK

```bash
DATAMESH_CATALOG_DIR=./data datamesh sql 'SELECT ubicacion_departamento, COUNT(*) AS total FROM "endpoint_edictos:edictos_2026_03_csv" GROUP BY ubicacion_departamento ORDER BY total DESC'
```

### Validación Local

```bash
okf validate --json data/endpoint_edictos
okf audit --json data/endpoint_edictos
frictionless validate data/endpoint_edictos/datapackage.yaml
```

[^mp-edictos-api]: API Portal Web Ministerio Público — Edictos.
