---
type: concept
title: "Código Único de Denuncia del Caso (casoCud)"
description: "Identificador alfanumérico del proceso penal en el que se emitió la declaratoria de rebeldía."
status: active
pref_label: "Código Único de Denuncia (CUD)"
alt_labels:
  - "casoCud"
  - "CUD"
skos:
  - "https://schema.org/identifier"
exact_match:
  - "https://schema.org/identifier"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-personas-rebeldia-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia"
    title: "API Portal Web Ministerio Público — Personas en Rebeldía"
---

# Código Único de Denuncia (`casoCud`)

Identificador textual obligatorio (`string`, proveniente de `caso.cud`) que asocia la declaratoria de rebeldía con un expediente fiscal o judicial específico.[^mp-personas-rebeldia-api]

## Formatos Observados

- Combina códigos CUD numéricos de 15 dígitos (p. ej. `"209102172300066"`) con nomenclaturas históricas regionales (p. ej. `"EAL1100872"`, `"FIS-SCZ1710923"`).

[^mp-personas-rebeldia-api]: API Portal Web Ministerio Público — Personas en Rebeldía.
