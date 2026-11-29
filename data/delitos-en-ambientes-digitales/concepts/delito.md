---
type: concept
title: Tipificación Penal del Delito (delito)
description: Descripción del delito principal atribuido al caso según el Código Penal
  boliviano y leyes especiales.
status: active
pref_label: Delito principal
alt_labels:
- delito
- Tipo penal
skos:
- https://schema.org/category
generated:
  by: agent:okf-datasets
  at: '2026-11-28T00:00:00Z'
sources:
- id: mp-datasets-delitos-en-ambientes-digitales
  resource: https://portales.mp.gob.bo/datasets/delitos-en-ambientes-digitales
  title: Portal Datos Abiertos Ministerio Público — Delitos en Ambientes Digitales
---

# Tipificación Penal del Delito (delito)

Categoría jurídica que describe el delito principal registrado en la denuncia o caso.[^mp-datasets-delitos-en-ambientes-digitales]

## Columnas Cubiertas

| Columna | Tipo | Nulabilidad | Descripción |
| :--- | :--- | :--- | :--- |
| `delito` | `string` | Nullable en casos generales; obligatorio en específicos | Nombre del tipo penal y artículo de referencia. |

## Categorías y Valores

| Código / Valor | Etiqueta / Significado | Concepto Vinculado | Descripción |
| :--- | :--- | :--- | :--- |
| `Contacto con niñas, niños o adolescentes con fines sexuales a través de Tecnologías de la Información y Comunicación` | **Contacto con NNA con fines sexuales vía TIC** | [delito_contacto_nna_tic.md](delito_contacto_nna_tic.md) | Captación o contacto sexual con niñas, niños o adolescentes mediante tecnologías de información y comunicación. |
| `Producción de material de abuso sexual de niña, niño o adolescente` | **Producción de material de abuso sexual de NNA** | [delito_produccion_masnna.md](delito_produccion_masnna.md) | Elaboración o grabación de material de abuso sexual infantil o adolescente. |
| `Abuso sexual de niñas, niños o adolescentes por medios digitales` | **Abuso sexual de NNA por medios digitales** | [delito_abuso_sexual_digital_nna.md](delito_abuso_sexual_digital_nna.md) | Comisión de abuso sexual contra niñas, niños o adolescentes mediado por plataformas o entornos digitales. |
| `Exposición a contenido sexual a niñas, niños o adolescentes` | **Exposición a contenido sexual a NNA** | [delito_exposicion_contenido_sexual_nna.md](delito_exposicion_contenido_sexual_nna.md) | Exposición deliberada de niñas, niños o adolescentes a material o contenido de carácter sexual. |
| `Posesión o comercialización de material de abuso y explotación sexual de niña, niño o adolescente` | **Posesión o comercialización de MASNNA** | [delito_posesion_comercializacion_masnna.md](delito_posesion_comercializacion_masnna.md) | Tenencia, distribución o comercialización de material de abuso y explotación sexual de NNA. |

[^mp-datasets-delitos-en-ambientes-digitales]: Portal Datos Abiertos Ministerio Público — Delitos en Ambientes Digitales.
