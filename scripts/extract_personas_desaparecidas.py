"""Extractor and OKF metadata synchronizer for Personas Desaparecidas."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

import requests
import yaml
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

PORTAL_URL = "https://portales.mp.gob.bo/personas_desaparecidas"
API_URL = "https://justicialibre-gw.mp.gob.bo/v1/portal-web/personas-desaparecidas"
FILES_BASE_URL = "https://files.mp.gob.bo/v1/file/download"

LA_PAZ_TZ = ZoneInfo("America/La_Paz")
DEFAULT_PAGE_SIZE = 50
DEFAULT_MAX_PAGES = 200
DEFAULT_TIMEOUT = 30
GEO_BLOCK_HINT = (
    "Connection timed out reaching MP/Fiscalia Bolivia servers (mp.gob.bo / fiscalia.gob.bo). "
    "These hosts drop connections from non-Bolivian/cloud IPs. Run on a self-hosted runner "
    "in Bolivia or configure MP_PROXY_URL / --proxy with a Bolivian proxy."
)

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA_DIR = REPO_ROOT / "data" / "endpoint_personas-desaparecidas"

COLUMNS: tuple[str, ...] = (
    "id",
    "fechaDesaparecido",
    "fotografiaMsFileId",
    "nombrePersonaContacto",
    "persona_nombres",
    "persona_primerApellido",
    "persona_segundoApellido",
    "persona_sexo",
    "persona_poblacionVulnerableId",
    "persona_fotoMsFileId",
    "persona_segipFotoMsFileId",
    "activo",
    "primera_vez_visto",
    "ultima_vez_visto",
)


def sha256_file(path: Path) -> str:
    """Return lowercase SHA-256 hex digest for a file."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def utc_now_iso() -> str:
    """Return current UTC timestamp in ISO-8601 format with Z suffix."""
    return (
        datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    )


def normalize_timestamp(value: str | None, fallback: str) -> str:
    """Convert a timestamp string (assuming America/La_Paz if naive) to UTC Z."""
    if not value:
        return fallback
    text = value.strip()
    if not text:
        return fallback
    try:
        dt = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return fallback
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=LA_PAZ_TZ)
    return dt.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def parse_proxy_list(proxy: str | None = None) -> list[str]:
    """Parse one or more comma/newline-separated proxy URLs from argument or MP_PROXY_URL."""
    raw = proxy if proxy is not None else os.environ.get("MP_PROXY_URL", "")
    seen: set[str] = set()
    proxies: list[str] = []
    for token in raw.replace("\n", ",").split(","):
        cleaned = token.strip()
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            proxies.append(cleaned)
    return proxies


def iter_candidate_proxies(proxy: str | None = None) -> list[str | None]:
    """Return ordered list of proxy URLs to attempt, or [None] for direct connection."""
    proxies = parse_proxy_list(proxy)
    return list(proxies) if proxies else [None]


def redact_proxy_url(proxy_url: str | None) -> str | None:
    """Remove embedded credentials from a proxy URL before logging."""
    if not proxy_url:
        return None
    if "@" not in proxy_url or "://" not in proxy_url:
        return proxy_url
    scheme, rest = proxy_url.split("://", 1)
    _, host_part = rest.rsplit("@", 1)
    return f"{scheme}://***@{host_part}"


def build_session(
    proxy: str | None = None,
    retries: int | None = None,
    backoff_factor: float = 1.0,
) -> requests.Session:
    """Create an HTTP session with exponential backoff retries and optional proxy."""
    proxies = parse_proxy_list(proxy)
    effective_proxy = proxies[0] if proxies else ""
    effective_retries = (6 if effective_proxy else 4) if retries is None else retries
    if effective_retries > 0:
        max_retries: Retry | int = Retry(
            total=effective_retries,
            connect=effective_retries,
            read=effective_retries,
            status=effective_retries,
            other=effective_retries,
            backoff_factor=backoff_factor,
            status_forcelist=(429, 500, 502, 503, 504),
            allowed_methods=frozenset({"GET", "POST", "HEAD"}),
            raise_on_status=False,
        )
    else:
        max_retries = 0
    adapter = HTTPAdapter(max_retries=max_retries)
    session = requests.Session()
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    if effective_proxy:
        session.proxies.update({"http": effective_proxy, "https": effective_proxy})
    session.headers.update(
        {
            "User-Agent": "portales-mp-gob-bo-etl/1.0",
            "Accept": "application/json",
        }
    )
    return session


