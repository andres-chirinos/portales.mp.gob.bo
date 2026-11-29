---
type: concept
title: Modalidad de Ingreso de Denuncia (tipo_denuncia)
description: Vía procesal mediante la cual ingresó la denuncia o noticia criminis
  al Ministerio Público.
status: active
pref_label: Tipo de denuncia
alt_labels:
- tipo_denuncia
skos:
- https://schema.org/category
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-casos-registrados-2025
  resource: https://portales.mp.gob.bo/datasets/casos-registrados-2025
  title: Portal Datos Abiertos Ministerio Público — Casos Registrados 2025
---

# Modalidad de Ingreso de Denuncia (tipo_denuncia)

Clasificación obligatoria en cinco modalidades procesales del sistema penal boliviano.[^mp-datasets-casos-registrados-2025]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `tipo_denuncia` | `string` | No nulo | Modalidad de ingreso de la denuncia. |

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `Escrita` | **Denuncia Escrita** | [tipo_denuncia_escrita.md](tipo_denuncia_escrita.md) | Presentación formal de denuncia mediante escrito o memorial ante el Ministerio Público. |
| `Verbal` | **Denuncia Verbal** | [tipo_denuncia_verbal.md](tipo_denuncia_verbal.md) | Denuncia formulada de manera oral y registrada en acta ante la fiscalía o policía. |
| `Acción directa` | **Acción Directa** | [tipo_denuncia_accion_directa.md](tipo_denuncia_accion_directa.md) | Ingreso de caso originado por intervención policial inmediata en el lugar del hecho. |
| `De oficio` | **Denuncia De Oficio** | [tipo_denuncia_de_oficio.md](tipo_denuncia_de_oficio.md) | Apertura de investigación penal promovida directamente por el Ministerio Público sin denuncia de parte. |
| `Querella` | **Querella** | [tipo_denuncia_querella.md](tipo_denuncia_querella.md) | Acción penal formal presentada por la víctima o querellante constituido. |

[^mp-datasets-casos-registrados-2025]: Portal Datos Abiertos Ministerio Público — Casos Registrados 2025.
