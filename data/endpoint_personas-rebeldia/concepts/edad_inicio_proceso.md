---
type: concept
title: "Edad al Inicio del Proceso (edadHastaInicioProceso)"
description: "Edad entera en años cumplidos hasta el inicio del proceso registrada para la persona declarada en rebeldía."
status: active
pref_label: "Edad al inicio del proceso"
alt_labels:
  - "edadHastaInicioProceso"
  - "Edad procesal"
skos:
  - "https://schema.org/QuantitativeValue"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-personas-rebeldia-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia"
    title: "API Portal Web Ministerio Público — Personas en Rebeldía"
---

# Edad al Inicio del Proceso (`edadHastaInicioProceso`)

Valor entero obligatorio (`integer`) calculado o registrado en origen como la edad de la persona hasta la fecha de inicio del proceso.[^mp-personas-rebeldia-api]

## Distribución y Valores Atípicos

- **Rango habitual:** Mínimo `18` años, mediana `35` años.
- **Outlier documentado (`826`):** Se registra un caso atípico con `edadHastaInicioProceso = 826` producto de una inconsistencia en la fecha de nacimiento o fecha de inicio en el sistema de origen (coherente con fechas de inicio anómalas). No se ha aplicado recorte automático para preservar fidelidad con la API; se recomienda filtrar `edadHastaInicioProceso <= 120` en análisis demográficos.

[^mp-personas-rebeldia-api]: API Portal Web Ministerio Público — Personas en Rebeldía.
