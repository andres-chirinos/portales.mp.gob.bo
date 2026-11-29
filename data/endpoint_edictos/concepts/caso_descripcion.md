---
type: concept
title: "Descripción Libre del Edicto (caso_descripcion)"
description: "Texto libre ingresado por el operador fiscal con el resumen o referencia de la resolución o citación notificada."
status: active
pref_label: "Descripción del edicto"
alt_labels:
  - "caso_descripcion"
  - "Resumen del acto procesal"
skos:
  - "https://schema.org/description"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-edictos-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos"
    title: "API Portal Web Ministerio Público — Edictos"
---

# Descripción del Edicto (`caso_descripcion`)

Campo de texto libre obligatorio (`string`, proveniente de `caso.descripcion`) sin catálogo cerrado ni normalización tipográfica en origen (p. ej. `"RECHAZO"`, `"Resolución de Rechazo"`, `"CITACION POR EDICTO"`).[^mp-edictos-api]

[^mp-edictos-api]: API Portal Web Ministerio Público — Edictos.
