---
type: concept
title: "Sexo de la Persona (persona_sexo)"
description: "Variable categórica que registra el sexo de la persona desaparecida mediante códigos F y M."
status: active
pref_label: "Sexo de la persona"
alt_labels:
  - "persona_sexo"
  - "Sexo"
skos:
  - "https://schema.org/gender"
exact_match:
  - "https://schema.org/gender"
generated:
  by: "agent:okf-docs"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-personas-desaparecidas-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-desaparecidas"
    title: "API Portal Web Ministerio Público — Personas Desaparecidas"
---

# Sexo de la Persona (`persona_sexo`)

Atributo categórico obligatorio que proviene del objeto anidado `persona.sexo` en el endpoint oficial del Ministerio Público (`persona_sexo` tras el aplanamiento tabular).[^mp-personas-desaparecidas-api]

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `F` | **Femenino** | [sexo_femenino.md](sexo_femenino.md) | Persona registrada con sexo femenino. |
| `M` | **Masculino** | [sexo_masculino.md](sexo_masculino.md) | Persona registrada con sexo masculino. |

[^mp-personas-desaparecidas-api]: API Portal Web Ministerio Público — Personas Desaparecidas.