def flatten_record(item: dict[str, Any]) -> dict[str, Any]:
    """Flatten one raw API record into the canonical schema fields (without tracking)."""
    persona = item.get("persona")
    if not isinstance(persona, dict):
        persona = {}

    poblacion_id = persona.get("poblacionVulnerableId")
    if poblacion_id is not None and poblacion_id != "":
        poblacion_id = int(poblacion_id)
    else:
        poblacion_id = None

    return {
        "id": int(item["id"]),
        "fechaDesaparecido": item.get("fechaDesaparecido"),
        "fotografiaMsFileId": item.get("fotografiaMsFileId"),
        "nombrePersonaContacto": item.get("nombrePersonaContacto"),
        "persona_nombres": persona.get("nombres"),
        "persona_primerApellido": persona.get("primerApellido"),
        "persona_segundoApellido": persona.get("segundoApellido"),
        "persona_sexo": persona.get("sexo"),
        "persona_poblacionVulnerableId": poblacion_id,
        "persona_fotoMsFileId": persona.get("fotoMsFileId"),
        "persona_segipFotoMsFileId": persona.get("segipFotoMsFileId"),
    }


def fetch_all_pages(
    session: requests.Session,
    api_url: str = API_URL,
    page_size: int = DEFAULT_PAGE_SIZE,
    max_pages: int = DEFAULT_MAX_PAGES,
    timeout: int = DEFAULT_TIMEOUT,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Fetch all paginated records from the API, returning (items, raw_pages)."""
    seen_ids: set[int] = set()
    items: list[dict[str, Any]] = []
    raw_pages: list[dict[str, Any]] = []

    for page in range(1, max_pages + 1):
        payload = {"size": page_size, "page": page, "where": {}}
        response = session.post(
            api_url,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=timeout,
        )
        response.raise_for_status()
        body = response.json()
        raw_pages.append(body)

        resp_block = body.get("response") or {}
        page_items = resp_block.get("data") or []
        if not page_items:
            break

        added_this_page = 0
        for item in page_items:
            record_id = int(item["id"])
            if record_id not in seen_ids:
                seen_ids.add(record_id)
                items.append(item)
                added_this_page += 1

        pagination = resp_block.get("pagination") or {}
        total = pagination.get("total")
        server_size = int(pagination.get("size") or len(page_items) or page_size)

        if total is not None:
            total_int = int(total)
            if len(seen_ids) >= total_int:
                break
            expected_pages = math.ceil(total_int / max(server_size, 1))
            if page >= expected_pages and added_this_page == 0:
                break
        elif len(page_items) < server_size:
            break

    return items, raw_pages


def load_raw_pages(raw_path: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Load and deduplicate raw API pages from NDJSON or JSON file."""
    if not raw_path.exists():
        raise FileNotFoundError(f"Raw file not found: {raw_path}")

    content = raw_path.read_text(encoding="utf-8").strip()
    if not content:
        return [], []

    parsed_pages: list[dict[str, Any]] = []
    if content.startswith("["):
        loaded = json.loads(content)
        if isinstance(loaded, list):
            parsed_pages = [p for p in loaded if isinstance(p, dict)]
    else:
        for line in content.splitlines():
            line = line.strip()
            if line:
                parsed_pages.append(json.loads(line))

    seen_ids: set[int] = set()
    items: list[dict[str, Any]] = []
    deduped_pages: list[dict[str, Any]] = []

    for page_obj in parsed_pages:
        resp_block = page_obj.get("response")
        if not isinstance(resp_block, dict):
            continue
        page_items = resp_block.get("data") or []
        kept_items: list[dict[str, Any]] = []
        for item in page_items:
            record_id = int(item["id"])
            if record_id not in seen_ids:
                seen_ids.add(record_id)
                items.append(item)
                kept_items.append(item)
        if kept_items:
            clean_page = dict(page_obj)
            clean_resp = dict(resp_block)
            clean_resp["data"] = kept_items
            clean_page["response"] = clean_resp
            deduped_pages.append(clean_page)

    return items, deduped_pages


def load_previous_rows(json_path: Path) -> dict[int, dict[str, Any]]:
    """Load existing flattened records keyed by integer id."""
    if not json_path.exists():
        return {}
    content = json_path.read_text(encoding="utf-8").strip()
    if not content:
        return {}
    data = json.loads(content)
    if not isinstance(data, list):
        return {}
    return {
        int(row["id"]): row for row in data if isinstance(row, dict) and "id" in row
    }


def merge_records(
    fetched_items: list[dict[str, Any]],
    prev_by_id: dict[int, dict[str, Any]],
    run_ts: str,
    preserve_existing_last_seen: bool = False,
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    """Merge fetched records with historical records, tracking active status."""
    merged_by_id: dict[int, dict[str, Any]] = {}
    stats = {"added": 0, "updated": 0, "reactivated": 0, "deactivated": 0}

    for item in fetched_items:
        flat = flatten_record(item)
        record_id = flat["id"]
        prev = prev_by_id.get(record_id)

        if prev is not None:
            first_seen = normalize_timestamp(prev.get("primera_vez_visto"), run_ts)
            if preserve_existing_last_seen and prev.get("ultima_vez_visto"):
                last_seen = normalize_timestamp(prev.get("ultima_vez_visto"), run_ts)
            else:
                last_seen = run_ts
            if prev.get("activo") is False:
                stats["reactivated"] += 1
            else:
                stats["updated"] += 1
        else:
            first_seen = run_ts
            last_seen = run_ts
            stats["added"] += 1

        flat["activo"] = True
        flat["primera_vez_visto"] = first_seen
        flat["ultima_vez_visto"] = last_seen
        merged_by_id[record_id] = flat

    for record_id, prev in prev_by_id.items():
        if record_id in merged_by_id:
            continue
        retained = {col: prev.get(col) for col in COLUMNS}
        retained["id"] = record_id
        retained["activo"] = False
        retained["primera_vez_visto"] = normalize_timestamp(
            prev.get("primera_vez_visto"), run_ts
        )
        retained["ultima_vez_visto"] = normalize_timestamp(
            prev.get("ultima_vez_visto"), run_ts
        )
        merged_by_id[record_id] = retained
        if prev.get("activo") is not False:
            stats["deactivated"] += 1

    ordered = [merged_by_id[k] for k in sorted(merged_by_id)]
    return ordered, stats


def write_outputs(
    data_dir: Path,
    rows: list[dict[str, Any]],
    raw_pages: list[dict[str, Any]] | None = None,
) -> tuple[Path, Path, Path]:
    """Write normalized JSON, CSV, and optional deduplicated raw NDJSON."""
    data_dir.mkdir(parents=True, exist_ok=True)
    json_path = data_dir / "personas-desaparecidas.json"
    csv_path = data_dir / "personas-desaparecidas.csv"
    raw_path = data_dir / "personas-desaparecidas_raw.json"

    json_path.write_text(
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=list(COLUMNS),
            lineterminator="\n",
            extrasaction="ignore",
        )
        writer.writeheader()
        for row in rows:
            csv_row: dict[str, Any] = {}
            for col in COLUMNS:
                val = row.get(col)
                if val is None:
                    csv_row[col] = ""
                elif isinstance(val, bool):
                    csv_row[col] = "true" if val else "false"
                else:
                    csv_row[col] = val
            writer.writerow(csv_row)

    if raw_pages is not None:
        raw_lines = [json.dumps(page, ensure_ascii=False) for page in raw_pages]
        raw_path.write_text(
            ("\n".join(raw_lines) + "\n") if raw_lines else "",
            encoding="utf-8",
        )

    return csv_path, json_path, raw_path


def compute_completeness(rows: list[dict[str, Any]]) -> float:
    """Compute fraction of non-null fields across all rows and canonical columns."""
    if not rows:
        return 1.0
    total_cells = len(rows) * len(COLUMNS)
    non_null = sum(
        1
        for row in rows
        for col in COLUMNS
        if row.get(col) is not None and row.get(col) != ""
    )
    return round(non_null / total_cells, 4)


def _sync_datapackage_dict(
    dp: dict[str, Any],
    data_dir: Path,
    file_stats: dict[str, tuple[int, str]],
    row_count: int,
    completeness: float,
    sync_ts: str,
) -> dict[str, Any]:
    """Update only physical stats in a datapackage mapping without clobbering curated keys."""
    quality = dp.get("quality")
    if not isinstance(quality, dict):
        quality = {}
        dp["quality"] = quality
    quality["row_count"] = row_count
    quality["completeness"] = completeness

    resources = dp.get("resources")
    if isinstance(resources, list):
        for res in resources:
            if not isinstance(res, dict):
                continue
            rel_path = res.get("path")
            if not isinstance(rel_path, str):
                continue
            stat_entry = file_stats.get(rel_path)
            if stat_entry is None:
                candidate = data_dir / rel_path
                if candidate.is_file():
                    stat_entry = (candidate.stat().st_size, sha256_file(candidate))
            if stat_entry is not None:
                size_bytes, digest = stat_entry
                res["bytes"] = size_bytes
                res["bytes_count"] = size_bytes
                res["hash"] = f"sha256:{digest}"
                res["updated_at"] = sync_ts
    return dp


def _split_frontmatter(text: str) -> tuple[dict[str, Any], str] | None:
    """Split YAML frontmatter and markdown body from an OKF markdown file."""
    if not text.startswith("---\n"):
        return None
    end_idx = text.find("\n---\n", 4)
    if end_idx == -1:
        if text.endswith("\n---"):
            end_idx = len(text) - 4
            body = ""
        else:
            return None
    else:
        body = text[end_idx + 5 :]
    frontmatter_raw = text[4:end_idx]
    parsed = yaml.safe_load(frontmatter_raw)
    if not isinstance(parsed, dict):
        return None
    return parsed, body


def _prepend_log_entry(log_path: Path, entry_heading: str, summary_line: str) -> None:
    """Prepend a newest-first date entry to log.md without YAML frontmatter."""
    existing = log_path.read_text(encoding="utf-8") if log_path.exists() else ""
    new_block = f"{entry_heading}\n\n- {summary_line}\n"

    if entry_heading in existing:
        return

    lines = existing.splitlines(keepends=True)
    if lines and lines[0].startswith("# "):
        header = lines[0]
        rest = "".join(lines[1:]).lstrip("\n")
        updated = f"{header}\n{new_block}\n{rest}" if rest else f"{header}\n{new_block}"
    else:
        rest = existing.lstrip("\n")
        updated = f"{new_block}\n{rest}" if rest else new_block
    log_path.write_text(updated, encoding="utf-8")


def sync_okf_metadata(
    data_dir: Path,
    rows: list[dict[str, Any]] | None = None,
    sync_ts: str | None = None,
    script_path: Path | None = None,
    update_log: bool = False,
    change_stats: dict[str, int] | None = None,
) -> None:
    """Sync physical stats in datapackage.yaml, datapackage.json, index.md, and log.md."""
    sync_ts = sync_ts or utc_now_iso()
    script_file = script_path or Path(__file__).resolve()

    if rows is None:
        rows = list(
            load_previous_rows(data_dir / "personas-desaparecidas.json").values()
        )

    row_count = len(rows)
    completeness = compute_completeness(rows)

    file_stats: dict[str, tuple[int, str]] = {}
    for filename in ("personas-desaparecidas.csv", "personas-desaparecidas.json"):
        target = data_dir / filename
        if target.is_file():
            file_stats[filename] = (target.stat().st_size, sha256_file(target))

    dp_yaml_path = data_dir / "datapackage.yaml"
    if dp_yaml_path.is_file():
        dp_yaml = yaml.safe_load(dp_yaml_path.read_text(encoding="utf-8"))
        if isinstance(dp_yaml, dict):
            _sync_datapackage_dict(
                dp_yaml, data_dir, file_stats, row_count, completeness, sync_ts
            )
            dp_yaml_path.write_text(
                yaml.safe_dump(dp_yaml, sort_keys=False, allow_unicode=True),
                encoding="utf-8",
            )

    dp_json_path = data_dir / "datapackage.json"
    if dp_json_path.is_file():
        dp_json = json.loads(dp_json_path.read_text(encoding="utf-8"))
        if isinstance(dp_json, dict):
            _sync_datapackage_dict(
                dp_json, data_dir, file_stats, row_count, completeness, sync_ts
            )
            dp_json_path.write_text(
                json.dumps(dp_json, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

    index_path = data_dir / "index.md"
    if index_path.is_file():
        split = _split_frontmatter(index_path.read_text(encoding="utf-8"))
        if split is not None:
            fm, body = split
            if isinstance(fm.get("generated"), dict):
                fm["generated"]["at"] = sync_ts
            lineage = fm.get("lineage")
            if isinstance(lineage, dict):
                lineage["updated_at"] = sync_ts
                transforms = lineage.get("transformations")
                if (
                    isinstance(transforms, list)
                    and transforms
                    and isinstance(transforms[0], dict)
                    and script_file.is_file()
                ):
                    transforms[0]["hash"] = f"sha256:{sha256_file(script_file)}"
            dumped_fm = yaml.safe_dump(fm, sort_keys=False, allow_unicode=True).rstrip(
                "\n"
            )
            index_path.write_text(f"---\n{dumped_fm}\n---\n{body}", encoding="utf-8")

    if update_log:
        log_path = data_dir / "log.md"
        if log_path.is_file():
            stats = change_stats or {}
            changed = any(
                stats.get(k, 0) > 0 for k in ("added", "reactivated", "deactivated")
            )
            if changed:
                date_str = sync_ts[:10]
                active_count = sum(1 for r in rows if r.get("activo") is True)
                summary = (
                    f"Actualización automática: {row_count} registros totales "
                    f"({active_count} activos), +{stats.get('added', 0)} nuevos, "
                    f"{stats.get('reactivated', 0)} reactivados, "
                    f"{stats.get('deactivated', 0)} retirados (`activo=false`)."
                )
                _prepend_log_entry(log_path, f"## {date_str}", summary)


def run_probe(
    timeout: int = 15,
    proxy: str | None = None,
) -> int:
    """Probe live portal HTML, API page 1, and sample photo URL without mutating files."""
    candidates = iter_candidate_proxies(proxy)
    report: dict[str, Any] = {}

    for candidate in candidates:
        probe_retries = 4 if candidate else 1
        session = build_session(
            proxy=candidate if candidate is not None else "",
            retries=probe_retries,
            backoff_factor=0.5,
        )
        attempt_report: dict[str, Any] = {}
        if candidate:
            attempt_report["proxy"] = redact_proxy_url(candidate)

        try:
            portal_resp = session.get(PORTAL_URL, timeout=timeout)
            attempt_report["portal"] = {
                "url": PORTAL_URL,
                "status_code": portal_resp.status_code,
                "content_type": portal_resp.headers.get("Content-Type"),
                "bytes": len(portal_resp.content),
            }
        except requests.exceptions.ConnectTimeout as exc:
            attempt_report["portal"] = {
                "url": PORTAL_URL,
                "error": str(exc),
                "hint": GEO_BLOCK_HINT,
            }
        except requests.RequestException as exc:
            attempt_report["portal"] = {"url": PORTAL_URL, "error": str(exc)}

        sample_photo_id: str | None = None
        try:
            api_resp = session.post(
                API_URL,
                json={"size": DEFAULT_PAGE_SIZE, "page": 1, "where": {}},
                headers={"Content-Type": "application/json"},
                timeout=timeout,
            )
            api_json = api_resp.json() if api_resp.ok else {}
            resp_block = api_json.get("response") or {}
            data = resp_block.get("data") or []
            if data and isinstance(data[0], dict):
                sample_photo_id = data[0].get("fotografiaMsFileId")
            attempt_report["api"] = {
                "url": API_URL,
                "status_code": api_resp.status_code,
                "pagination": resp_block.get("pagination"),
                "page_1_count": len(data),
                "sample_keys": sorted(data[0].keys()) if data else [],
            }
        except requests.exceptions.ConnectTimeout as exc:
            attempt_report["api"] = {
                "url": API_URL,
                "error": str(exc),
                "hint": GEO_BLOCK_HINT,
            }
        except (requests.RequestException, ValueError) as exc:
            attempt_report["api"] = {"url": API_URL, "error": str(exc)}

        if sample_photo_id:
            photo_url = f"{FILES_BASE_URL}/{sample_photo_id}"
            try:
                photo_resp = session.head(photo_url, timeout=timeout, allow_redirects=True)
                attempt_report["sample_photo"] = {
                    "url": photo_url,
                    "status_code": photo_resp.status_code,
                    "content_type": photo_resp.headers.get("Content-Type"),
                    "content_length": photo_resp.headers.get("Content-Length"),
                }
            except requests.RequestException as exc:
                attempt_report["sample_photo"] = {"url": photo_url, "error": str(exc)}

        report = attempt_report
        if "error" not in report.get("api", {}):
            break

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if "error" not in report.get("api", {}) else 1


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Extract Personas Desaparecidas dataset and sync OKF metadata."
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--from-raw",
        action="store_true",
        help="Rebuild CSV/JSON from local personas-desaparecidas_raw.json without network.",
    )
    mode.add_argument(
        "--probe",
        action="store_true",
        help="Probe live portal HTML, API page 1, and sample photo URL without mutating files.",
    )
    mode.add_argument(
        "--sync-only",
        action="store_true",
        help="Only synchronize OKF metadata files from existing CSV/JSON outputs.",
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=DEFAULT_DATA_DIR,
        help="Target dataset directory (default: data/endpoint_personas-desaparecidas).",
    )
    parser.add_argument(
        "--page-size",
        type=int,
        default=DEFAULT_PAGE_SIZE,
        help="Requested page size for live API pagination (default: 50).",
    )
    parser.add_argument(
        "--max-pages",
        type=int,
        default=DEFAULT_MAX_PAGES,
        help="Safety cap on number of API pages fetched (default: 200).",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=None,
        help="HTTP timeout in seconds (default: 30 for extraction, 15 for --probe).",
    )
    parser.add_argument(
        "--proxy",
        type=str,
        default=None,
        help="Optional HTTP/HTTPS/SOCKS proxy URL or comma-separated list (overrides MP_PROXY_URL).",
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
    data_dir: Path = args.data_dir

    if args.probe:
        probe_timeout = args.timeout if args.timeout is not None else 15
        return run_probe(timeout=probe_timeout, proxy=args.proxy)

    run_ts = utc_now_iso()

    if args.sync_only:
        sync_okf_metadata(
            data_dir=data_dir,
            sync_ts=run_ts,
            update_log=args.update_log,
        )
        return 0

    prev_by_id = load_previous_rows(data_dir / "personas-desaparecidas.json")

    if args.from_raw:
        fetched_items, raw_pages = load_raw_pages(
            data_dir / "personas-desaparecidas_raw.json"
        )
        rows, change_stats = merge_records(
            fetched_items,
            prev_by_id,
            run_ts=run_ts,
            preserve_existing_last_seen=True,
        )
    else:
        candidates = iter_candidate_proxies(args.proxy)
        effective_timeout = args.timeout if args.timeout is not None else DEFAULT_TIMEOUT
        fetched_items = []
        raw_pages = []
        for idx, candidate in enumerate(candidates):
            session = build_session(proxy=candidate if candidate is not None else "")
            try:
                fetched_items, raw_pages = fetch_all_pages(
                    session=session,
                    page_size=args.page_size,
                    max_pages=args.max_pages,
                    timeout=effective_timeout,
                )
                break
            except requests.exceptions.ConnectTimeout as exc:
                if idx + 1 < len(candidates):
                    print(
                        f"[WARN] Fetch failed via {redact_proxy_url(candidate) or 'direct'}: {exc}. "
                        "Trying next proxy...",
                        file=sys.stderr,
                    )
                    continue
                print(f"[ERROR] {exc}\n[HINT] {GEO_BLOCK_HINT}", file=sys.stderr)
                return 1
            except requests.RequestException as exc:
                if idx + 1 < len(candidates):
                    print(
                        f"[WARN] Fetch failed via {redact_proxy_url(candidate) or 'direct'}: {exc}. "
                        "Trying next proxy...",
                        file=sys.stderr,
                    )
                    continue
                raise
        rows, change_stats = merge_records(
            fetched_items,
            prev_by_id,
            run_ts=run_ts,
            preserve_existing_last_seen=False,
        )

    csv_path, json_path, raw_path = write_outputs(data_dir, rows, raw_pages=raw_pages)

    if not args.no_sync_metadata:
        sync_okf_metadata(
            data_dir=data_dir,
            rows=rows,
            sync_ts=run_ts,
            update_log=args.update_log,
            change_stats=change_stats,
        )

    print(
        json.dumps(
            {
                "rows": len(rows),
                "active": sum(1 for r in rows if r["activo"]),
                "inactive": sum(1 for r in rows if not r["activo"]),
                "changes": change_stats,
                "csv": str(csv_path),
                "json": str(json_path),
                "raw": str(raw_path),
                "csv_sha256": sha256_file(csv_path),
                "json_sha256": sha256_file(json_path),
                "script_sha256": sha256_file(Path(__file__).resolve()),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
