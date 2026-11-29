---
type: concept
title: "Nombre del Sujeto del Edicto (sujeto_nombreCompleto)"
description: "Nombre completo de la persona notificada o citada mediante edicto (opcional en un pequeño porcentaje de registros)."
status: active
pref_label: "Sujeto del edicto"
alt_labels:
  - "sujeto_nombreCompleto"
  - "Persona notificada"
skos:
  - "https://schema.org/Person"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-edictos-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos"
    title: "API Portal Web Ministerio Público — Edictos"
---

# Sujeto del Edicto (`sujeto_nombreCompleto`)

Cadena opcional (`string`, nullable; proveniente de `sujeto.nombreCompleto`) con el nombre completo de la persona destinataria de la notificación por edicto.[^mp-edictos-api]

## Notas de Calidad

- **Capitalización heterogénea:** Combina nombres completamente en mayúsculas y minúsculas.
- **Nulabilidad:** Aunque suele estar presente, se observa `1` registro nulo de `59` en la muestra inicial (`~1.7 %`), por lo que no se marca como obligatorio en el esquema.

[^mp-edictos-api]: API Portal Web Ministerio Público — Edictos.
