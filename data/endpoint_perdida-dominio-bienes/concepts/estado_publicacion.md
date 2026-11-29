---
type: concept
title: "Estado de Publicación en Portal (publicado)"
description: "Indicador booleano emitido por la API que señala si el bien está marcado como publicado en el portal web."
status: active
pref_label: "Estado de publicación"
alt_labels:
  - "publicado"
  - "Publicado en portal"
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

# Estado de Publicación en Portal (`publicado`)

Campo booleano (`boolean`, obligatorio) devuelto por la API pública del Ministerio Público para controlar la visibilidad del bien en el portal.[^mp-perdida-dominio-bienes-api]

## Distribución Observada

- Al tratarse de un endpoint público ya filtrado, el 100 % de los registros devueltos presenta `publicado = true`.

[^mp-perdida-dominio-bienes-api]: API Portal Web Ministerio Público — Pérdida de Dominio de Bienes.
