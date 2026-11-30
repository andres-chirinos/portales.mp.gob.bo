---
type: concept
title: Coordenadas Geográficas del Hecho (hecho_latitud, hecho_longitud)
description: Coordenadas decimales WGS84 (latitud y longitud) asociadas al punto del
  hecho de robo o hurto.
status: active
pref_label: Coordenadas del hecho
alt_labels:
- hecho_latitud
- hecho_longitud
- Geolocalización
skos:
- https://schema.org/GeoCoordinates
exact_match:
- https://schema.org/GeoCoordinates
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-delitos-por-robo-2025
  resource: https://portales.mp.gob.bo/datasets/delitos-por-robo-2025
  title: Portal Datos Abiertos Ministerio Público — Delitos por Robo 2025
---

# Coordenadas Geográficas del Hecho (hecho_latitud, hecho_longitud)

Par de coordenadas numéricas en grados decimales que ubican espacialmente los casos georreferenciados.[^mp-datasets-delitos-por-robo-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `hecho_latitud` | `number` | Nullable (13.0% nulo) | Latitud geográfica decimal. |
| `hecho_longitud` | `number` | Nullable (13.0% nulo) | Longitud geográfica decimal. |

## Notas de Calidad y Dominio

- Algunos registros presentan coordenadas fuera del territorio boliviano por errores de geocodificación en origen.

[^mp-datasets-delitos-por-robo-2025]: Portal Datos Abiertos Ministerio Público — Delitos por Robo 2025.
