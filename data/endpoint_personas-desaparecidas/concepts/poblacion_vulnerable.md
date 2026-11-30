---
type: concept
title: "Identificador de Población Vulnerable (persona_poblacionVulnerableId)"
description: "Código entero opcional de clasificación en grupos de población vulnerable; etiquetas oficiales pendientes de verificación en vivo."
status: active
pref_label: "Población vulnerable (ID)"
alt_labels:
  - "persona_poblacionVulnerableId"
  - "Población vulnerable"
skos:
  - "https://schema.org/category"
generated:
  by: "agent:okf-docs"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-personas-desaparecidas-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-desaparecidas"
    title: "API Portal Web Ministerio Público — Personas Desaparecidas"
---

# Identificador de Población Vulnerable (`persona_poblacionVulnerableId`)

Campo entero nullable (`persona.poblacionVulnerableId` en la respuesta JSON de la API) que asocia el caso con una categoría institucional de población vulnerable.[^mp-personas-desaparecidas-api]

## Estado de Documentación y Valores Observados

- **Nulabilidad:** Altamente disperso (528 de 573 registros presentan valor `null`).
- **Códigos numéricos observados:** `3` (3 filas), `4` (28 filas), `6` (11 filas) y `7` (3 filas).
- **Catálogo oficial pendiente:** Las etiquetas textuales correspondientes a cada identificador numérico en el portal del Ministerio Público no han sido verificadas contra el endpoint de catálogos en línea; por rigor documental, **no se asignan etiquetas inferidas** hasta confirmar el diccionario oficial desde un entorno con acceso de red al portal.

[^mp-personas-desaparecidas-api]: API Portal Web Ministerio Público — Personas Desaparecidas.
