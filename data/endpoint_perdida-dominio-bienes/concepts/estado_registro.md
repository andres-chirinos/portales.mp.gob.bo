---
type: concept
title: "Estado del Registro en Origen (estado)"
description: "Indicador booleano emitido por la API del Ministerio Público sobre el estado administrativo del bien en origen."
status: active
pref_label: "Estado del registro en origen"
alt_labels:
  - "estado"
  - "Estado administrativo"
skos:
  - "https://schema.org/Boolean"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-perdida-dominio-bienes-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes"
    title: "API Portal Web Ministerio Público — Pérdida de Dominio de Bienes"
---

# Estado del Registro en Origen (`estado`)

Campo booleano (`boolean`, obligatorio) devuelto directamente por el endpoint oficial para indicar si el registro figura como activo en la base administrativa de origen.[^mp-perdida-dominio-bienes-api]

## Distribución Observada

- En el corte de referencia (`450` registros), el 100 % de las filas presenta `estado = true`.
- No debe confundirse con `activo` (`concepts/estado_activo.md`), columna añadida por el pipeline local para rastrear la permanencia histórica del registro en extracciones sucesivas.

[^mp-perdida-dominio-bienes-api]: API Portal Web Ministerio Público — Pérdida de Dominio de Bienes.
