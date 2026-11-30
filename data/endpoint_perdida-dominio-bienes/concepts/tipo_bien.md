---
type: concept
title: "Tipo de Bien (tipoBien_nombre)"
description: "Clasificación categórica del bien sujeto a pérdida de dominio según el catálogo del Ministerio Público (inmuebles, vehículos, divisas y otros)."
status: active
pref_label: "Tipo de bien"
alt_labels:
  - "tipoBien_nombre"
  - "Categoría del bien"
skos:
  - "https://schema.org/category"
exact_match:
  - "https://schema.org/category"
generated:
  by: "agent:okf-endpoints"
  at: "2026-11-28T00:00:00Z"
sources:
  - id: mp-perdida-dominio-bienes-api
    resource: "https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes"
    title: "API Portal Web Ministerio Público — Pérdida de Dominio de Bienes"
---

# Tipo de Bien (`tipoBien_nombre`)

Variable categórica obligatoria (`string`, proveniente de `tipoBien.nombre`) con `24` categorías observadas en el corte de referencia (`450` registros).[^mp-perdida-dominio-bienes-api]

## Categorías Principales y Valores Semánticos

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Frecuencia (n=450) |
| :--- | :--- | :--- | :--- |
| `CASA` | **Casa / Vivienda** | [tipo_bien_casa.md](tipo_bien_casa.md) | 123 |
| `AUTOMÓVILE` | **Automóvil** | [tipo_bien_automovil.md](tipo_bien_automovil.md) | 63 |
| `VAGONETA` | **Vagoneta** | [tipo_bien_vagoneta.md](tipo_bien_vagoneta.md) | 61 |
| `CAMIONETA` | **Camioneta** | [tipo_bien_camioneta.md](tipo_bien_camioneta.md) | 33 |
| `MOTOCICLETA` | **Motocicleta** | [tipo_bien_motocicleta.md](tipo_bien_motocicleta.md) | 29 |
| `CAMION` | **Camión** | [tipo_bien_camion.md](tipo_bien_camion.md) | 21 |
| `FINCAS` | **Fincas / Predios rurales** | [tipo_bien_fincas.md](tipo_bien_fincas.md) | 17 |
| `TRACTO CAMION` | **Tractocamión** | [tipo_bien_tracto_camion.md](tipo_bien_tracto_camion.md) | 17 |
| `AVIONETA` | **Avioneta** | [tipo_bien_avioneta.md](tipo_bien_avioneta.md) | 15 |
| `LOTE` | **Lote / Terreno urbano** | [tipo_bien_lote.md](tipo_bien_lote.md) | 14 |
| `DÓLARES` | **Dólares estadounidenses** | [tipo_bien_dolares.md](tipo_bien_dolares.md) | 10 |
| `BOLIVIANOS` | **Bolivianos (moneda nacional)** | [tipo_bien_bolivianos.md](tipo_bien_bolivianos.md) | 8 |

> [!NOTE]
> También se observaron categorías minoritarias sin nodo de valor individual (`CELULAR`: 9, `MICROBUS`: 5, `JEEP`: 5, `PROPIEDAD HORIZONTAL`: 5, `BOVINO`: 4, `BUS`: 3, `REMOLQUE`: 3, `ACCIONES`: 1, `TRACTOR`: 1, `PESOS CHILENOS`: 1, `RADIOS DE COMUNICACION`: 1, `SOLES`: 1). Nótese la ortografía literal `AUTOMÓVILE` emitida por la API en origen.

[^mp-perdida-dominio-bienes-api]: API Portal Web Ministerio Público — Pérdida de Dominio de Bienes.
