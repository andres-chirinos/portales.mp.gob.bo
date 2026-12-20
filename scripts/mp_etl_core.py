"""Reusable ETL, pagination, checkpointing, and OKF metadata sync core."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import os
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Sequence
from zoneinfo import ZoneInfo

import requests
import yaml
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

LA_PAZ_TZ = ZoneInfo("America/La_Paz")
DEFAULT_PAGE_SIZE = 50
DEFAULT_TIMEOUT = 30
GEO_BLOCK_HINT = (
    "Connection timed out reaching MP/Fiscalia Bolivia servers (mp.gob.bo / fiscalia.gob.bo). "
    "These hosts drop connections from non-Bolivian/cloud IPs. Run on a self-hosted runner "
    "in Bolivia or configure MP_PROXY_URL / --proxy with a Bolivian proxy."
)


@dataclass
class FetchResult:
    """Result returned by paginated API extraction."""

    items: list[dict[str, Any]]
    raw_pages: list[dict[str, Any]]
    completed_full_scan: bool
    pages_fetched: int
    last_page: int
    stopped_reason: str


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
    """Convert an ISO timestamp string (assuming America/La_Paz if naive) to UTC Z."""
    if not value:
        return fallback
    text = str(value).strip()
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


def _write_checkpoint(
    checkpoint_file: Path,
    next_page: int,
    items: list[dict[str, Any]],
) -> None:
    """Persist resumable pagination state atomically."""
    checkpoint_file.parent.mkdir(parents=True, exist_ok=True)
    payload = {"next_page": next_page, "items": items}
    tmp_path = checkpoint_file.with_suffix(checkpoint_file.suffix + ".tmp")
    tmp_path.write_text(
        json.dumps(payload, ensure_ascii=False),
        encoding="utf-8",
    )
    tmp_path.replace(checkpoint_file)


def fetch_all_pages(
    session: requests.Session,
    api_url: str,
    pk_fn: Callable[[dict[str, Any]], Any],
    page_size: int = DEFAULT_PAGE_SIZE,
    max_pages: int | None = None,
    start_page: int | None = None,
    timeout: int = DEFAULT_TIMEOUT,
    known_pks: set[Any] | None = None,
    stop_after_seen_pages: int | None = None,
    checkpoint_file: Path | None = None,
    checkpoint_every: int = 10,
) -> FetchResult:
    """Fetch paginated POST API records with server-size awareness, seen-page stop, and resume."""
    items: list[dict[str, Any]] = []
    seen_pks: set[Any] = set()
    resumed_from_ckpt = False

    if checkpoint_file is not None and checkpoint_file.is_file():
        ckpt = json.loads(checkpoint_file.read_text(encoding="utf-8"))
        for item in ckpt.get("items") or []:
            pk = pk_fn(item)
            if pk not in seen_pks:
                seen_pks.add(pk)
                items.append(item)
        if start_page is None:
            start_page = int(ckpt.get("next_page", 1))
        resumed_from_ckpt = True

    effective_start = 1 if start_page is None else max(1, int(start_page))
    raw_pages: list[dict[str, Any]] = []
    pages_fetched = 0
    consecutive_seen_pages = 0
    page = effective_start
    last_page = effective_start - 1
    completed_full_scan = False
    stopped_reason = "completed"

    while True:
        if max_pages is not None and pages_fetched >= max_pages:
            stopped_reason = "max_pages"
            if checkpoint_file is not None:
                _write_checkpoint(checkpoint_file, page, items)
            break

        try:
            response = session.post(
                api_url,
                json={"size": page_size, "page": page, "where": {}},
                headers={"Content-Type": "application/json"},
                timeout=timeout,
            )
            response.raise_for_status()
            body = response.json()
        except Exception:
            if checkpoint_file is not None:
                _write_checkpoint(checkpoint_file, page, items)
            raise

        raw_pages.append(body)
        pages_fetched += 1
        last_page = page

        resp_block = body.get("response") or {}
        page_items = resp_block.get("data") or []
        if not page_items:
            stopped_reason = "empty_data"
            completed_full_scan = effective_start == 1 or resumed_from_ckpt
            if checkpoint_file is not None and checkpoint_file.exists():
                checkpoint_file.unlink()
            break

        page_has_new_vs_known = False
        for item in page_items:
            pk = pk_fn(item)
            if known_pks is None or pk not in known_pks:
                page_has_new_vs_known = True
            if pk not in seen_pks:
                seen_pks.add(pk)
                items.append(item)

        if stop_after_seen_pages is not None and known_pks:
            if not page_has_new_vs_known:
                consecutive_seen_pages += 1
            else:
                consecutive_seen_pages = 0
            if consecutive_seen_pages >= stop_after_seen_pages:
                stopped_reason = "stop_after_seen_pages"
                completed_full_scan = False
                if checkpoint_file is not None and checkpoint_file.exists():
                    checkpoint_file.unlink()
                break

        pagination = resp_block.get("pagination") or {}
        total = pagination.get("total")
        server_size = int(pagination.get("size") or len(page_items) or page_size)

        if total is not None:
            total_int = int(total)
            expected_pages = math.ceil(total_int / max(server_size, 1))
            if page >= expected_pages:
                stopped_reason = "end_of_total"
                completed_full_scan = effective_start == 1 or resumed_from_ckpt
                if checkpoint_file is not None and checkpoint_file.exists():
                    checkpoint_file.unlink()
                break
        elif len(page_items) < server_size:
            stopped_reason = "short_page"
            completed_full_scan = effective_start == 1 or resumed_from_ckpt
            if checkpoint_file is not None and checkpoint_file.exists():
                checkpoint_file.unlink()
            break

        if checkpoint_file is not None and pages_fetched % max(1, checkpoint_every) == 0:
            _write_checkpoint(checkpoint_file, page + 1, items)

        page += 1

    return FetchResult(
        items=items,
        raw_pages=raw_pages,
        completed_full_scan=completed_full_scan,
        pages_fetched=pages_fetched,
        last_page=last_page,
        stopped_reason=stopped_reason,
    )


def load_raw_pages(
    raw_path: Path,
    pk_fn: Callable[[dict[str, Any]], Any],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Load and deduplicate raw API pages from NDJSON or JSON array file."""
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

    seen_pks: set[Any] = set()
    items: list[dict[str, Any]] = []
    deduped_pages: list[dict[str, Any]] = []

    for page_obj in parsed_pages:
        resp_block = page_obj.get("response")
        if not isinstance(resp_block, dict):
            continue
        page_items = resp_block.get("data") or []
        kept_items: list[dict[str, Any]] = []
        for item in page_items:
            pk = pk_fn(item)
            if pk not in seen_pks:
                seen_pks.add(pk)
                items.append(item)
                kept_items.append(item)
        if kept_items:
            clean_page = dict(page_obj)
            clean_resp = dict(resp_block)
            clean_resp["data"] = kept_items
            clean_page["response"] = clean_resp
            deduped_pages.append(clean_page)

    return items, deduped_pages


