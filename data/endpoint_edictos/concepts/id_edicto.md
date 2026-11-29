---
type: concept
title: "Identificador Único del Edicto (id)"
description: "Clave primaria entera asignada por el sistema del Ministerio Público a cada edicto judicial o fiscal publicado."
status: active
pref_label: "Identificador único del edicto"
alt_labels:
  - "id"
  - "ID del edicto"
skos:
  - "https://schema.org/identifier"
exact_match:
  - "https://schema.org/identifier"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-edictos-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos"
    title: "API Portal Web Ministerio Público — Edictos"
---

# Identificador Único del Edicto (`id`)

Entero positivo no nulo y único que identifica cada notificación por edicto publicada en el endpoint `edictos`.[^mp-edictos-api]

## Notas de Escala y Calidad

- **Tipo y restricciones:** `integer`, obligatorio (`required: true`), clave primaria (`primaryKey: id`) y único (`unique: true`).
- **Escala del registro:** La secuencia supera los `608,212` registros históricos acumulados (`585,700+` activos/listados en la paginación de la API).

[^mp-edictos-api]: API Portal Web Ministerio Público — Edictos.
