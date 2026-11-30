---
type: concept
title: "Identificador de Institución Emisora (caso_institucionId)"
description: "Código entero de la institución emisora del caso en el ecosistema interoperable (1 = Ministerio Público)."
status: active
pref_label: "Institución emisora (ID)"
alt_labels:
  - "caso_institucionId"
  - "ID de institución"
skos:
  - "https://schema.org/identifier"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-edictos-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos"
    title: "API Portal Web Ministerio Público — Edictos"
---

# Identificador de Institución (`caso_institucionId`)

Entero obligatorio (`integer`, proveniente de `caso.institucionId`) que identifica a la entidad emisora; en la muestra inicial el 100 % de los registros presenta el valor `1` (Ministerio Público).[^mp-edictos-api]

[^mp-edictos-api]: API Portal Web Ministerio Público — Edictos.