def merge_records(
    fetched_items: list[dict[str, Any]],
    prev_by_pk: dict[Any, dict[str, Any]],
    run_ts: str,
    flatten_fn: Callable[[dict[str, Any]], dict[str, Any]],
    pk_col: str,
    columns: Sequence[str],
    preserve_existing_last_seen: bool = False,
    deactivate_missing: bool = True,
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    """Merge fetched records with historical records, tracking active status and timestamps."""
    merged_by_pk: dict[Any, dict[str, Any]] = {}
    stats = {"added": 0, "updated": 0, "reactivated": 0, "deactivated": 0}

    for item in fetched_items:
        flat = flatten_fn(item)
        pk = flat[pk_col]
        prev = prev_by_pk.get(pk)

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
        merged_by_pk[pk] = flat

    for pk, prev in prev_by_pk.items():
        if pk in merged_by_pk:
            continue
        retained = {col: prev.get(col) for col in columns}
        retained[pk_col] = pk
        retained["primera_vez_visto"] = normalize_timestamp(
            prev.get("primera_vez_visto"), run_ts
        )
        retained["ultima_vez_visto"] = normalize_timestamp(
            prev.get("ultima_vez_visto"), run_ts
        )
        if deactivate_missing:
            retained["activo"] = False
            if prev.get("activo") is not False:
                stats["deactivated"] += 1
        else:
            retained["activo"] = True if prev.get("activo") is None else bool(prev.get("activo"))
        merged_by_pk[pk] = retained

    ordered = [merged_by_pk[k] for k in sorted(merged_by_pk)]
    return ordered, stats


def _serialize_csv_value(val: Any, is_json_col: bool = False) -> Any:
    """Format a Python value for canonical UTF-8 CSV output."""
    if val is None:
        return ""
    if isinstance(val, bool):
        return "true" if val else "false"
    if is_json_col or isinstance(val, (list, dict)):
        return json.dumps(val, ensure_ascii=False, separators=(",", ":"))
    return val


def write_csv(
    csv_path: Path,
    rows: list[dict[str, Any]],
    columns: Sequence[str],
    json_cols: Sequence[str] = (),
) -> Path:
    """Write normalized rows to a UTF-8 CSV file."""
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    json_col_set = set(json_cols)
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=list(columns),
            lineterminator="\n",
            extrasaction="ignore",
        )
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    col: _serialize_csv_value(row.get(col), col in json_col_set)
                    for col in columns
                }
            )
    return csv_path


