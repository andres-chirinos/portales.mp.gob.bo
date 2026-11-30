---
type: concept
title: "Ubicación Geográfica del Edicto (ubicacion_id, ubicacion_pais, ubicacion_municipio, ubicacion_codigoMunicipio)"
description: "Atributos espaciales que identifican la jurisdicción territorial del edicto: país, identificador interno, municipio y código INE."
status: active
pref_label: "Ubicación geográfica del edicto"
alt_labels:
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
  - id: mp-edictos-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos"
    title: "API Portal Web Ministerio Público — Edictos"
---

# Ubicación Geográfica (`ubicacion_id`, `ubicacion_pais`, `ubicacion_municipio`, `ubicacion_codigoMunicipio`)

Grupo de columnas geográficas obligatorias provenientes del subobjeto `ubicacion` del endpoint `edictos`.[^mp-edictos-api]

## Campos Cubiertos

| Columna | Tipo | Descripción |
| :--- | :--- | :--- |
| `ubicacion_id` | `integer` | Identificador interno de la sede o asiento territorial en la API. |
| `ubicacion_pais` | `string` | País de emisión (`"BOLIVIA"` en el 100 % de la muestra). |
| `ubicacion_municipio` | `string` | Nombre del municipio de asiento fiscal (p. ej. `SUCRE`, `ORURO`, `NUESTRA SEÑORA DE LA PAZ`, `EL ALTO`, `SANTA CRUZ DE LA SIERRA`). |
| `ubicacion_codigoMunicipio` | `string` | Código geográfico municipal de 6 dígitos (p. ej. `"010101"`, `"040101"`, `"020101"`). |

[^mp-edictos-api]: API Portal Web Ministerio Público — Edictos.
