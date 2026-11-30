---
type: concept
title: "Nombre o Descripción Breve del Bien (nombre)"
description: "Denominación textual del bien incautado o sujeto a acción de pérdida de dominio."
status: active
pref_label: "Nombre del bien"
alt_labels:
  - "nombre"
  - "Denominación del bien"
skos:
  - "https://schema.org/name"
exact_match:
  - "https://schema.org/name"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-perdida-dominio-bienes-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes"
    title: "API Portal Web Ministerio Público — Pérdida de Dominio de Bienes"
---

# Nombre o Descripción Breve del Bien (`nombre`)

Campo de texto obligatorio (`string`) que describe de manera resumida el bien publicado en el portal (por ejemplo, `"Inmueble"`, `"Vagoneta"`, placas, montos o descripciones abreviadas).[^mp-perdida-dominio-bienes-api]

## Notas de Calidad

- **Heterogeneidad tipográfica:** Combina mayúsculas, minúsculas y marcadores genéricos como `"-"` cuando no se registró una denominación específica en origen.

[^mp-perdida-dominio-bienes-api]: API Portal Web Ministerio Público — Pérdida de Dominio de Bienes.
