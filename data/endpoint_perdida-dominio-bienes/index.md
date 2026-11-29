---
okf_version: "0.3"
type: dcat:Dataset
id: perdida-dominio-bienes
nature: tabular
title: "Pérdida de Dominio de Bienes — Ministerio Público"
description: "Registro público de bienes sujetos a acciones de pérdida de dominio publicado por el Ministerio Público de Bolivia, con seguimiento histórico de vigencia y diccionario semántico OKF/SKOS."
license: "CC0-1.0"
status: active
tags:
  - justicia
  - perdida-dominio-bienes
  - bienes-incautados
  - bolivia
  - ministerio-publico
  - datos-abiertos
dimensions:
  - creadoEn
  - tipoBien_nombre
  - ubicacion_departamento
  - activo
skos:
  - "http://www.w3.org/ns/dcat#Dataset"
  - "https://schema.org/Dataset"
  - "https://schema.org/Thing"
spatial:
  country: BO
  granularity: municipality
temporal:
  start: "2020-12-29T15:42:20Z"
  frequency: daily
  timezone: "America/La_Paz"
generated:
  by: "process:extract_mp_endpoints"
  at: "2026-11-28T18:53:00Z"
freshness:
  cadence: P1D
sources:
  - id: mp-perdida-dominio-bienes-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes"
    title: "API Portal Web Ministerio Público — Pérdida de Dominio de Bienes"
contracts:
  - type: datapackage
    path: "./datapackage.yaml"
