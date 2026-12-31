# Bitácora de Cambios — Edictos del Ministerio Público

## 2026-12-31

- Actualización automática: 7075 registros totales (7075 activos), +487 nuevos, 0 reactivados, 0 retirados (`activo=false`).

## 2026-12-30

- Actualización automática: 6588 registros totales (6588 activos), +304 nuevos, 0 reactivados, 0 retirados (`activo=false`).

## 2026-12-29

- Actualización automática: 6284 registros totales (6284 activos), +291 nuevos, 0 reactivados, 0 retirados (`activo=false`).

## 2026-12-28

- Actualización automática: 5993 registros totales (5993 activos), +140 nuevos, 0 reactivados, 0 retirados (`activo=false`).

## 2026-12-27

- Actualización automática: 5853 registros totales (5853 activos), +1 nuevos, 0 reactivados, 0 retirados (`activo=false`).

## 2026-12-25

- Actualización automática: 5852 registros totales (5852 activos), +37 nuevos, 0 reactivados, 0 retirados (`activo=false`).

## 2026-12-24

- Actualización automática: 5815 registros totales (5815 activos), +204 nuevos, 0 reactivados, 0 retirados (`activo=false`).

## 2026-12-23

- Actualización automática: 5611 registros totales (5611 activos), +212 nuevos, 0 reactivados, 0 retirados (`activo=false`).

## 2026-12-22

- Actualización automática: 5399 registros totales (5399 activos), +263 nuevos, 0 reactivados, 0 retirados (`activo=false`).

## 2026-12-21

- Actualización automática: 5136 registros totales (5136 activos), +184 nuevos, 0 reactivados, 0 retirados (`activo=false`).

## 2026-12-20

- Actualización automática: 4952 registros totales (4952 activos), +3893 nuevos, 0 reactivados, 0 retirados (`activo=false`).

## 2026-11-29

- Actualización automática: 1059 registros totales (1059 activos), +1000 nuevos, 0 reactivados, 0 retirados (`activo=false`).

## 2026-11-28
- Estandarización del paquete bajo Open Knowledge Format (OKF/ODKF v0.3) con manifiesto raíz `index.md` (`dcat:Dataset`), `datapackage.yaml` y `datapackage.json` sincronizados.
- Adopción de particionado mensual CSV (`edictos_2026-03.csv`, recurso `edictos_2026_03_csv`) para evitar exceder el límite de 100 MiB por archivo en GitHub dado el volumen total de la API (`585,700+` edictos históricos).
- Deduplicación de las 5 páginas repetidas del snapshot inicial (`59` registros únicos en `2026-03`) y creación del diccionario semántico en `concepts/` (14 conceptos de columna y 15 conceptos de valor SKOS para `caso_actividad`, `ubicacion_departamento` y `activo`).

## 2026-03-27
- Extracción inicial de referencia desde `https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos` (página 1 de referencia, `59` edictos únicos entre IDs `608154` y `608212`).
