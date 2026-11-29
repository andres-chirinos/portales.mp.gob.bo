---
okf_version: "0.3"
type: dcat:Dataset
id: personas-rebeldia
nature: tabular
title: "Personas en Rebeldía (API) — Ministerio Público"
description: "Registro público de personas declaradas en rebeldía extraído del endpoint JSON del Ministerio Público de Bolivia, con clave primaria subrogada row_hash y diccionario semántico OKF/SKOS."
license: "CC0-1.0"
status: active
tags:
  - justicia
  - personas-rebeldia
  - bolivia
  - ministerio-publico
  - datos-abiertos
dimensions:
  - fechaInicio
  - edadHastaInicioProceso
  - activo
skos:
  - "http://www.w3.org/ns/dcat#Dataset"
  - "https://schema.org/Dataset"
  - "https://schema.org/Person"
spatial:
  country: BO
  granularity: country
temporal:
  start: "1988-07-19T04:00:00Z"
  frequency: daily
  timezone: "America/La_Paz"
generated:
  by: "process:extract_mp_endpoints"
  at: "2026-11-28T18:53:00Z"
freshness:
  cadence: P1D
sources:
  - id: mp-personas-rebeldia-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia"
    title: "API Portal Web Ministerio Público — Personas en Rebeldía"
contracts:
  - type: datapackage
    path: "./datapackage.yaml"
policy: allow_all
semantic_fields:
  - field_name: row_hash
    concept_id: "endpoint_personas-rebeldia:concepts/row_hash.md"
    rdf_type: "https://schema.org/identifier"
    aggregation_behavior: count
  - field_name: fechaInicio
    concept_id: "endpoint_personas-rebeldia:concepts/fecha_inicio.md"
    rdf_type: "https://schema.org/startDate"
    aggregation_behavior: none
  - field_name: archivoMsFileId
    concept_id: "endpoint_personas-rebeldia:concepts/archivos_rebeldia.md"
    rdf_type: "https://schema.org/DigitalDocument"
    aggregation_behavior: none
  - field_name: casoCud
    concept_id: "endpoint_personas-rebeldia:concepts/caso_cud.md"
    rdf_type: "https://schema.org/identifier"
    aggregation_behavior: count
  - field_name: personaNombres
    concept_id: "endpoint_personas-rebeldia:concepts/identidad_persona.md"
    rdf_type: "https://schema.org/givenName"
    aggregation_behavior: none
  - field_name: personaPrimerApellido
    concept_id: "endpoint_personas-rebeldia:concepts/identidad_persona.md"
    rdf_type: "https://schema.org/familyName"
    aggregation_behavior: none
  - field_name: personaSegundoApellido
    concept_id: "endpoint_personas-rebeldia:concepts/identidad_persona.md"
    rdf_type: "https://schema.org/familyName"
    aggregation_behavior: none
  - field_name: personaCi
    concept_id: "endpoint_personas-rebeldia:concepts/documento_identidad.md"
    rdf_type: "https://schema.org/identifier"
    aggregation_behavior: none
  - field_name: personaSegipFotoMsFileId
    concept_id: "endpoint_personas-rebeldia:concepts/archivos_rebeldia.md"
    rdf_type: "https://schema.org/image"
    aggregation_behavior: none
  - field_name: edadHastaInicioProceso
    concept_id: "endpoint_personas-rebeldia:concepts/edad_inicio_proceso.md"
    rdf_type: "https://schema.org/QuantitativeValue"
    aggregation_behavior: avg
  - field_name: activo
    concept_id: "endpoint_personas-rebeldia:concepts/estado_activo.md"
    rdf_type: "https://schema.org/Boolean"
    aggregation_behavior: none
    value_labels:
      - raw_value: "true"
        concept_id: "endpoint_personas-rebeldia:concepts/estado_activo_vigente.md"
        pref_label: "Vigente en portal"
        notation: "true"
      - raw_value: "false"
        concept_id: "endpoint_personas-rebeldia:concepts/estado_activo_retirado.md"
        pref_label: "Retirado del portal"
        notation: "false"
  - field_name: primera_vez_visto
    concept_id: "endpoint_personas-rebeldia:concepts/trazabilidad_temporal.md"
    rdf_type: "http://www.w3.org/ns/prov#generatedAtTime"
    aggregation_behavior: none
  - field_name: ultima_vez_visto
    concept_id: "endpoint_personas-rebeldia:concepts/trazabilidad_temporal.md"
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

# Personas en Rebeldía (API) — Ministerio Público

## Description & Domain Context

Conjunto de datos tabulares (CSV-only para control de tamaño en Git) extraído del endpoint JSON público de personas declaradas en rebeldía del Ministerio Público de Bolivia (`POST https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia`).[^mp-personas-rebeldia-api]

