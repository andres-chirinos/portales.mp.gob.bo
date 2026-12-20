"""Unified CLI extractor and OKF synchronizer for MP portal API endpoints."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

import requests

if __package__ is None or __package__ == "":
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import mp_etl_core as core

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_ROOT = REPO_ROOT / "data"

BIENES_COLUMNS: tuple[str, ...] = (
    "id",
    "estado",
    "nombre",
    "observacion",
    "publicado",
    "municipioId",
    "creadoEn",
    "caso_cud",
    "tipoBien_nombre",
    "caracteristicasBienes",
    "archivos",
    "ubicacion_id",
    "ubicacion_pais",
    "ubicacion_departamento",
    "ubicacion_municipio",
    "ubicacion_codigoMunicipio",
    "activo",
    "primera_vez_visto",
    "ultima_vez_visto",
)

REBELDIA_RAW_FIELDS: tuple[str, ...] = (
    "fechaInicio",
    "archivoMsFileId",
    "casoCud",
    "personaNombres",
    "personaPrimerApellido",
    "personaSegundoApellido",
    "personaCi",
    "personaSegipFotoMsFileId",
    "edadHastaInicioProceso",
)

REBELDIA_COLUMNS: tuple[str, ...] = (
    "row_hash",
    *REBELDIA_RAW_FIELDS,
    "activo",
    "primera_vez_visto",
    "ultima_vez_visto",
)

EDICTOS_COLUMNS: tuple[str, ...] = (
    "id",
    "creadoEn",
    "sujeto_nombreCompleto",
    "solicitante_nombreCompleto",
    "notificador_nombreCompleto",
    "caso_cud",
    "caso_actividad",
    "caso_descripcion",
    "caso_archivoId",
    "caso_institucionId",
    "ubicacion_id",
    "ubicacion_pais",
    "ubicacion_departamento",
    "ubicacion_municipio",
    "ubicacion_codigoMunicipio",
    "ubicacion_oficina",
    "activo",
    "primera_vez_visto",
    "ultima_vez_visto",
)


def _opt_int(val: Any) -> int | None:
    if val is None or val == "":
        return None
    return int(val)


def _opt_bool(val: Any) -> bool | None:
    if val is None or val == "":
        return None
    if isinstance(val, bool):
        return val
    if isinstance(val, str):
        low = val.strip().lower()
        if low == "true":
            return True
        if low == "false":
            return False
    return bool(val)


def compute_rebeldia_row_hash(item: dict[str, Any]) -> str:
    """Compute deterministic 16-char SHA-256 hex prefix over canonical rebeldia raw fields."""
    canonical = {field: item.get(field) for field in REBELDIA_RAW_FIELDS}
    if canonical.get("edadHastaInicioProceso") is not None and canonical["edadHastaInicioProceso"] != "":
        canonical["edadHastaInicioProceso"] = int(canonical["edadHastaInicioProceso"])
    else:
        canonical["edadHastaInicioProceso"] = None
    encoded = json.dumps(
        canonical, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()[:16]


def pk_int_id(item: dict[str, Any]) -> int:
    """Extract integer primary key `id`."""
    return int(item["id"])


def flatten_bienes(item: dict[str, Any]) -> dict[str, Any]:
    """Flatten one perdida-dominio-bienes record (dropping spurious null `ubicacion`)."""
    caso = item.get("caso") if isinstance(item.get("caso"), dict) else {}
    tipo_bien = item.get("tipoBien") if isinstance(item.get("tipoBien"), dict) else {}
    ubicacion = item.get("ubicacion") if isinstance(item.get("ubicacion"), dict) else {}

    caracteristicas = item.get("caracteristicasBienes")
    if not isinstance(caracteristicas, list):
        caracteristicas = []
    archivos = item.get("archivos")
    if not isinstance(archivos, list):
        archivos = []

    return {
        "id": int(item["id"]),
        "estado": _opt_bool(item.get("estado")),
        "nombre": item.get("nombre"),
        "observacion": item.get("observacion"),
        "publicado": _opt_bool(item.get("publicado")),
        "municipioId": _opt_int(item.get("municipioId")),
        "creadoEn": item.get("creadoEn"),
        "caso_cud": caso.get("cud"),
        "tipoBien_nombre": tipo_bien.get("nombre"),
        "caracteristicasBienes": caracteristicas,
        "archivos": archivos,
        "ubicacion_id": _opt_int(ubicacion.get("id")),
        "ubicacion_pais": ubicacion.get("pais"),
        "ubicacion_departamento": ubicacion.get("departamento"),
        "ubicacion_municipio": ubicacion.get("municipio"),
        "ubicacion_codigoMunicipio": ubicacion.get("codigoMunicipio"),
    }


def flatten_rebeldia(item: dict[str, Any]) -> dict[str, Any]:
    """Flatten one personas-rebeldia record with deterministic `row_hash`."""
    return {
        "row_hash": compute_rebeldia_row_hash(item),
        "fechaInicio": item.get("fechaInicio"),
        "archivoMsFileId": item.get("archivoMsFileId"),
        "casoCud": item.get("casoCud"),
        "personaNombres": item.get("personaNombres"),
        "personaPrimerApellido": item.get("personaPrimerApellido"),
        "personaSegundoApellido": item.get("personaSegundoApellido"),
        "personaCi": item.get("personaCi"),
        "personaSegipFotoMsFileId": item.get("personaSegipFotoMsFileId"),
        "edadHastaInicioProceso": _opt_int(item.get("edadHastaInicioProceso")),
    }


def flatten_edictos(item: dict[str, Any]) -> dict[str, Any]:
    """Flatten one edictos record into canonical 16-column schema (before tracking)."""
    sujeto = item.get("sujeto") if isinstance(item.get("sujeto"), dict) else {}
    solicitante = (
        item.get("solicitante") if isinstance(item.get("solicitante"), dict) else {}
    )
    notificador = (
        item.get("notificador") if isinstance(item.get("notificador"), dict) else {}
    )
    caso = item.get("caso") if isinstance(item.get("caso"), dict) else {}
    ubicacion = item.get("ubicacion") if isinstance(item.get("ubicacion"), dict) else {}

    return {
        "id": int(item["id"]),
        "creadoEn": item.get("creadoEn"),
        "sujeto_nombreCompleto": sujeto.get("nombreCompleto"),
        "solicitante_nombreCompleto": solicitante.get("nombreCompleto"),
        "notificador_nombreCompleto": notificador.get("nombreCompleto"),
        "caso_cud": caso.get("cud"),
        "caso_actividad": caso.get("actividad"),
        "caso_descripcion": caso.get("descripcion"),
        "caso_archivoId": caso.get("archivoId"),
        "caso_institucionId": _opt_int(caso.get("institucionId")),
        "ubicacion_id": _opt_int(ubicacion.get("id")),
        "ubicacion_pais": ubicacion.get("pais"),
        "ubicacion_departamento": ubicacion.get("departamento"),
        "ubicacion_municipio": ubicacion.get("municipio"),
        "ubicacion_codigoMunicipio": ubicacion.get("codigoMunicipio"),
        "ubicacion_oficina": ubicacion.get("oficina"),
    }


def edictos_partition_key(row: dict[str, Any]) -> str:
    """Return YYYY-MM partition key from `creadoEn`."""
    created = str(row.get("creadoEn") or "").strip()
    if len(created) >= 7 and created[4] == "-":
        return created[:7]
    return "unknown"


@dataclass(frozen=True)
class EndpointConfig:
    """Configuration for one MP portal API endpoint."""

    slug: str
    folder_name: str
    api_url: str
    portal_url: str
    columns: tuple[str, ...]
    pk_col: str
    pk_is_int: bool
    pk_fn: Callable[[dict[str, Any]], Any]
    flatten_fn: Callable[[dict[str, Any]], dict[str, Any]]
    json_cols: tuple[str, ...] = ()
    int_cols: tuple[str, ...] = ()
    bool_cols: tuple[str, ...] = ()
    partition_fn: Callable[[dict[str, Any]], str] | None = None
    default_with_json: bool = False
    default_write_raw: bool = False
    default_max_pages: int = 1000


ENDPOINTS: dict[str, EndpointConfig] = {
    "perdida-dominio-bienes": EndpointConfig(
        slug="perdida-dominio-bienes",
        folder_name="endpoint_perdida-dominio-bienes",
        api_url="https://justicialibre-gw.mp.gob.bo/v1/portal-web/perdida-dominio-bienes",
        portal_url="https://portales.mp.gob.bo/perdida_dominio",
        columns=BIENES_COLUMNS,
        pk_col="id",
        pk_is_int=True,
        pk_fn=pk_int_id,
        flatten_fn=flatten_bienes,
        json_cols=("caracteristicasBienes", "archivos"),
        int_cols=("id", "municipioId", "ubicacion_id"),
        bool_cols=("estado", "publicado", "activo"),
        partition_fn=None,
        default_with_json=True,
        default_write_raw=True,
        default_max_pages=200,
    ),
    "personas-rebeldia": EndpointConfig(
        slug="personas-rebeldia",
        folder_name="endpoint_personas-rebeldia",
        api_url="https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-rebeldia",
        portal_url="https://portales.mp.gob.bo/personas_rebeldia",
        columns=REBELDIA_COLUMNS,
        pk_col="row_hash",
        pk_is_int=False,
        pk_fn=compute_rebeldia_row_hash,
        flatten_fn=flatten_rebeldia,
        json_cols=(),
        int_cols=("edadHastaInicioProceso",),
        bool_cols=("activo",),
        partition_fn=None,
        default_with_json=False,
        default_write_raw=False,
        default_max_pages=1000,
    ),
    "edictos": EndpointConfig(
        slug="edictos",
        folder_name="endpoint_edictos",
        api_url="https://justicialibre-gw.mp.gob.bo/v1/portal-web/edictos",
        portal_url="https://portales.mp.gob.bo/edictos",
        columns=EDICTOS_COLUMNS,
        pk_col="id",
        pk_is_int=True,
        pk_fn=pk_int_id,
        flatten_fn=flatten_edictos,
        json_cols=(),
        int_cols=("id", "caso_institucionId", "ubicacion_id"),
        bool_cols=("activo",),
        partition_fn=edictos_partition_key,
        default_with_json=False,
        default_write_raw=False,
        default_max_pages=200,
    ),
}


def _coerce_csv_row(raw_row: dict[str, str], cfg: EndpointConfig) -> dict[str, Any]:
    """Convert string values read from CSV back into typed Python row values."""
    int_set = set(cfg.int_cols)
    bool_set = set(cfg.bool_cols)
    json_set = set(cfg.json_cols)
    typed: dict[str, Any] = {}
    for col in cfg.columns:
        val = raw_row.get(col)
        if val is None or val == "":
            typed[col] = [] if col in json_set else None
        elif col in int_set:
            typed[col] = int(val)
        elif col in bool_set:
            typed[col] = val.strip().lower() == "true"
        elif col in json_set:
            typed[col] = json.loads(val)
        else:
            typed[col] = val
    return typed


def load_existing_rows(
    data_dir: Path,
    cfg: EndpointConfig,
) -> dict[Any, dict[str, Any]]:
    """Load prior normalized records keyed by primary key from CSV(s) or fallback JSON."""
    rows_by_pk: dict[Any, dict[str, Any]] = {}

    if cfg.partition_fn is not None:
        csv_files = sorted(data_dir.glob(f"{cfg.slug}_*.csv"))
    else:
        monolithic_csv = data_dir / f"{cfg.slug}.csv"
        csv_files = [monolithic_csv] if monolithic_csv.is_file() else []

    if csv_files:
        for csv_path in csv_files:
            with csv_path.open("r", encoding="utf-8", newline="") as handle:
                for raw_row in csv.DictReader(handle):
                    typed = _coerce_csv_row(raw_row, cfg)
                    pk = typed.get(cfg.pk_col)
                    if pk is not None:
                        rows_by_pk[pk] = typed
        return rows_by_pk

    json_path = data_dir / f"{cfg.slug}.json"
    if not json_path.is_file():
        return {}
    content = json_path.read_text(encoding="utf-8").strip()
    if not content:
        return {}
    loaded = json.loads(content)
    if not isinstance(loaded, list):
        return {}
    for entry in loaded:
        if not isinstance(entry, dict):
            continue
        if cfg.pk_col in entry and entry[cfg.pk_col] is not None:
            pk = int(entry[cfg.pk_col]) if cfg.pk_is_int else entry[cfg.pk_col]
        elif cfg.pk_col == "row_hash":
            pk = compute_rebeldia_row_hash(entry)
        else:
            continue
        normalized = dict(entry)
        normalized[cfg.pk_col] = pk
        rows_by_pk[pk] = normalized
    return rows_by_pk


def run_probe(
    cfg: EndpointConfig,
    timeout: int = 15,
    proxy: str | None = None,
) -> dict[str, Any]:
    """Probe live API page 1 without mutating repository files."""
    candidates = core.iter_candidate_proxies(proxy)
    last_report: dict[str, Any] = {"endpoint": cfg.slug, "url": cfg.api_url, "error": "No proxy candidates"}
    for candidate in candidates:
        probe_retries = 4 if candidate else 1
        session = core.build_session(
            proxy=candidate if candidate is not None else "",
            retries=probe_retries,
            backoff_factor=0.5,
        )
        try:
            resp = session.post(
                cfg.api_url,
                json={"size": core.DEFAULT_PAGE_SIZE, "page": 1, "where": {}},
                headers={"Content-Type": "application/json"},
                timeout=timeout,
            )
            body = resp.json() if resp.ok else {}
            resp_block = body.get("response") or {}
            data = resp_block.get("data") or []
            report: dict[str, Any] = {
                "endpoint": cfg.slug,
                "url": cfg.api_url,
                "status_code": resp.status_code,
                "pagination": resp_block.get("pagination"),
                "page_1_count": len(data),
                "sample_keys": sorted(data[0].keys()) if data and isinstance(data[0], dict) else [],
            }
            if candidate:
                report["proxy"] = core.redact_proxy_url(candidate)
            return report
        except requests.exceptions.ConnectTimeout as exc:
            last_report = {
                "endpoint": cfg.slug,
                "url": cfg.api_url,
                "error": str(exc),
                "hint": core.GEO_BLOCK_HINT,
            }
            if candidate:
                last_report["proxy"] = core.redact_proxy_url(candidate)
        except (requests.RequestException, ValueError) as exc:
            last_report = {"endpoint": cfg.slug, "url": cfg.api_url, "error": str(exc)}
            if candidate:
                last_report["proxy"] = core.redact_proxy_url(candidate)
    return last_report


def process_endpoint(
    cfg: EndpointConfig,
    data_dir: Path,
    args: argparse.Namespace,
    run_ts: str,
) -> dict[str, Any]:
    """Run extraction/from-raw/sync-only workflow for one configured endpoint."""
    partition_glob = f"{cfg.slug}_*.csv" if cfg.partition_fn is not None else None

    if args.sync_only:
        existing_map = load_existing_rows(data_dir, cfg)
        rows = [existing_map[k] for k in sorted(existing_map)]
        core.sync_okf_metadata(
            data_dir=data_dir,
            rows=rows,
            columns=cfg.columns,
            sync_ts=run_ts,
            script_path=Path(__file__).resolve(),
            update_log=args.update_log,
            partition_glob=partition_glob,
        )
        return {
            "endpoint": cfg.slug,
            "mode": "sync-only",
            "rows": len(rows),
            "completeness": core.compute_completeness(rows, cfg.columns),
        }

    prev_by_pk = load_existing_rows(data_dir, cfg)
    raw_path = data_dir / f"{cfg.slug}_raw.json"
    raw_pages: list[dict[str, Any]] | None = None
    fetch_meta: dict[str, Any] = {}

    if args.from_raw:
        fetched_items, deduped_raw = core.load_raw_pages(raw_path, pk_fn=cfg.pk_fn)
        raw_pages = deduped_raw
        rows, change_stats = core.merge_records(
            fetched_items=fetched_items,
            prev_by_pk=prev_by_pk,
            run_ts=run_ts,
            flatten_fn=cfg.flatten_fn,
            pk_col=cfg.pk_col,
            columns=cfg.columns,
            preserve_existing_last_seen=True,
            deactivate_missing=True,
        )
    else:
        candidates = core.iter_candidate_proxies(getattr(args, "proxy", None))
        max_pages = args.max_pages if args.max_pages is not None else cfg.default_max_pages
        checkpoint_path = args.checkpoint
        if checkpoint_path is not None and args.endpoint == "all":
            checkpoint_path = checkpoint_path / f"{cfg.slug}.checkpoint.json"
        effective_timeout = (
            args.timeout
            if getattr(args, "timeout", None) is not None
            else core.DEFAULT_TIMEOUT
        )
        result: core.FetchResult | None = None
        last_exc: Exception | None = None
        for idx, candidate in enumerate(candidates):
            session = core.build_session(
                proxy=candidate if candidate is not None else ""
            )
            try:
                result = core.fetch_all_pages(
                    session=session,
                    api_url=cfg.api_url,
                    pk_fn=cfg.pk_fn,
                    page_size=args.page_size,
                    max_pages=max_pages,
                    start_page=args.start_page,
                    timeout=effective_timeout,
                    known_pks=set(prev_by_pk.keys()) if prev_by_pk else None,
                    stop_after_seen_pages=args.stop_after_seen_pages,
                    checkpoint_file=checkpoint_path,
                )
                break
            except requests.RequestException as exc:
                last_exc = exc
                if idx + 1 < len(candidates):
                    print(
                        f"[WARN] Endpoint '{cfg.slug}' failed via "
                        f"{core.redact_proxy_url(candidate) or 'direct'}: {exc}. "
                        "Trying next proxy...",
                        file=sys.stderr,
                    )
                    continue
                raise
        assert result is not None
        raw_pages = result.raw_pages
        fetch_meta = {
            "pages_fetched": result.pages_fetched,
            "last_page": result.last_page,
            "completed_full_scan": result.completed_full_scan,
            "stopped_reason": result.stopped_reason,
        }
        rows, change_stats = core.merge_records(
            fetched_items=result.items,
            prev_by_pk=prev_by_pk,
            run_ts=run_ts,
            flatten_fn=cfg.flatten_fn,
            pk_col=cfg.pk_col,
            columns=cfg.columns,
            preserve_existing_last_seen=False,
            deactivate_missing=result.completed_full_scan,
        )

    csv_files: list[Path]
    if cfg.partition_fn is not None:
        csv_files = core.write_partitioned_csvs(
            data_dir=data_dir,
            prefix=cfg.slug,
            rows=rows,
            columns=cfg.columns,
            partition_fn=cfg.partition_fn,
            json_cols=cfg.json_cols,
        )
    else:
        csv_files = [
            core.write_csv(
                data_dir / f"{cfg.slug}.csv",
                rows=rows,
                columns=cfg.columns,
                json_cols=cfg.json_cols,
            )
        ]

    written_json: Path | None = None
    if args.with_json or cfg.default_with_json:
        written_json = core.write_json(data_dir / f"{cfg.slug}.json", rows)

    written_raw: Path | None = None
    if (args.write_raw or cfg.default_write_raw) and raw_pages is not None:
        written_raw = core.write_raw_ndjson(raw_path, raw_pages)

    if not args.no_sync_metadata:
        core.sync_okf_metadata(
            data_dir=data_dir,
            rows=rows,
            columns=cfg.columns,
            sync_ts=run_ts,
            script_path=Path(__file__).resolve(),
            update_log=args.update_log,
            change_stats=change_stats,
            partition_glob=partition_glob,
        )

    return {
        "endpoint": cfg.slug,
        "rows": len(rows),
        "active": sum(1 for r in rows if r.get("activo") is True),
        "inactive": sum(1 for r in rows if r.get("activo") is False),
        "completeness": core.compute_completeness(rows, cfg.columns),
        "changes": change_stats,
        "fetch": fetch_meta,
        "csv_files": [
            {
                "path": str(p),
                "bytes": p.stat().st_size,
                "sha256": core.sha256_file(p),
            }
            for p in csv_files
        ],
        "json": (
            {
                "path": str(written_json),
                "bytes": written_json.stat().st_size,
                "sha256": core.sha256_file(written_json),
            }
            if written_json is not None
            else None
        ),
        "raw": (
            {
                "path": str(written_raw),
                "bytes": written_raw.stat().st_size,
                "sha256": core.sha256_file(written_raw),
            }
            if written_raw is not None
            else None
        ),
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Extract MP portal API endpoints and synchronize OKF metadata."
    )
    parser.add_argument(
        "--endpoint",
        choices=("perdida-dominio-bienes", "personas-rebeldia", "edictos", "all"),
        default="all",
        help="Target endpoint slug or 'all' (default: all).",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--from-raw",
        action="store_true",
        help="Rebuild outputs from local *_raw.json without network.",
    )
    mode.add_argument(
        "--probe",
        action="store_true",
        help="Probe live API page 1 without mutating files.",
    )
    mode.add_argument(
        "--sync-only",
        action="store_true",
        help="Only synchronize OKF metadata files from existing outputs.",
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=None,
        help="Override target data directory (for single endpoint) or root data dir (for all).",
    )
    parser.add_argument(
        "--page-size",
        type=int,
        default=core.DEFAULT_PAGE_SIZE,
        help="Requested page size for live API pagination (default: 50).",
    )
    parser.add_argument(
        "--max-pages",
        type=int,
        default=None,
        help="Cap on number of API pages fetched per run.",
    )
    parser.add_argument(
        "--start-page",
        type=int,
        default=None,
        help="Starting page number (overrides checkpoint if specified).",
    )
    parser.add_argument(
        "--stop-after-seen-pages",
        type=int,
        default=None,
        help="Stop after N consecutive pages where every record already exists locally.",
    )
    parser.add_argument(
        "--checkpoint",
        type=Path,
        default=None,
        help="Checkpoint JSON path (or directory when --endpoint all) for resumable pagination.",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=None,
        help="HTTP timeout in seconds (default: 30 for extraction, 10 for --probe).",
    )
    parser.add_argument(
        "--proxy",
        type=str,
        default=None,
        help="Optional HTTP/HTTPS/SOCKS5 proxy URL (overrides MP_PROXY_URL).",
    )
    parser.add_argument(
        "--with-json",
        action="store_true",
        help="Also write monolithic *.json output for endpoints that default to CSV-only.",
    )
    parser.add_argument(
        "--write-raw",
        action="store_true",
        help="Also write deduplicated *_raw.json NDJSON output.",
    )
    parser.add_argument(
        "--no-sync-metadata",
        action="store_true",
        help="Skip updating datapackage.yaml, datapackage.json, and index.md stats.",
    )
    parser.add_argument(
        "--update-log",
        action="store_true",
        help="Prepend a new date entry to log.md when rows are added/reactivated/deactivated.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    args = parse_args(argv)
    targets = (
        list(ENDPOINTS.values())
        if args.endpoint == "all"
        else [ENDPOINTS[args.endpoint]]
    )

    if args.probe:
        probe_timeout = args.timeout if args.timeout is not None else 10
        probe_reports = [
            run_probe(cfg, timeout=probe_timeout, proxy=args.proxy) for cfg in targets
        ]
        print(json.dumps(probe_reports, ensure_ascii=False, indent=2))
        return 0 if all("error" not in r for r in probe_reports) else 1

    run_ts = core.utc_now_iso()
    reports: list[dict[str, Any]] = []
    for cfg in targets:
        if args.data_dir is not None:
            target_dir = (
                args.data_dir / cfg.folder_name
                if args.endpoint == "all"
                else args.data_dir
            )
        else:
            target_dir = DATA_ROOT / cfg.folder_name
        try:
            reports.append(process_endpoint(cfg, target_dir, args, run_ts))
        except requests.exceptions.ConnectTimeout as exc:
            print(
                f"[ERROR] Endpoint '{cfg.slug}': {exc}\n[HINT] {core.GEO_BLOCK_HINT}",
                file=sys.stderr,
            )
            return 1

    print(
        json.dumps(
            {
                "script_sha256": core.sha256_file(Path(__file__).resolve()),
                "results": reports,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
