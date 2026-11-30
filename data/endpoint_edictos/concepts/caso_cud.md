---
type: concept
title: "Código Único de Denuncia del Caso (caso_cud)"
description: "Identificador del expediente penal en el Ministerio Público al que corresponde la notificación por edicto."
status: active
pref_label: "Código Único de Denuncia (CUD)"
alt_labels:
  - "caso_cud"
  - "CUD"
skos:
  - "https://schema.org/identifier"
exact_match:
  - "https://schema.org/identifier"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-edictos-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos"
    title: "API Portal Web Ministerio Público — Edictos"
---

# Código Único de Denuncia (`caso_cud`)

Identificador textual obligatorio (`string`, proveniente de `caso.cud`) que vincula el edicto con un caso penal específico; un mismo `caso_cud` puede generar múltiples edictos dirigidos a distintos sujetos o etapas procesales.[^mp-edictos-api]

[^mp-edictos-api]: API Portal Web Ministerio Público — Edictos.
