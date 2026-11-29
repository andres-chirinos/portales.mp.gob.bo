---
type: concept
title: "Identidad Nominal de la Persona (persona_nombres, persona_primerApellido, persona_segundoApellido)"
description: "Atributos nominales de identificación de la persona desaparecida: nombres y apellidos."
status: active
pref_label: "Identidad nominal de la persona"
alt_labels:
  - "persona_nombres"
  - "persona_primerApellido"
  - "persona_segundoApellido"
skos:
  - "https://schema.org/Person"
  - "https://schema.org/name"
generated:
  by: "agent:okf-docs"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-personas-desaparecidas-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-desaparecidas"
    title: "API Portal Web Ministerio Público — Personas Desaparecidas"
---

# Identidad Nominal (`persona_nombres`, `persona_primerApellido`, `persona_segundoApellido`)

Conjunto de tres campos de texto provenientes del subobjeto `persona` del endpoint oficial del Ministerio Público.[^mp-personas-desaparecidas-api]

## Campos Cubiertos

| Columna | Origen en API | Nulabilidad | Notas de Calidad |
| :--- | :--- | :--- | :--- |
| `persona_nombres` | `persona.nombres` | No nulo | Texto en capitalización mixta (mayúsculas y minúsculas). |
| `persona_primerApellido` | `persona.primerApellido` | Nullable | Puede estar vacío o nulo en registros en vivo (8 de 573 filas); texto en capitalización mixta. |
| `persona_segundoApellido` | `persona.segundoApellido` | Nullable | Puede estar vacío o nulo según registro civil; capitalización mixta. |

[^mp-personas-desaparecidas-api]: API Portal Web Ministerio Público — Personas Desaparecidas.
