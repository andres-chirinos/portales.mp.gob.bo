---
type: concept
title: "Ubicación Geográfica del Bien (municipioId, ubicacion_id, ubicacion_pais, ubicacion_municipio, ubicacion_codigoMunicipio)"
description: "Atributos espaciales opcionales que identifican el país, identificador interno, municipio y código INE municipal del bien."
status: active
pref_label: "Ubicación geográfica del bien"
alt_labels:
  - "municipioId"
  - "ubicacion_id"
  - "ubicacion_pais"
  - "ubicacion_municipio"
  - "ubicacion_codigoMunicipio"
skos:
  - "https://schema.org/Place"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-perdida-dominio-bienes-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes"
    title: "API Portal Web Ministerio Público — Pérdida de Dominio de Bienes"
---

# Ubicación Geográfica (`municipioId`, `ubicacion_id`, `ubicacion_pais`, `ubicacion_municipio`, `ubicacion_codigoMunicipio`)

Grupo de columnas geográficas opcionales (`97.1 %` nulas en el corte inicial de `450` registros) provenientes de `municipioId` y del subobjeto anidado `ubicacion`.[^mp-perdida-dominio-bienes-api]

## Campos Cubiertos

| Columna | Tipo | Descripción |
| :--- | :--- | :--- |
| `municipioId` | `integer` | Identificador entero de municipio en raíz (coincide con `ubicacion_id` en los 13 registros poblados). |
| `ubicacion_id` | `integer` | Identificador interno del nodo de ubicación en la API. |
| `ubicacion_pais` | `string` | País reportado (`"BOLIVIA"` en todos los registros no nulos). |
| `ubicacion_municipio` | `string` | Nombre del municipio (`TARIJA`, `SACABA`, `SANTA CRUZ DE LA SIERRA`, `GUAYARAMERIN`, `POTOSI`, `RIBERALTA`). |
| `ubicacion_codigoMunicipio` | `string` | Código geográfico municipal de 6 dígitos (ej. `"060101"`, `"031001"`, `"070101"`). |

[^mp-perdida-dominio-bienes-api]: API Portal Web Ministerio Público — Pérdida de Dominio de Bienes.
