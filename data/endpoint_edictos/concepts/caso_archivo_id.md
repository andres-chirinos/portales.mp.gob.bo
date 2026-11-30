---
type: concept
title: "Identificador del Documento del Edicto (caso_archivoId)"
description: "Identificador hexadecimal de 24 caracteres correspondiente al documento PDF adjunto al edicto en el servicio de archivos."
status: active
pref_label: "Archivo del edicto (ID)"
alt_labels:
  - "caso_archivoId"
  - "Documento PDF del edicto"
skos:
  - "https://schema.org/DigitalDocument"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-edictos-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos"
    title: "API Portal Web Ministerio Público — Edictos"
---

# Identificador del Documento (`caso_archivoId`)

Cadena hexadecimal obligatoria de 24 caracteres (`^[0-9a-fA-F]{24}$`, proveniente de `caso.archivoId`) que referencia el documento digital asociado a la notificación por edicto.[^mp-edictos-api]

[^mp-edictos-api]: API Portal Web Ministerio Público — Edictos.
