---
okf_version: "0.3"
type: dcat:Dataset
id: personas-desaparecidas
nature: tabular
title: "Personas Desaparecidas — Ministerio Público"
description: "Registro público de personas desaparecidas publicado por el Ministerio Público de Bolivia, con seguimiento histórico de vigencia y diccionario semántico OKF/SKOS."
license: "CC0-1.0"
status: active
tags:
  - justicia
  - personas-desaparecidas
  - bolivia
  - ministerio-publico
  - datos-abiertos
dimensions:
  - fechaDesaparecido
  - persona_sexo
  - persona_poblacionVulnerableId
  - activo
skos:
  - "http://www.w3.org/ns/dcat#Dataset"
  - "https://schema.org/Dataset"
  - "https://schema.org/Person"
spatial:
  country: BO
  granularity: country
temporal:
  start: "2022-03-15T04:00:00Z"
  frequency: daily
  timezone: "America/La_Paz"
generated:
  by: "process:extract_personas_desaparecidas"
  at: "2026-11-28T17:35:15Z"
freshness:
  cadence: P1D
sources:
  - id: mp-personas-desaparecidas-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-desaparecidas"
    title: "API Portal Web Ministerio Público — Personas Desaparecidas"
contracts:
  - type: datapackage
    path: "./datapackage.yaml"
policy: allow_all
semantic_fields:
  - field_name: id
    concept_id: "endpoint_personas-desaparecidas:concepts/id_caso.md"
    rdf_type: "https://schema.org/identifier"
    aggregation_behavior: count
  - field_name: fechaDesaparecido
    concept_id: "endpoint_personas-desaparecidas:concepts/fecha_desaparecido.md"
    rdf_type: "https://schema.org/DateTime"
    aggregation_behavior: none
  - field_name: fotografiaMsFileId
    concept_id: "endpoint_personas-desaparecidas:concepts/fotografia_ms_file_id.md"
    rdf_type: "https://schema.org/image"
    aggregation_behavior: none
  - field_name: nombrePersonaContacto
    concept_id: "endpoint_personas-desaparecidas:concepts/persona_contacto.md"
    rdf_type: "https://schema.org/ContactPoint"
    aggregation_behavior: none
  - field_name: persona_nombres
    concept_id: "endpoint_personas-desaparecidas:concepts/identidad_persona.md"
    rdf_type: "https://schema.org/givenName"
    aggregation_behavior: none
  - field_name: persona_primerApellido
    concept_id: "endpoint_personas-desaparecidas:concepts/identidad_persona.md"
    rdf_type: "https://schema.org/familyName"
    aggregation_behavior: none
  - field_name: persona_segundoApellido
    concept_id: "endpoint_personas-desaparecidas:concepts/identidad_persona.md"
    rdf_type: "https://schema.org/familyName"
    aggregation_behavior: none
  - field_name: persona_sexo
    concept_id: "endpoint_personas-desaparecidas:concepts/persona_sexo.md"
    rdf_type: "https://schema.org/gender"
    aggregation_behavior: none
    value_labels:
      - raw_value: "F"
        concept_id: "endpoint_personas-desaparecidas:concepts/sexo_femenino.md"
        pref_label: "Femenino"
        alt_labels: ["Mujer", "Femenina"]
        notation: "F"
        exact_match: ["https://www.wikidata.org/wiki/Q6581072"]
      - raw_value: "M"
        concept_id: "endpoint_personas-desaparecidas:concepts/sexo_masculino.md"
        pref_label: "Masculino"
        alt_labels: ["Hombre", "Varón"]
        notation: "M"
        exact_match: ["https://www.wikidata.org/wiki/Q6581097"]
  - field_name: persona_poblacionVulnerableId
    concept_id: "endpoint_personas-desaparecidas:concepts/poblacion_vulnerable.md"
    rdf_type: "https://schema.org/category"
    aggregation_behavior: none
  - field_name: persona_fotoMsFileId
    concept_id: "endpoint_personas-desaparecidas:concepts/fotografia_ms_file_id.md"
    rdf_type: "https://schema.org/image"
    aggregation_behavior: none
  - field_name: persona_segipFotoMsFileId
    concept_id: "endpoint_personas-desaparecidas:concepts/fotografia_ms_file_id.md"
    rdf_type: "https://schema.org/image"
    aggregation_behavior: none
  - field_name: activo
    concept_id: "endpoint_personas-desaparecidas:concepts/estado_activo.md"
    rdf_type: "https://schema.org/Boolean"
    aggregation_behavior: none
    value_labels:
      - raw_value: "true"
        concept_id: "endpoint_personas-desaparecidas:concepts/estado_activo_vigente.md"
        pref_label: "Vigente en portal"
        notation: "true"
      - raw_value: "false"
        concept_id: "endpoint_personas-desaparecidas:concepts/estado_activo_retirado.md"
        pref_label: "Retirado del portal"
        notation: "false"
  - field_name: primera_vez_visto
    concept_id: "endpoint_personas-desaparecidas:concepts/trazabilidad_temporal.md"
    rdf_type: "http://www.w3.org/ns/prov#generatedAtTime"
    aggregation_behavior: none
  - field_name: ultima_vez_visto
    concept_id: "endpoint_personas-desaparecidas:concepts/trazabilidad_temporal.md"
    rdf_type: "http://www.w3.org/ns/prov#generatedAtTime"
    aggregation_behavior: none
