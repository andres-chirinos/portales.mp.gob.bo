---
type: concept
title: "Hash Subrogado de Registro (row_hash)"
description: "Identificador determinístico SHA-256 calculado sobre los campos canónicos de origen ante la ausencia de clave primaria id en la API."
status: active
pref_label: "Hash subrogado de registro"
alt_labels:
  - "row_hash"
  - "Clave primaria subrogada"
skos:
  - "https://schema.org/identifier"
exact_match:
  - "https://schema.org/identifier"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: etl-mp-endpoints
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia"
    title: "Pipeline de extracción y deduplicación para Personas en Rebeldía"
---

# Hash Subrogado de Registro (`row_hash`)

Clave primaria subrogada (`string`, hexadecimal, obligatoria y única) generada por el pipeline de extracción mediante un digest SHA-256 determinístico sobre los campos de contenido de origen (`fechaInicio`, `archivoMsFileId`, `casoCud`, `personaNombres`, `personaPrimerApellido`, `personaSegundoApellido`, `personaCi`, `personaSegipFotoMsFileId`, `edadHastaInicioProceso`), excluyendo las marcas temporales de trazabilidad.[^etl-mp-endpoints]

## Justificación Metodológica

- **Ausencia de `id` en la API:** El endpoint `personas-rebeldia` no expone un campo `id` numérico y devuelve filas repetidas dentro de una misma sesión de paginación (`260` duplicados exactos en las primeras 295 páginas).
- **Deduplicación estable:** El cálculo de `row_hash` permite deduplicar registros idénticos y sostener el seguimiento histórico (`activo`, `primera_vez_visto`, `ultima_vez_visto`) sin ambigüedad.

[^etl-mp-endpoints]: Pipeline de extracción y deduplicación para Personas en Rebeldía.