def write_partitioned_csvs(
    data_dir: Path,
    prefix: str,
    rows: list[dict[str, Any]],
    columns: Sequence[str],
    partition_fn: Callable[[dict[str, Any]], str],
    json_cols: Sequence[str] = (),
) -> list[Path]:
    """Group rows by partition key and write `{prefix}_{partition}.csv` files."""
    grouped: dict[str, list[dict[str, Any]]] = {}
    for row in rows:
        key = partition_fn(row)
        grouped.setdefault(key, []).append(row)

    written: list[Path] = []
    for key in sorted(grouped):
        out_path = data_dir / f"{prefix}_{key}.csv"
        write_csv(out_path, grouped[key], columns, json_cols=json_cols)
        written.append(out_path)
    return written


def write_json(json_path: Path, rows: list[dict[str, Any]]) -> Path:
    """Write normalized rows as formatted JSON."""
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return json_path


def write_raw_ndjson(raw_path: Path, raw_pages: list[dict[str, Any]]) -> Path:
    """Write deduplicated raw API pages as NDJSON."""
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    raw_lines = [json.dumps(page, ensure_ascii=False) for page in raw_pages]
    raw_path.write_text(
        ("\n".join(raw_lines) + "\n") if raw_lines else "",
        encoding="utf-8",
    )
    return raw_path


def compute_completeness(
    rows: list[dict[str, Any]],
    columns: Sequence[str],
) -> float:
    """Compute fraction of non-null fields across all rows and canonical columns."""
    if not rows or not columns:
        return 1.0
    total_cells = len(rows) * len(columns)
    non_null = sum(
        1
        for row in rows
        for col in columns
        if row.get(col) is not None and row.get(col) != ""
    )
    return round(non_null / total_cells, 4)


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


def update_log_md(
    log_path: Path,
    sync_ts: str,
    row_count: int,
    active_count: int,
    change_stats: dict[str, int] | None = None,
) -> bool:
    """Prepend a newest-first date entry to log.md when records changed."""
    if not log_path.is_file():
        return False
    stats = change_stats or {}
    if not any(stats.get(k, 0) > 0 for k in ("added", "reactivated", "deactivated")):
        return False

    date_str = sync_ts[:10]
    entry_heading = f"## {date_str}"
    existing = log_path.read_text(encoding="utf-8")
    if entry_heading in existing:
        return False

    summary_line = (
        f"Actualización automática: {row_count} registros totales "
        f"({active_count} activos), +{stats.get('added', 0)} nuevos, "
        f"{stats.get('reactivated', 0)} reactivados, "
        f"{stats.get('deactivated', 0)} retirados (`activo=false`)."
    )
    new_block = f"{entry_heading}\n\n- {summary_line}\n"
    lines = existing.splitlines(keepends=True)
    if lines and lines[0].startswith("# "):
        header = lines[0]
        rest = "".join(lines[1:]).lstrip("\n")
        updated = f"{header}\n{new_block}\n{rest}" if rest else f"{header}\n{new_block}"
    else:
        rest = existing.lstrip("\n")
        updated = f"{new_block}\n{rest}" if rest else new_block
    log_path.write_text(updated, encoding="utf-8")
    return True


