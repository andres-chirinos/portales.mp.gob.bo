---
type: concept
title: "Código Único de Denuncia del Caso (caso_cud)"
description: "Identificador alfanumérico del caso fiscal o expediente al que pertenece el bien en pérdida de dominio."
status: active
pref_label: "Código Único de Denuncia (CUD)"
alt_labels:
  - "caso_cud"
  - "CUD"
  - "Código único de caso"
skos:
  - "https://schema.org/identifier"
exact_match:
  - "https://schema.org/identifier"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-perdida-dominio-bienes-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes"
    title: "API Portal Web Ministerio Público — Pérdida de Dominio de Bienes"
---

# Código Único de Denuncia del Caso (`caso_cud`)

Identificador textual obligatorio (`string`, proveniente de `caso.cud` en la respuesta JSON) que vincula el bien con el proceso penal o de pérdida de dominio en el Ministerio Público.[^mp-perdida-dominio-bienes-api]

## Formatos Observados

- **CUD numérico estándar de 15 dígitos:** p. ej. `"701102302200152"`.
- **Expedientes legados o especiales:** códigos alfanuméricos institucionales como `"FELCN-SC-X-913/10"`.
- Varios bienes pueden compartir un mismo `caso_cud` (`246` CUD distintos en `450` registros).

[^mp-perdida-dominio-bienes-api]: API Portal Web Ministerio Público — Pérdida de Dominio de Bienes.
