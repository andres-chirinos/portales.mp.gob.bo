---
type: concept
title: "Fecha de Desaparición (fechaDesaparecido)"
description: "Marca temporal ISO 8601 UTC que registra la fecha reportada de desaparición de la persona."
status: active
pref_label: "Fecha de desaparición"
alt_labels:
  - "fechaDesaparecido"
  - "Fecha del hecho"
skos:
  - "https://schema.org/DateTime"
exact_match:
  - "https://schema.org/DateTime"
generated:
  by: "agent:okf-docs"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-personas-desaparecidas-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-desaparecidas"
    title: "API Portal Web Ministerio Público — Personas Desaparecidas"
---

# Fecha de Desaparición (`fechaDesaparecido`)

Marca temporal en formato ISO 8601 UTC (`YYYY-MM-DDTHH:MM:SS.sssZ`, usualmente `T04:00:00.000Z` equivalente a medianoche en zona horaria `America/La_Paz`, `UTC-4`) correspondiente al reporte de desaparición.[^mp-personas-desaparecidas-api]

## Especificación Técnica

- **Tipo:** `datetime` (obligatorio).
- **Zona horaria de origen:** El horario `04:00:00.000Z` refleja fechas calendario bolivianas convertidas a UTC (`UTC-4`).

[^mp-personas-desaparecidas-api]: API Portal Web Ministerio Público — Personas Desaparecidas.