def _update_resource_stats(
    res: dict[str, Any],
    size_bytes: int,
    digest: str,
    sync_ts: str,
) -> None:
    """Update physical size/hash/timestamp fields on a Frictionless resource dict."""
    res["bytes"] = size_bytes
    res["bytes_count"] = size_bytes
    res["hash"] = f"sha256:{digest}"
    if "hash_sha256" in res:
        res["hash_sha256"] = f"sha256:{digest}"
    res["updated_at"] = sync_ts


def _sync_datapackage_dict(
    dp: dict[str, Any],
    data_dir: Path,
    row_count: int,
    completeness: float,
    sync_ts: str,
    partition_glob: str | None = None,
) -> dict[str, Any]:
    """Update physical stats in a datapackage mapping without clobbering curated keys."""
    quality = dp.get("quality")
    if not isinstance(quality, dict):
        quality = {}
        dp["quality"] = quality
    quality["row_count"] = row_count
    quality["completeness"] = completeness

    resources = dp.get("resources")
    if not isinstance(resources, list):
        return dp

    seen_paths: set[str] = set()
    csv_template: dict[str, Any] | None = None

    for res in resources:
        if not isinstance(res, dict):
            continue
        rel_path = res.get("path")
        if not isinstance(rel_path, str):
            continue
        seen_paths.add(rel_path)
        if csv_template is None and (
            res.get("format") == "csv" or rel_path.endswith(".csv")
        ):
            csv_template = res
        candidate = data_dir / rel_path
        if candidate.is_file():
            _update_resource_stats(
                res, candidate.stat().st_size, sha256_file(candidate), sync_ts
            )

    if partition_glob and csv_template is not None:
        for part_file in sorted(data_dir.glob(partition_glob)):
            if not part_file.is_file():
                continue
            rel_name = part_file.name
            if rel_name in seen_paths:
                continue
            cloned = json.loads(json.dumps(csv_template))
            stem_slug = part_file.stem.replace("-", "_")
            cloned["name"] = stem_slug
            cloned["path"] = rel_name
            if "title" in cloned:
                base_title = str(cloned["title"]).split(" (")[0]
                cloned["title"] = f"{base_title} ({part_file.stem})"
            _update_resource_stats(
                cloned, part_file.stat().st_size, sha256_file(part_file), sync_ts
            )
            resources.append(cloned)
            seen_paths.add(rel_name)

    return dp


def sync_okf_metadata(
    data_dir: Path,
    rows: list[dict[str, Any]],
    columns: Sequence[str],
    sync_ts: str | None = None,
    script_path: Path | None = None,
    update_log: bool = False,
    change_stats: dict[str, int] | None = None,
    partition_glob: str | None = None,
) -> None:
    """Sync physical stats in datapackage.yaml, datapackage.json, index.md, and log.md."""
    sync_ts = sync_ts or utc_now_iso()
    row_count = len(rows)
    completeness = compute_completeness(rows, columns)

    dp_yaml_path = data_dir / "datapackage.yaml"
    if dp_yaml_path.is_file():
        dp_yaml = yaml.safe_load(dp_yaml_path.read_text(encoding="utf-8"))
        if isinstance(dp_yaml, dict):
            _sync_datapackage_dict(
                dp_yaml,
                data_dir,
                row_count,
                completeness,
                sync_ts,
                partition_glob=partition_glob,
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
                dp_json,
                data_dir,
                row_count,
                completeness,
                sync_ts,
                partition_glob=partition_glob,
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
                    and script_path is not None
                    and script_path.is_file()
                ):
                    transforms[0]["hash"] = f"sha256:{sha256_file(script_path)}"
            dumped_fm = yaml.safe_dump(fm, sort_keys=False, allow_unicode=True).rstrip(
                "\n"
            )
            index_path.write_text(f"---\n{dumped_fm}\n---\n{body}", encoding="utf-8")

    if update_log:
        active_count = sum(1 for r in rows if r.get("activo") is True)
        update_log_md(
            data_dir / "log.md",
            sync_ts=sync_ts,
            row_count=row_count,
            active_count=active_count,
            change_stats=change_stats,
        )
