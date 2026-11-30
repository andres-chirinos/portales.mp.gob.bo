---
type: concept
title: "Cédula de Identidad Enmascarada (personaCi)"
description: "Número de cédula de identidad parcialmente enmascarado con asteriscos en origen por el Ministerio Público."
status: active
pref_label: "Cédula de identidad enmascarada"
alt_labels:
  - "personaCi"
  - "CI"
skos:
  - "https://schema.org/identifier"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-personas-rebeldia-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia"
    title: "API Portal Web Ministerio Público — Personas en Rebeldía"
---

# Cédula de Identidad Enmascarada (`personaCi`)

Cadena obligatoria (`string`) publicada por la API con los primeros cuatro dígitos enmascarados mediante asteriscos (p. ej. `"****849"`, `"****2684"`), conservando únicamente la terminación numérica y eventual complemento.[^mp-personas-rebeldia-api]

## Privacidad y Limitaciones Analíticas

- **No apta para enlace determinístico único:** Debido al enmascaramiento parcial (`4,089` valores distintos en `14,302` filas), no debe usarse aisladamente como clave de cruce sin desambiguar por nombre y expediente.

[^mp-personas-rebeldia-api]: API Portal Web Ministerio Público — Personas en Rebeldía.
