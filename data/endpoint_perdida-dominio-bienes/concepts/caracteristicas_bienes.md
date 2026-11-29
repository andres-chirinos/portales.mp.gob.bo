---
type: concept
title: "Características Específicas del Bien (caracteristicasBienes)"
description: "Arreglo JSON (serializado como texto en CSV) con pares atributo-valor sobre color, placa, modelo, chasis o matrícula del bien."
status: active
pref_label: "Características del bien"
alt_labels:
  - "caracteristicasBienes"
  - "Atributos técnicos del bien"
skos:
  - "https://schema.org/additionalProperty"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-perdida-dominio-bienes-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes"
    title: "API Portal Web Ministerio Público — Pérdida de Dominio de Bienes"
---

# Características Específicas del Bien (`caracteristicasBienes`)

Arreglo de objetos `{caracteristica: {nombre}, descripcion}` devuelto por la API y almacenado como cadena JSON compacta en la distribución CSV (`[]` cuando no existen características registradas).[^mp-perdida-dominio-bienes-api]

## Cobertura y Atributos Observados

- **Dispersión:** En `437` de `450` registros (`97.1 %`) el arreglo es vacío (`[]`); solo `13` registros recientes incluyen atributos detallados.
- **Claves observadas:** `Color`, `Placa`, `Modelo`, `Año`, `Tipo`, `Marca`, `No. Catastro`, `Matrícula`, `No. Chasis` y `Propietario`.

[^mp-perdida-dominio-bienes-api]: API Portal Web Ministerio Público — Pérdida de Dominio de Bienes.
