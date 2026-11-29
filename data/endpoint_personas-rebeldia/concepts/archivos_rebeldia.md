---
type: concept
title: "Identificadores de Archivo y Fotografía (archivoMsFileId, personaSegipFotoMsFileId)"
description: "Identificadores hexadecimales de 24 caracteres correspondientes al edicto o resolución de rebeldía y a la fotografía SEGIP de la persona."
status: active
pref_label: "Archivos y fotografía de rebeldía"
alt_labels:
  - "archivoMsFileId"
  - "personaSegipFotoMsFileId"
skos:
  - "https://schema.org/DigitalDocument"
  - "https://schema.org/image"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-personas-rebeldia-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia"
    title: "API Portal Web Ministerio Público — Personas en Rebeldía"
---

# Archivos y Fotografía (`archivoMsFileId`, `personaSegipFotoMsFileId`)

Par de identificadores hexadecimales opcionales de 24 caracteres (`^[0-9a-fA-F]{24}$`) emitidos por el servicio documental del Ministerio Público.[^mp-personas-rebeldia-api]

## Campos Cubiertos

| Columna | Tipo | Nulabilidad Observada | Descripción |
| :--- | :--- | :--- | :--- |
| `archivoMsFileId` | `string` (nullable) | ~54.9 % nulo | Identificador del documento PDF o resolución de declaratoria de rebeldía. |
| `personaSegipFotoMsFileId` | `string` (nullable) | ~11.5 % nulo | Identificador de la fotografía proveniente de interoperabilidad SEGIP. |

[^mp-personas-rebeldia-api]: API Portal Web Ministerio Público — Personas en Rebeldía.