policy: allow_all
semantic_fields:
  - field_name: id
    concept_id: "endpoint_perdida-dominio-bienes:concepts/id_bien.md"
    rdf_type: "https://schema.org/identifier"
    aggregation_behavior: count
  - field_name: estado
    concept_id: "endpoint_perdida-dominio-bienes:concepts/estado_registro.md"
    rdf_type: "https://schema.org/Boolean"
    aggregation_behavior: none
  - field_name: nombre
    concept_id: "endpoint_perdida-dominio-bienes:concepts/nombre_bien.md"
    rdf_type: "https://schema.org/name"
    aggregation_behavior: none
  - field_name: observacion
    concept_id: "endpoint_perdida-dominio-bienes:concepts/observacion_bien.md"
    rdf_type: "https://schema.org/description"
    aggregation_behavior: none
  - field_name: publicado
    concept_id: "endpoint_perdida-dominio-bienes:concepts/estado_publicacion.md"
    rdf_type: "https://schema.org/Boolean"
    aggregation_behavior: none
  - field_name: municipioId
    concept_id: "endpoint_perdida-dominio-bienes:concepts/ubicacion_geografica.md"
    rdf_type: "https://schema.org/Place"
    aggregation_behavior: none
  - field_name: creadoEn
    concept_id: "endpoint_perdida-dominio-bienes:concepts/fecha_creacion.md"
    rdf_type: "https://schema.org/dateCreated"
    aggregation_behavior: none
  - field_name: caso_cud
    concept_id: "endpoint_perdida-dominio-bienes:concepts/caso_cud.md"
    rdf_type: "https://schema.org/identifier"
    aggregation_behavior: count
  - field_name: tipoBien_nombre
    concept_id: "endpoint_perdida-dominio-bienes:concepts/tipo_bien.md"
    rdf_type: "https://schema.org/category"
    aggregation_behavior: none
    value_labels:
      - raw_value: "CASA"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/tipo_bien_casa.md"
        pref_label: "Casa / Vivienda"
        alt_labels: ["CASA", "Vivienda"]
        notation: "CASA"
        exact_match: ["https://www.wikidata.org/wiki/Q3947"]
      - raw_value: "AUTOMÓVILE"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/tipo_bien_automovil.md"
        pref_label: "Automóvil"
        alt_labels: ["AUTOMÓVILE", "Auto"]
        notation: "AUTOMÓVILE"
        exact_match: ["https://www.wikidata.org/wiki/Q1420"]
      - raw_value: "VAGONETA"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/tipo_bien_vagoneta.md"
        pref_label: "Vagoneta"
        alt_labels: ["VAGONETA", "SUV"]
        notation: "VAGONETA"
      - raw_value: "CAMIONETA"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/tipo_bien_camioneta.md"
        pref_label: "Camioneta"
        alt_labels: ["CAMIONETA", "Pickup"]
        notation: "CAMIONETA"
        exact_match: ["https://www.wikidata.org/wiki/Q215601"]
      - raw_value: "MOTOCICLETA"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/tipo_bien_motocicleta.md"
        pref_label: "Motocicleta"
        alt_labels: ["MOTOCICLETA", "Moto"]
        notation: "MOTOCICLETA"
        exact_match: ["https://www.wikidata.org/wiki/Q34493"]
      - raw_value: "CAMION"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/tipo_bien_camion.md"
        pref_label: "Camión"
        alt_labels: ["CAMION"]
        notation: "CAMION"
        exact_match: ["https://www.wikidata.org/wiki/Q43193"]
      - raw_value: "FINCAS"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/tipo_bien_fincas.md"
        pref_label: "Fincas / Predios rurales"
        alt_labels: ["FINCAS", "Propiedad rural"]
        notation: "FINCAS"
      - raw_value: "TRACTO CAMION"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/tipo_bien_tracto_camion.md"
        pref_label: "Tractocamión"
        alt_labels: ["TRACTO CAMION", "Tráiler"]
        notation: "TRACTO CAMION"
      - raw_value: "AVIONETA"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/tipo_bien_avioneta.md"
        pref_label: "Avioneta"
        alt_labels: ["AVIONETA", "Aeronave liviana"]
        notation: "AVIONETA"
      - raw_value: "LOTE"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/tipo_bien_lote.md"
        pref_label: "Lote / Terreno urbano"
        alt_labels: ["LOTE", "Terreno"]
        notation: "LOTE"
      - raw_value: "DÓLARES"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/tipo_bien_dolares.md"
        pref_label: "Dólares estadounidenses"
        alt_labels: ["DÓLARES", "USD"]
        notation: "DÓLARES"
        exact_match: ["https://www.wikidata.org/wiki/Q4917"]
      - raw_value: "BOLIVIANOS"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/tipo_bien_bolivianos.md"
        pref_label: "Bolivianos (moneda nacional)"
        alt_labels: ["BOLIVIANOS", "BOB"]
        notation: "BOLIVIANOS"
        exact_match: ["https://www.wikidata.org/wiki/Q200737"]
  - field_name: caracteristicasBienes
    concept_id: "endpoint_perdida-dominio-bienes:concepts/caracteristicas_bienes.md"
    rdf_type: "https://schema.org/additionalProperty"
    aggregation_behavior: none
  - field_name: archivos
    concept_id: "endpoint_perdida-dominio-bienes:concepts/archivos_bien.md"
    rdf_type: "https://schema.org/associatedMedia"
    aggregation_behavior: none
  - field_name: ubicacion_id
    concept_id: "endpoint_perdida-dominio-bienes:concepts/ubicacion_geografica.md"
    rdf_type: "https://schema.org/identifier"
    aggregation_behavior: none
  - field_name: ubicacion_pais
    concept_id: "endpoint_perdida-dominio-bienes:concepts/ubicacion_geografica.md"
    rdf_type: "https://schema.org/addressCountry"
    aggregation_behavior: none
  - field_name: ubicacion_departamento
    concept_id: "endpoint_perdida-dominio-bienes:concepts/ubicacion_departamento.md"
    rdf_type: "https://schema.org/addressRegion"
    aggregation_behavior: none
    value_labels:
      - raw_value: "TARIJA"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/depto_tarija.md"
        pref_label: "Tarija"
        alt_labels: ["TARIJA", "Departamento de Tarija"]
        notation: "TARIJA"
      - raw_value: "BENI"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/depto_beni.md"
        pref_label: "Beni"
        alt_labels: ["BENI", "Departamento del Beni"]
        notation: "BENI"
      - raw_value: "COCHABAMBA"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/depto_cochabamba.md"
        pref_label: "Cochabamba"
        alt_labels: ["COCHABAMBA", "Departamento de Cochabamba"]
        notation: "COCHABAMBA"
      - raw_value: "SANTA CRUZ"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/depto_santa_cruz.md"
        pref_label: "Santa Cruz"
        alt_labels: ["SANTA CRUZ", "Departamento de Santa Cruz"]
        notation: "SANTA CRUZ"
      - raw_value: "POTOSÍ"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/depto_potosi.md"
        pref_label: "Potosí"
        alt_labels: ["POTOSÍ", "POTOSI", "Departamento de Potosí"]
        notation: "POTOSÍ"
  - field_name: ubicacion_municipio
    concept_id: "endpoint_perdida-dominio-bienes:concepts/ubicacion_geografica.md"
    rdf_type: "https://schema.org/addressLocality"
    aggregation_behavior: none
  - field_name: ubicacion_codigoMunicipio
    concept_id: "endpoint_perdida-dominio-bienes:concepts/ubicacion_geografica.md"
    rdf_type: "https://schema.org/identifier"
    aggregation_behavior: none
  - field_name: activo
    concept_id: "endpoint_perdida-dominio-bienes:concepts/estado_activo.md"
    rdf_type: "https://schema.org/Boolean"
    aggregation_behavior: none
    value_labels:
      - raw_value: "true"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/estado_activo_vigente.md"
        pref_label: "Vigente en portal"
        notation: "true"
      - raw_value: "false"
        concept_id: "endpoint_perdida-dominio-bienes:concepts/estado_activo_retirado.md"
        pref_label: "Retirado del portal"
        notation: "false"
  - field_name: primera_vez_visto
    concept_id: "endpoint_perdida-dominio-bienes:concepts/trazabilidad_temporal.md"
    rdf_type: "http://www.w3.org/ns/prov#generatedAtTime"
    aggregation_behavior: none
  - field_name: ultima_vez_visto
    concept_id: "endpoint_perdida-dominio-bienes:concepts/trazabilidad_temporal.md"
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

# Pérdida de Dominio de Bienes — Ministerio Público

## Description & Domain Context

