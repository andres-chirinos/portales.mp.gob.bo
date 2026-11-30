---
type: concept
title: "Observación del Bien (observacion)"
description: "Texto libre opcional con notas administrativas o de custodia sobre el bien (por ejemplo, entrega a DIRCABI)."
status: active
pref_label: "Observación del bien"
alt_labels:
  - "observacion"
  - "Notas de custodia"
skos:
  - "https://schema.org/description"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-perdida-dominio-bienes-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes"
    title: "API Portal Web Ministerio Público — Pérdida de Dominio de Bienes"
---

# Observación del Bien (`observacion`)

Campo de texto libre opcional (`string`, nullable) utilizado para anotar la situación de custodia, entrega institucional (por ejemplo, `"ENTREGADO A DIRCABI"`) o aclaraciones adicionales del bien.[^mp-perdida-dominio-bienes-api]

## Nulabilidad

- En el corte inicial (`450` registros), el 80.9 % de las filas (`364/450`) presenta valor nulo en este campo.

[^mp-perdida-dominio-bienes-api]: API Portal Web Ministerio Público — Pérdida de Dominio de Bienes.
