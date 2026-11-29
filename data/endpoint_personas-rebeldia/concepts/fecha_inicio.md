---
type: concept
title: "Fecha de Inicio de Rebeldía o Proceso (fechaInicio)"
description: "Marca temporal ISO 8601 UTC registrada como fecha de inicio en el expediente de rebeldía."
status: active
pref_label: "Fecha de inicio"
alt_labels:
  - "fechaInicio"
  - "Fecha de inicio del proceso"
skos:
  - "https://schema.org/startDate"
exact_match:
  - "https://schema.org/startDate"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-personas-rebeldia-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia"
    title: "API Portal Web Ministerio Público — Personas en Rebeldía"
---

# Fecha de Inicio (`fechaInicio`)

Marca temporal obligatoria (`datetime`, formato ISO 8601 UTC con sufijo `Z`) asociada al inicio del registro o declaratoria de rebeldía.[^mp-personas-rebeldia-api]

## Calidad y Anomalías Observadas

- **Rango observado:** Desde `1988-07-19T04:00:00.000Z` hasta `2029-03-17T04:00:00.000Z`.
- **Fechas futuras en origen:** Existen registros con años futuros (como `2029-03-17`), reflejo de errores de digitación en los sistemas judiciales de origen que el pipeline conserva sin alteración.

[^mp-personas-rebeldia-api]: API Portal Web Ministerio Público — Personas en Rebeldía.
