---
type: concept
title: Nivel de Educación (agresor_nivel_educacion, victima_nivel_educacion)
description: Nivel educativo declarado para agresor (9 niveles) y víctima (8 niveles) en delitos
  de género y violencia.
status: active
pref_label: Nivel de educación
alt_labels:
- agresor_nivel_educacion
- victima_nivel_educacion
skos:
- https://schema.org/educationalLevel
exact_match:
- https://schema.org/educationalLevel
generated:
  by: agent:coordinator
  at: '2026-11-29T04:53:43Z'
sources:
- id: mp-datasets-delitos-de-genero-y-violencia-2025
  resource: https://portales.mp.gob.bo/datasets/delitos-de-genero-y-violencia-2025
  title: Portal Datos Abiertos Ministerio Público — Delitos de Género y Violencia 2025
---

# Nivel de Educación (`agresor_nivel_educacion`, `victima_nivel_educacion`)

Vocabulario de niveles educativos observado en las columnas de agresor y víctima.[^mp-datasets-delitos-de-genero-y-violencia-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `agresor_nivel_educacion` | `string` | Nullable (86.4% nulo) | Nivel de instrucción del agresor (9 valores, incluye `Post Doctorado`). |
| `victima_nivel_educacion` | `string` | Nullable (80.3% nulo) | Nivel de instrucción de la víctima (8 valores). |

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `Analfabeto` | **Sin instrucción / Analfabeto** | [educacion_analfabeto.md](educacion_analfabeto.md) | Persona declarada sin lectoescritura o instrucción escolar formal. |
| `Primaria` | **Educación Primaria** | [educacion_primaria.md](educacion_primaria.md) | Nivel de educación primaria o básica. |
| `Secundaria` | **Educación Secundaria** | [educacion_secundaria.md](educacion_secundaria.md) | Nivel de educación secundaria o media. |
| `Técnico` | **Formación Técnica** | [educacion_tecnico.md](educacion_tecnico.md) | Formación técnica media o superior no universitaria. |
| `Licenciatura` | **Licenciatura Universitaria** | [educacion_licenciatura.md](educacion_licenciatura.md) | Grado académico universitario de licenciatura. |
| `Diplomado` | **Diplomado de Posgrado** | [educacion_diplomado.md](educacion_diplomado.md) | Estudio de posgrado de nivel diplomado. |
| `Maestria` | **Maestría** | [educacion_maestria.md](educacion_maestria.md) | Grado académico de posgrado de maestría (escrito sin tilde en origen: Maestria). |
| `Doctorado` | **Doctorado** | [educacion_doctorado.md](educacion_doctorado.md) | Grado académico de posgrado de doctorado. |
| `Post Doctorado` | **Post Doctorado** | [educacion_post_doctorado.md](educacion_post_doctorado.md) | Estudios posdoctorales declarados (observado en agresor_nivel_educacion). |

[^mp-datasets-delitos-de-genero-y-violencia-2025]: Portal Datos Abiertos Ministerio Público — Delitos de Género y Violencia 2025.
