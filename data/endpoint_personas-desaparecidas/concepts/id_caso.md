---
type: concept
title: "Identificador Único del Caso (id)"
description: "Clave primaria entera asignada por el sistema del Ministerio Público a cada registro de persona desaparecida."
status: active
pref_label: "Identificador único del caso"
alt_labels:
  - "id"
  - "ID de registro"
skos:
  - "https://schema.org/identifier"
exact_match:
  - "https://schema.org/identifier"
generated:
  by: "agent:okf-docs"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-personas-desaparecidas-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-desaparecidas"
    title: "API Portal Web Ministerio Público — Personas Desaparecidas"
---

# Identificador Único del Caso (`id`)

Entero positivo no nulo y único que identifica cada ficha pública en el endpoint `personas-desaparecidas`.[^mp-personas-desaparecidas-api]

## Notas de Calidad y Dominio

- **Tipo y restricciones:** `integer`, obligatorio (`required: true`), clave primaria (`primaryKey: id`) y único (`unique: true`).
- **Huecos en la secuencia:** La serie presenta saltos numéricos (por ejemplo, en los primeros 50 registros históricos se observan `id` del `1` al `67` con saltos) debido a registros no publicados o retirados del listado público.

[^mp-personas-desaparecidas-api]: API Portal Web Ministerio Público — Personas Desaparecidas.
