---
type: concept
title: "Identidad Nominal de la Persona (personaNombres, personaPrimerApellido, personaSegundoApellido)"
description: "Nombres propios y apellidos de la persona declarada en rebeldía."
status: active
pref_label: "Identidad nominal de la persona"
alt_labels:
  - "personaNombres"
  - "personaPrimerApellido"
  - "personaSegundoApellido"
skos:
  - "https://schema.org/Person"
  - "https://schema.org/name"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-personas-rebeldia-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia"
    title: "API Portal Web Ministerio Público — Personas en Rebeldía"
---

# Identidad Nominal (`personaNombres`, `personaPrimerApellido`, `personaSegundoApellido`)

Atributos nominales provenientes del subobjeto `persona` en el endpoint público de personas declaradas en rebeldía.[^mp-personas-rebeldia-api]

## Campos Cubiertos

| Columna | Tipo | Nulabilidad | Notas |
| :--- | :--- | :--- | :--- |
| `personaNombres` | `string` | Obligatorio | Nombres propios registrados (predominantemente en mayúsculas). |
| `personaPrimerApellido` | `string` | Nullable (~3.7 % vacío/nulo) | Primer apellido; algunos registros de origen omiten este campo. |
| `personaSegundoApellido` | `string` | Nullable (~0.5 % vacío/nulo) | Segundo apellido opcional. |

[^mp-personas-rebeldia-api]: API Portal Web Ministerio Público — Personas en Rebeldía.
