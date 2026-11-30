---
type: concept
title: "Identificador Único del Bien (id)"
description: "Clave primaria entera asignada por el sistema del Ministerio Público a cada bien sujeto a proceso de pérdida de dominio."
status: active
pref_label: "Identificador único del bien"
alt_labels:
  - "id"
  - "ID del bien"
skos:
  - "https://schema.org/identifier"
exact_match:
  - "https://schema.org/identifier"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-perdida-dominio-bienes-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes"
    title: "API Portal Web Ministerio Público — Pérdida de Dominio de Bienes"
---

# Identificador Único del Bien (`id`)

Entero positivo no nulo y único que identifica cada registro de bien publicado en el endpoint `perdida-dominio-bienes`.[^mp-perdida-dominio-bienes-api]

## Notas de Calidad y Dominio

- **Tipo y restricciones:** `integer`, obligatorio (`required: true`), clave primaria (`primaryKey: id`) y único (`unique: true`).
- **Huecos en la secuencia:** La serie presenta saltos numéricos (por ejemplo, valores observados entre `8467` y `25257`) debido a registros internos no publicados o dados de baja en el portal público.

[^mp-perdida-dominio-bienes-api]: API Portal Web Ministerio Público — Pérdida de Dominio de Bienes.