Conjunto de datos tabulares y JSON extraído del portal público de pérdida de dominio de bienes del Ministerio Público de Bolivia (`https://portales.mp.gob.bo/perdida_dominio_bienes`) mediante su API JSON (`POST https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes`).[^mp-perdida-dominio-bienes-api]

Cada registro describe un bien inmueble, vehículo, aeronave, divisa u otro activo sujeto a acción de pérdida de dominio, incluyendo su identificador, tipo de bien, código de caso (`caso_cud`), observaciones de custodia y marcas de trazabilidad temporal.

## Methodology, Scope & Biases

- **Dispersión geográfica (97.1 % nulo en `ubicacion_*`):** En el corte inicial (`450` registros), solo `13` bienes recientes incluyen `municipioId` y el subobjeto `ubicacion` (`ubicacion_id`, `ubicacion_pais`, `ubicacion_departamento`, `ubicacion_municipio`, `ubicacion_codigoMunicipio`); el `97.1 %` restante carece de desglose territorial en origen. Se eliminó la clave espuria `ubicacion` (100 % nula en la extracción legada).
- **Arreglos JSON anidados (`caracteristicasBienes` y `archivos`):** El `97.1 %` de los bienes tiene `caracteristicasBienes = []` y el `98.0 %` tiene `archivos = []`. En la distribución CSV ambos campos se serializan como cadenas JSON compactas, mientras que en `perdida-dominio-bienes.json` se preservan como arreglos nativos.
- **Cobertura del corte inicial:** El snapshot local corresponde a las páginas 1–9 (`450` registros únicos de un universo reportado de `814` registros en la API); el extractor automatizado completa la paginación hasta `ceil(total / size)`.
- **Retención histórica (`activo`) y literalidad:** Registros retirados del portal se conservan con `activo = false`. Las etiquetas de origen se mantienen sin alteración ortográfica (p. ej. `AUTOMÓVILE`).

## Data Dictionary & Semantic Anchors

| Columna(s) | Tipo | Concepto Semántico | Descripción |
| :--- | :--- | :--- | :--- |
| `id` | `integer` | [id_bien.md](concepts/id_bien.md) | Identificador único del bien (`primaryKey`). |
| `estado` | `boolean` | [estado_registro.md](concepts/estado_registro.md) | Estado administrativo del registro en origen. |
| `nombre` | `string` | [nombre_bien.md](concepts/nombre_bien.md) | Denominación textual breve del bien. |
| `observacion` | `string` | [observacion_bien.md](concepts/observacion_bien.md) | Notas opcionales de custodia o entrega (80.9 % nulo). |
| `publicado` | `boolean` | [estado_publicacion.md](concepts/estado_publicacion.md) | Indicador de visibilidad pública en origen. |
| `creadoEn` | `datetime` | [fecha_creacion.md](concepts/fecha_creacion.md) | Fecha de creación del registro (ISO 8601 UTC). |
| `caso_cud` | `string` | [caso_cud.md](concepts/caso_cud.md) | Código Único de Denuncia del caso asociado. |
| `tipoBien_nombre` | `string` | [tipo_bien.md](concepts/tipo_bien.md) | Categoría del bien (`CASA`, `AUTOMÓVILE`, `VAGONETA`, etc.). |
| `caracteristicasBienes` | `string` / `array` | [caracteristicas_bienes.md](concepts/caracteristicas_bienes.md) | Arreglo de características técnicas (JSON compacto en CSV). |
| `archivos` | `string` / `array` | [archivos_bien.md](concepts/archivos_bien.md) | Arreglo de documentos/imágenes adjuntos (JSON compacto en CSV). |
| `municipioId`, `ubicacion_id`, `ubicacion_pais`, `ubicacion_municipio`, `ubicacion_codigoMunicipio` | `integer` / `string` | [ubicacion_geografica.md](concepts/ubicacion_geografica.md) | Atributos espaciales municipales (97.1 % nulo). |
| `ubicacion_departamento` | `string` | [ubicacion_departamento.md](concepts/ubicacion_departamento.md) | Departamento de Bolivia del bien (97.1 % nulo). |
| `activo` | `boolean` | [estado_activo.md](concepts/estado_activo.md) | Vigencia histórica en la extracción (`true` / `false`). |
| `primera_vez_visto`, `ultima_vez_visto` | `datetime` | [trazabilidad_temporal.md](concepts/trazabilidad_temporal.md) | Marcas temporales UTC de monitoreo histórico. |

## Operational Interaction & Example Queries

### Consulta SQL con DataMesh SDK

```bash
DATAMESH_CATALOG_DIR=./data datamesh sql 'SELECT tipoBien_nombre, COUNT(*) AS total FROM "endpoint_perdida-dominio-bienes:perdida_dominio_bienes_csv" GROUP BY tipoBien_nombre ORDER BY total DESC LIMIT 10'
```

### Validación Local

```bash
okf validate --json data/endpoint_perdida-dominio-bienes
okf audit --json data/endpoint_perdida-dominio-bienes
frictionless validate data/endpoint_perdida-dominio-bienes/datapackage.yaml
```

[^mp-perdida-dominio-bienes-api]: API Portal Web Ministerio Público — Pérdida de Dominio de Bienes.
