---
type: concept
title: "Archivos Adjuntos del Bien (archivos)"
description: "Arreglo JSON (serializado como texto en CSV) con metadatos e identificadores de documentos o fotografías adjuntas del bien."
status: active
pref_label: "Archivos adjuntos del bien"
alt_labels:
  - "archivos"
  - "Evidencia documental del bien"
skos:
  - "https://schema.org/associatedMedia"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-perdida-dominio-bienes-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes"
    title: "API Portal Web Ministerio Público — Pérdida de Dominio de Bienes"
---

# Archivos Adjuntos del Bien (`archivos`)

Arreglo de objetos `{documentoMsFileId, extension, id, nombre}` devuelto por el endpoint y serializado como JSON compacto en la distribución CSV (`[]` cuando no hay adjuntos).[^mp-perdida-dominio-bienes-api]

## Cobertura Observada

- **Dispersión:** En `441` de `450` registros (`98.0 %`) el arreglo está vacío (`[]`); únicamente `9` registros presentan archivos adjuntos (extensiones `jpg` y `jpeg`).

[^mp-perdida-dominio-bienes-api]: API Portal Web Ministerio Público — Pérdida de Dominio de Bienes.
