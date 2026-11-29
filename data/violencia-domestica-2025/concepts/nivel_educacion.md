---
type: concept
title: Nivel de Educación (agresor_nivel_educacion, victima_nivel_educacion)
description: Nivel educativo declarado tanto para la persona agresora como para la
  víctima en violencia doméstica.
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
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-violencia-domestica-2025
  resource: https://portales.mp.gob.bo/datasets/violencia-domestica-2025
  title: Portal Datos Abiertos Ministerio Público — Violencia Doméstica 2025
---

# Nivel de Educación (agresor_nivel_educacion, victima_nivel_educacion)

Vocabulario compartido de ocho niveles educativos observado en las columnas de agresor y víctima.[^mp-datasets-violencia-domestica-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `agresor_nivel_educacion` | `string` | Nullable (84.7% nulo) | Nivel de instrucción del agresor. |
| `victima_nivel_educacion` | `string` | Nullable (78.8% nulo) | Nivel de instrucción de la víctima. |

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

[^mp-datasets-violencia-domestica-2025]: Portal Datos Abiertos Ministerio Público — Violencia Doméstica 2025.
