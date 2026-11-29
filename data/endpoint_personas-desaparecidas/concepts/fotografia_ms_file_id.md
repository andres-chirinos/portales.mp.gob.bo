---
type: concept
title: "Identificadores de Fotografía (fotografiaMsFileId, persona_fotoMsFileId, persona_segipFotoMsFileId)"
description: "Identificadores hexadecimales de 24 caracteres correspondientes a archivos fotográficos en el servicio de archivos del Ministerio Público."
status: active
pref_label: "Identificadores de fotografía"
alt_labels:
  - "fotografiaMsFileId"
  - "persona_fotoMsFileId"
  - "persona_segipFotoMsFileId"
skos:
  - "https://schema.org/image"
generated:
  by: "agent:okf-docs"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-personas-desaparecidas-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-desaparecidas"
    title: "API Portal Web Ministerio Público — Personas Desaparecidas"
---

# Identificadores de Fotografía (`fotografiaMsFileId`, `persona_fotoMsFileId`, `persona_segipFotoMsFileId`)

Agrupa los tres identificadores de objetos binarios (cadenas hexadecimales de 24 caracteres compatibles con ObjectId) asociados a las fotografías del caso.[^mp-personas-desaparecidas-api]

## Campos Cubiertos

| Columna | Origen en API | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `fotografiaMsFileId` | `fotografiaMsFileId` | No nulo | Fotografía principal del afiche/reporte de desaparición. |
| `persona_fotoMsFileId` | `persona.fotoMsFileId` | Nullable | Fotografía de perfil registrada en el módulo de persona. |
| `persona_segipFotoMsFileId` | `persona.segipFotoMsFileId` | Nullable | Fotografía procedente de interoperabilidad SEGIP (frecuentemente coincide con `persona_fotoMsFileId`, aunque puede diferir). |

> [!NOTE]
> La URL base de descarga directa para estos identificadores en el portal `personas_desaparecidas` está sujeta a verificación en línea desde un entorno sin bloqueo de red.

[^mp-personas-desaparecidas-api]: API Portal Web Ministerio Público — Personas Desaparecidas.
