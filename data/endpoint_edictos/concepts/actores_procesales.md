---
type: concept
title: "Actores Procesales del Edicto (solicitante_nombreCompleto, notificador_nombreCompleto)"
description: "Nombres completos del funcionario fiscal o solicitante y del notificador oficial responsables del edicto."
status: active
pref_label: "Actores procesales del edicto"
alt_labels:
  - "solicitante_nombreCompleto"
  - "notificador_nombreCompleto"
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

# Actores Procesales (`solicitante_nombreCompleto`, `notificador_nombreCompleto`)

Par de campos obligatorios (`string`) provenientes de `solicitante.nombreCompleto` y `notificador.nombreCompleto` que identifican a los operadores del Ministerio Público intervinientes en la emisión del edicto.[^mp-edictos-api]

## Campos Cubiertos

| Columna | Origen en API | Descripción |
| :--- | :--- | :--- |
| `solicitante_nombreCompleto` | `solicitante.nombreCompleto` | Fiscal o funcionario que solicita la notificación por edicto. |
| `notificador_nombreCompleto` | `notificador.nombreCompleto` | Oficial de diligencias o notificador asignado al acto procesal. |

[^mp-edictos-api]: API Portal Web Ministerio Público — Edictos.
