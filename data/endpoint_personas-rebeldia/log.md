# Bitácora de Cambios — Personas en Rebeldía (API)

## 2027-01-01

- Actualización automática: 34169 registros totales (30768 activos), +3 nuevos, 0 reactivados, 4 retirados (`activo=false`).

## 2026-12-31

- Actualización automática: 34166 registros totales (30769 activos), +7 nuevos, 0 reactivados, 15 retirados (`activo=false`).

## 2026-12-30

- Actualización automática: 34159 registros totales (30777 activos), +19 nuevos, 0 reactivados, 21 retirados (`activo=false`).

## 2026-12-29

- Actualización automática: 34140 registros totales (30779 activos), +10 nuevos, 0 reactivados, 11 retirados (`activo=false`).

## 2026-12-28

- Actualización automática: 34130 registros totales (30780 activos), +24 nuevos, 0 reactivados, 21 retirados (`activo=false`).

## 2026-12-27

- Actualización automática: 34106 registros totales (30777 activos), +5 nuevos, 0 reactivados, 1 retirados (`activo=false`).

## 2026-12-26

- Actualización automática: 34101 registros totales (30773 activos), +2 nuevos, 0 reactivados, 2 retirados (`activo=false`).

## 2026-12-25

- Actualización automática: 34099 registros totales (30773 activos), +2 nuevos, 0 reactivados, 4 retirados (`activo=false`).

## 2026-12-24

- Actualización automática: 34097 registros totales (30775 activos), +3 nuevos, 0 reactivados, 6 retirados (`activo=false`).

## 2026-12-23

- Actualización automática: 34094 registros totales (30778 activos), +16 nuevos, 0 reactivados, 11 retirados (`activo=false`).

## 2026-12-22

- Actualización automática: 34078 registros totales (30773 activos), +11 nuevos, 2 reactivados, 15 retirados (`activo=false`).

## 2026-12-21

- Actualización automática: 34067 registros totales (30775 activos), +19 nuevos, 1 reactivados, 27 retirados (`activo=false`).

## 2026-12-20

- Actualización automática: 34048 registros totales (30782 activos), +490 nuevos, 0 reactivados, 382 retirados (`activo=false`).

## 2026-11-29

- Actualización automática: 33558 registros totales (30674 activos), +19516 nuevos, 0 reactivados, 2884 retirados (`activo=false`).

## 2026-11-28
- Estandarización del paquete bajo Open Knowledge Format (OKF/ODKF v0.3) con manifiesto raíz `index.md` (`dcat:Dataset`), `datapackage.yaml` y `datapackage.json` sincronizados (recurso tabular CSV-only `personas_rebeldia_csv`).
- Generación determinística de la clave primaria subrogada `row_hash` sobre los campos canónicos de origen y deduplicación de `260` filas duplicadas intra-página (`14,302` -> `14,042` registros únicos en el corte local).
- Creación del diccionario semántico en `concepts/` (9 conceptos de columna y 2 conceptos de valor SKOS para `activo`), documentando el valor atípico `edadHastaInicioProceso = 826` y fechas futuras de origen.

## 2026-03-27
- Extracción inicial de referencia desde `https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia` (páginas 1–295 parciales, `14,302` filas antes de deduplicación).