Cada fila representa una persona declarada en rebeldía dentro de un expediente (`casoCud`), con su fecha de inicio, nombres y apellidos, cédula de identidad parcialmente enmascarada, edad calculada al inicio del proceso e identificadores opcionales de documento y fotografía SEGIP.

## Methodology, Scope & Biases

- **Clave primaria subrogada (`row_hash`) y deduplicación:** A diferencia de otros endpoints del portal, la API de `personas-rebeldia` **no incluye un campo `id`** y emite duplicados intra-página (`260` filas repetidas en el snapshot local de `14,302` filas, reducidas a `14,042` filas únicas). El pipeline calcula un digest SHA-256 determinístico (`row_hash`) sobre los campos de contenido de origen (excluyendo `primera_vez_visto` / `ultima_vez_visto`).
- **Paginación post-filtrada y cobertura:** Cada página solicitada con `size=50` devuelve entre `31` y `50` registros tras filtrado en servidor, por lo que la paginación debe guiarse por `ceil(total / size)` (`~590` páginas para `29,497` registros totales en la API; el corte local contiene las páginas 1–295).
- **Outliers y anomalías de origen:** Se observa un valor atípico extremo `edadHastaInicioProceso = 826` (junto con fechas de inicio futuras como `2029-03-17T04:00:00.000Z`) atribuibles a errores de digitación en origen. Se conservan los valores literales y se documentan para filtrado analítico (`edadHastaInicioProceso <= 120`).
- **Privacidad y enmascaramiento:** `personaCi` llega parcialmente enmascarado (`****NNN`). Aunque es información pública oficial, contiene nombres completos y referencias fotográficas; se recomienda minimización en redistribuciones derivadas.
- **Formato CSV-only:** Para evitar el crecimiento innecesario del historial Git (un JSON formateado completo supera ~13.9 MiB por commit), este paquete publica únicamente la distribución tabular CSV (`personas-rebeldia.csv`).

## Data Dictionary & Semantic Anchors

| Columna(s) | Tipo | Concepto Semántico | Descripción |
| :--- | :--- | :--- | :--- |
| `row_hash` | `string` | [row_hash.md](concepts/row_hash.md) | Hash SHA-256 determinístico (`primaryKey`, único). |
| `fechaInicio` | `datetime` | [fecha_inicio.md](concepts/fecha_inicio.md) | Fecha de inicio del proceso o rebeldía (ISO 8601 UTC). |
| `archivoMsFileId`, `personaSegipFotoMsFileId` | `string` | [archivos_rebeldia.md](concepts/archivos_rebeldia.md) | IDs hexadecimales de 24 caracteres para resolución y foto SEGIP. |
| `casoCud` | `string` | [caso_cud.md](concepts/caso_cud.md) | Código Único de Denuncia del expediente penal. |
| `personaNombres`, `personaPrimerApellido`, `personaSegundoApellido` | `string` | [identidad_persona.md](concepts/identidad_persona.md) | Nombres y apellidos de la persona declarada en rebeldía. |
| `personaCi` | `string` | [documento_identidad.md](concepts/documento_identidad.md) | Cédula de identidad enmascarada (`****NNN`). |
| `edadHastaInicioProceso` | `integer` | [edad_inicio_proceso.md](concepts/edad_inicio_proceso.md) | Edad entera hasta el inicio del proceso (incluye outlier `826`). |
| `activo` | `boolean` | [estado_activo.md](concepts/estado_activo.md) | Vigencia histórica en la extracción (`true` / `false`). |
| `primera_vez_visto`, `ultima_vez_visto` | `datetime` | [trazabilidad_temporal.md](concepts/trazabilidad_temporal.md) | Marcas temporales UTC de monitoreo histórico. |

## Operational Interaction & Example Queries

### Consulta SQL con DataMesh SDK

```bash
DATAMESH_CATALOG_DIR=./data datamesh sql 'SELECT CASE WHEN edadHastaInicioProceso <= 120 THEN CAST(FLOOR(edadHastaInicioProceso / 10) * 10 AS INTEGER) ELSE -1 END AS decada_edad, COUNT(*) AS total FROM "endpoint_personas-rebeldia:personas_rebeldia_csv" GROUP BY decada_edad ORDER BY decada_edad'
```

### Validación Local

```bash
okf validate --json data/endpoint_personas-rebeldia
okf audit --json data/endpoint_personas-rebeldia
frictionless validate data/endpoint_personas-rebeldia/datapackage.yaml
```

[^mp-personas-rebeldia-api]: API Portal Web Ministerio Público — Personas en Rebeldía.
