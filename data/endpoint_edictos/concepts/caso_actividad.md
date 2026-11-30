---
type: concept
title: "Tipo de Actividad o Actuación Procesal (caso_actividad)"
description: "Clasificación procesal de la resolución, citación o requerimiento notificado mediante edicto (Art. 304 CPP, sobreseimientos, citaciones, etc.)."
status: active
pref_label: "Actividad procesal del caso"
alt_labels:
  - "caso_actividad"
  - "Actuación procesal"
skos:
  - "https://schema.org/category"
exact_match:
  - "https://schema.org/category"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-edictos-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos"
    title: "API Portal Web Ministerio Público — Edictos"
---

# Actividad Procesal del Caso (`caso_actividad`)

Variable categórica obligatoria (`string`, proveniente de `caso.actividad`) que tipifica el acto procesal notificado por edicto conforme al Código de Procedimiento Penal boliviano.[^mp-edictos-api]

## Categorías Principales y Valores Semánticos

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Frecuencia (muestra n=59) |
| :--- | :--- | :--- | :--- |
| `Resolución Fiscal Rechazo 304 inc 3` | **Rechazo fiscal (Art. 304 inc. 3 CPP)** | [actividad_rechazo_304_3.md](actividad_rechazo_304_3.md) | 28 |
| `Citación` | **Citación procesal** | [actividad_citacion.md](actividad_citacion.md) | 6 |
| `Resolución Fiscal Rechazo 304 inc 4` | **Rechazo fiscal (Art. 304 inc. 4 CPP)** | [actividad_rechazo_304_4.md](actividad_rechazo_304_4.md) | 5 |
| `Objeción a Rechazo` | **Objeción a resolución de rechazo** | [actividad_objecion_rechazo.md](actividad_objecion_rechazo.md) | 4 |
| `Resolución de Sobreseimiento` | **Resolución de sobreseimiento** | [actividad_sobreseimiento.md](actividad_sobreseimiento.md) | 4 |
| `Resolución Fiscal Rechazo 304 inc 2` | **Rechazo fiscal (Art. 304 inc. 2 CPP)** | [actividad_rechazo_304_2.md](actividad_rechazo_304_2.md) | 3 |
| `Notificación por Edicto` | **Notificación genérica por edicto** | [actividad_notificacion_edicto.md](actividad_notificacion_edicto.md) | 1 |

> [!NOTE]
> En la muestra inicial también se observaron variantes minoritarias como `Resolución Revocatoria de Sobreseimiento` (3), `Resolución de Confirmación del Rechazo` (2), `Resolución de Ratificatoria de Sobreseimiento` (1), `Solicitud Notificación por Edicto` (1) e `Invitación a Conciliación` (1).

[^mp-edictos-api]: API Portal Web Ministerio Público — Edictos.
