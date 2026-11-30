---
type: concept
title: "Persona o Institución de Contacto (nombrePersonaContacto)"
description: "Texto libre que registra el nombre de la persona, unidad policial/fiscal o número telefónico de contacto para recibir información."
status: active
pref_label: "Persona de contacto"
alt_labels:
  - "nombrePersonaContacto"
  - "Contacto"
skos:
  - "https://schema.org/ContactPoint"
generated:
  by: "agent:okf-docs"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-personas-desaparecidas-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-desaparecidas"
    title: "API Portal Web Ministerio Público — Personas Desaparecidas"
---

# Persona o Institución de Contacto (`nombrePersonaContacto`)

Campo de texto libre (`string`, no nulo) publicado por el portal oficial para canalizar reportes ciudadanos sobre el paradero de la persona.[^mp-personas-desaparecidas-api]

## Heterogeneidad Observada

El campo mezcla distintos tipos de información sin normalización previa en origen:

- **Números telefónicos:** celulares nacionales o extranjeros (ej. `"63134154"`, `"+51925119499"`).
- **Personas naturales:** nombres de familiares o denunciantes.
- **Unidades institucionales:** referencias genéricas o abreviadas como `"FISCAL"`, `"SGTO. HUANCA"` o `"felcc"`.

> [!WARNING]
> Al contener números telefónicos y nombres de familiares publicados en el portal oficial, todo análisis secundario debe aplicar criterios de minimización y privacidad antes de redistribuir subconjuntos derivados.

[^mp-personas-desaparecidas-api]: API Portal Web Ministerio Público — Personas Desaparecidas.
