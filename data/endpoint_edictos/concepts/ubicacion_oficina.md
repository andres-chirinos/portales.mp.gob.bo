---
type: concept
title: "Oficina o Asiento Fiscal (ubicacion_oficina)"
description: "Denominación del edificio, fiscalía departamental o asiento fiscal donde tramita el edicto."
status: active
pref_label: "Oficina o asiento fiscal"
alt_labels:
  - "ubicacion_oficina"
  - "Sede fiscal"
skos:
  - "https://schema.org/GovernmentOrganization"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-edictos-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos"
    title: "API Portal Web Ministerio Público — Edictos"
---

# Oficina o Asiento Fiscal (`ubicacion_oficina`)

Cadena obligatoria (`string`, proveniente de `ubicacion.oficina`) que identifica el edificio o asiento fiscal de emisión (p. ej. `"EDIFICIO FISCALIA CHUQUISACA"`, `"EDIFICIO NUEVO FISCALIA ORURO"`, `"EDIFICIO EL ALTO"`).[^mp-edictos-api]

[^mp-edictos-api]: API Portal Web Ministerio Público — Edictos.