lineage:
  version: "1.0.0"
  updated_at: "2026-11-28T17:35:15Z"
  transformations:
    - step: extract_api
      tool: "scripts/extract_personas_desaparecidas.py"
      hash: "sha256:389000c6c3a0ffb48f39091eddb14288f5891010d2d0d1784bf07d551e19f560"
---

# Personas Desaparecidas — Ministerio Público

## Description & Domain Context

Conjunto de datos tabulares extraído del portal público de personas desaparecidas del Ministerio Público de Bolivia (`https://portales.mp.gob.bo/personas_desaparecidas`) a través de su endpoint JSON (`POST https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-desaparecidas`).[^mp-personas-desaparecidas-api]

Cada fila representa un caso publicado en el portal con su identificador numérico, fecha de desaparición, identidad nominal, sexo, identificadores fotográficos y marca temporal de vigencia histórica en el repositorio.

## Methodology, Scope & Biases

- **Paginación y cobertura:** La API pública entrega bloques de 50 registros por página (`pagination.size = 50`). El extractor recorre todas las páginas y ordena ascendentemente por `id`.
- **Retención histórica (`activo`):** Cuando un `id` previamente observado deja de figurar en la API pública (por aparición o cierre administrativo), el repositorio conserva el registro marcándolo con `activo = false` y congelando su `ultima_vez_visto`.
- **Heterogeneidad en contacto:** El campo `nombrePersonaContacto` combina teléfonos, nombres de familiares y unidades policiales/fiscales sin validación estricta en origen.
- **Catálogo pendiente:** Los códigos numéricos en `persona_poblacionVulnerableId` (valores observados `3` y `4`, alta proporción de nulos) permanecen sin etiquetas textuales asignadas hasta verificar en línea el catálogo oficial del portal.
- **Privacidad y uso responsable:** Aunque los datos provienen de un registro público oficial destinado a la búsqueda ciudadana, contienen nombres completos y teléfonos de contacto; se recomienda aplicar minimización de datos al redistribuir derivados analíticos.

## Data Dictionary & Semantic Anchors

| Columna(s) | Tipo | Concepto Semántico | Descripción |
| :--- | :--- | :--- | :--- |
| `id` | `integer` | [id_caso.md](concepts/id_caso.md) | Identificador único del caso (`primaryKey`). |
| `fechaDesaparecido` | `datetime` | [fecha_desaparecido.md](concepts/fecha_desaparecido.md) | Fecha reportada de desaparición (ISO 8601 UTC). |
| `fotografiaMsFileId`, `persona_fotoMsFileId`, `persona_segipFotoMsFileId` | `string` | [fotografia_ms_file_id.md](concepts/fotografia_ms_file_id.md) | Identificadores de 24 caracteres hexadecimales para fotografías. |
| `nombrePersonaContacto` | `string` | [persona_contacto.md](concepts/persona_contacto.md) | Nombre, unidad o teléfono de contacto ciudadano. |
| `persona_nombres`, `persona_primerApellido`, `persona_segundoApellido` | `string` | [identidad_persona.md](concepts/identidad_persona.md) | Nombres y apellidos de la persona reportada. |
| `persona_sexo` | `string` | [persona_sexo.md](concepts/persona_sexo.md) | Sexo registrado (`F`, `M`). |
| `persona_poblacionVulnerableId` | `integer` | [poblacion_vulnerable.md](concepts/poblacion_vulnerable.md) | Identificador numérico opcional de población vulnerable. |
| `activo` | `boolean` | [estado_activo.md](concepts/estado_activo.md) | Vigencia en la extracción más reciente (`true` / `false`). |
| `primera_vez_visto`, `ultima_vez_visto` | `datetime` | [trazabilidad_temporal.md](concepts/trazabilidad_temporal.md) | Marcas temporales UTC de monitoreo histórico. |

## Operational Interaction & Example Queries

### Consulta SQL con DataMesh SDK

```bash
DATAMESH_CATALOG_DIR=./data datamesh sql 'SELECT persona_sexo, COUNT(*) AS total FROM "endpoint_personas-desaparecidas:personas_desaparecidas_csv" GROUP BY persona_sexo ORDER BY total DESC'
```

### Validación Local

```bash
okf validate --json data/endpoint_personas-desaparecidas
okf audit --json data/endpoint_personas-desaparecidas
frictionless validate data/endpoint_personas-desaparecidas/datapackage.yaml
```

[^mp-personas-desaparecidas-api]: API Portal Web Ministerio Público — Personas Desaparecidas.
