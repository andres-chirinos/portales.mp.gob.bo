---
type: concept
title: "Fecha de Creación del Registro (creadoEn)"
description: "Marca temporal ISO 8601 UTC que registra la fecha y hora de creación del bien en el sistema del Ministerio Público."
status: active
pref_label: "Fecha de creación"
alt_labels:
  - "creadoEn"
  - "Fecha de registro"
skos:
  - "https://schema.org/dateCreated"
exact_match:
  - "https://schema.org/dateCreated"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-perdida-dominio-bienes-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes"
    title: "API Portal Web Ministerio Público — Pérdida de Dominio de Bienes"
---

# Fecha de Creación del Registro (`creadoEn`)

Marca temporal obligatoria (`datetime`, ISO 8601 UTC con sufijo `Z`) que indica cuándo fue creado el registro del bien en la plataforma del Ministerio Público.[^mp-perdida-dominio-bienes-api]

## Rango Observado

- Los registros históricos observados abarcan desde diciembre de 2020 (`2020-12-29T15:42:20.000Z`) hasta febrero de 2026 (`2026-02-06T15:07:48.151Z`).

[^mp-perdida-dominio-bienes-api]: API Portal Web Ministerio Público — Pérdida de Dominio de Bienes.
