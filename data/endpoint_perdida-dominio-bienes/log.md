# Bitácora de Cambios — Pérdida de Dominio de Bienes

## 2026-11-29

- Actualización automática: 814 registros totales (814 activos), +364 nuevos, 0 reactivados, 0 retirados (`activo=false`).

## 2026-11-28
- Estandarización del paquete bajo Open Knowledge Format (OKF/ODKF v0.3) con manifiesto raíz `index.md` (`dcat:Dataset`), `datapackage.yaml` y `datapackage.json` sincronizados.
- Creación del diccionario semántico en `concepts/` (14 conceptos de columna y 19 conceptos de valor SKOS para `tipoBien_nombre`, `ubicacion_departamento` y `activo`).
- Limpieza del esquema tabular de 19 columnas eliminando la clave espuria `ubicacion` (100 % nula), serializando los arreglos JSON `caracteristicasBienes` y `archivos` en CSV y normalizando `primera_vez_visto` / `ultima_vez_visto` a UTC `Z` con retención histórica (`activo`).

## 2026-03-27
- Extracción inicial de referencia desde `https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes` (450 registros iniciales en JSON).
