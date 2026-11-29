---
type: concept
title: "Fecha de Creación del Edicto (creadoEn)"
description: "Marca temporal ISO 8601 UTC de emisión o publicación del edicto, utilizada también como clave de partición mensual YYYY-MM."
status: active
pref_label: "Fecha de creación del edicto"
alt_labels:
  - "creadoEn"
  - "Fecha de publicación"
skos:
  - "https://schema.org/dateCreated"
exact_match:
  - "https://schema.org/dateCreated"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-edictos-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos"
    title: "API Portal Web Ministerio Público — Edictos"
---

# Fecha de Creación del Edicto (`creadoEn`)

Marca temporal obligatoria (`datetime`, ISO 8601 UTC con sufijo `Z`) que registra el instante de creación del edicto en el portal del Ministerio Público.[^mp-edictos-api]

## Uso en Particionamiento

- El prefijo `YYYY-MM` de `creadoEn` determina la partición mensual de almacenamiento (`edictos_YYYY-MM.csv`, por ejemplo `edictos_2026-03.csv`), permitiendo mantener cada archivo dentro de los límites operativos de Git.

[^mp-edictos-api]: API Portal Web Ministerio Público — Edictos.
