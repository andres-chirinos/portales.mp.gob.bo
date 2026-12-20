"""Extractor and OKF metadata synchronizer for the MP Datasets portal."""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import math
import os
import re
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests
import yaml
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

PORTAL_URL = "https://portales.mp.gob.bo/datasets"
LIST_API_URL = "https://web-api.fiscalia.gob.bo/v1/publico/datasets/list"
DETAIL_API_BASE = "https://web-api.fiscalia.gob.bo/v1/publico/datasets"
FILES_BASE_URL = "https://files.mp.gob.bo/v1/file/download"

DEFAULT_PAGE_SIZE = 100
DEFAULT_MAX_PAGES = 50
DEFAULT_TIMEOUT = 60
DEFAULT_FORMATS = ("csv",)
ALL_FORMATS = ("csv", "json", "xml")
MAX_GITHUB_RECOMMENDED_BYTES = 100 * 1024 * 1024

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA_ROOT = REPO_ROOT / "data"

# Preserve legacy local folder names when already present on disk.
DATASET_DIR_ALIASES: dict[str, str] = {
    "casos-cerrados-2025": "casos-cerrados--2025",
}

_DATETIME_DMY_RE = re.compile(r"^\d{2}-\d{2}-\d{4} \d{2}:\d{2}:\d{2}$")
_DATE_SLASH_RE = re.compile(r"^\d{1,2}/\d{1,2}/\d{4}$")
_HTML_TAG_RE = re.compile(r"<[^>]+>")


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


def slugify_name(value: str) -> str:
    """Normalize a dataset title or URL into a clean lowercase slug."""
    cleaned = re.sub(r"[^a-z0-9._-]+", "-", value.strip().lower())
    cleaned = re.sub(r"-{2,}", "-", cleaned).strip("-")
    return cleaned or "dataset"


def resource_slug(filename: str) -> str:
    """Convert an arbitrary filename into a valid Frictionless resource name."""
    cleaned = re.sub(r"[^a-z0-9._]+", "_", filename.strip().lower())
    cleaned = re.sub(r"_{2,}", "_", cleaned).strip("_.-")
    return cleaned or "resource"


def strip_html(text: str | None) -> str:
    """Remove HTML markup and collapse whitespace."""
    if not text:
        return ""
    unescaped = html.unescape(text)
    without_tags = _HTML_TAG_RE.sub(" ", unescaped)
    return " ".join(without_tags.split())


def parse_formats(formats_arg: str) -> set[str]:
    """Parse comma-separated format filter into normalized extensions."""
    tokens = [tok.strip().lower() for tok in formats_arg.split(",") if tok.strip()]
    if not tokens:
        return set(DEFAULT_FORMATS)
    if "all" in tokens:
        return set(ALL_FORMATS)
    return set(tokens)


def resolve_dataset_dir(dataset_url: str, data_root: Path = DEFAULT_DATA_ROOT) -> Path:
    """Resolve target directory, honoring existing legacy folder aliases."""
    clean_slug = slugify_name(dataset_url)
    alias = DATASET_DIR_ALIASES.get(clean_slug)
    if alias:
        alias_dir = data_root / alias
        if alias_dir.is_dir():
            return alias_dir
    return data_root / clean_slug


def normalize_filter_tokens(dataset_filter: str | None) -> set[str]:
    """Expand dataset filter tokens to match both clean slugs and legacy aliases."""
    if not dataset_filter:
        return set()
    raw_tokens = {
        tok.strip().lower() for tok in dataset_filter.split(",") if tok.strip()
    }
    expanded = set(raw_tokens)
    for slug, alias in DATASET_DIR_ALIASES.items():
        if slug in raw_tokens or alias in raw_tokens:
            expanded.add(slug)
            expanded.add(alias)
    return expanded


GEO_BLOCK_HINT = (
    "Connection timed out reaching MP/Fiscalia Bolivia servers (mp.gob.bo / fiscalia.gob.bo). "
    "These hosts drop connections from non-Bolivian/cloud IPs. Run on a self-hosted runner "
    "in Bolivia or configure MP_PROXY_URL / --proxy with a Bolivian proxy."
)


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


def fetch_dataset_list(
    session: requests.Session,
    list_url: str = LIST_API_URL,
    page_size: int = DEFAULT_PAGE_SIZE,
    max_pages: int = DEFAULT_MAX_PAGES,
    timeout: int = DEFAULT_TIMEOUT,
) -> list[dict[str, Any]]:
    """Fetch paginated dataset entries from the MP Datasets catalog API."""
    seen_urls: set[str] = set()
    datasets: list[dict[str, Any]] = []

    for page in range(1, max_pages + 1):
        payload = {
            "size": page_size,
            "page": page,
            "orderBy": "id",
            "orderDirection": "desc",
            "where": {},
            "select": {"id": True},
        }
        response = session.post(
            list_url,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=timeout,
        )
        response.raise_for_status()
        body = response.json()
        resp_block = body.get("response") or {}
        page_items = resp_block.get("data") or []
        if not page_items:
            break

        added = 0
        for item in page_items:
            slug = str(item.get("url") or item.get("id") or "")
            if slug and slug not in seen_urls:
                seen_urls.add(slug)
                datasets.append(item)
                added += 1

        pagination = resp_block.get("pagination") or {}
        total = pagination.get("total")
        server_size = int(pagination.get("size") or len(page_items) or page_size)
        if total is not None:
            total_int = int(total)
            if len(seen_urls) >= total_int:
                break
            expected_pages = math.ceil(total_int / max(server_size, 1))
            if page >= expected_pages and added == 0:
                break
        elif len(page_items) < server_size:
            break

    return datasets


def fetch_dataset_detail(
    session: requests.Session,
    dataset_url: str,
    detail_base_url: str = DETAIL_API_BASE,
    timeout: int = DEFAULT_TIMEOUT,
) -> dict[str, Any] | None:
    """Fetch dataset metadata; return None with warning on HTTP 422."""
    url = f"{detail_base_url.rstrip('/')}/{dataset_url}"
    response = session.get(url, timeout=timeout)
    if response.status_code == 422:
        print(
            f"[WARN] Skipping '{dataset_url}': HTTP 422 Unprocessable Entity ({url})",
            file=sys.stderr,
        )
        return None
    response.raise_for_status()
    body = response.json()
    data = (body.get("response") or {}).get("data")
    if not isinstance(data, dict):
        return None
    return data


def _stream_download_atomic(
    session: requests.Session,
    file_url: str,
    dest_path: Path,
    timeout: int = DEFAULT_TIMEOUT,
) -> tuple[int, str]:
    """Stream a file download to a temporary file and atomically replace dest_path."""
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        prefix=f".{dest_path.name}.",
        suffix=".tmp",
        dir=str(dest_path.parent),
    )
    tmp_path = Path(tmp_name)
    os.close(fd)
    digest = hashlib.sha256()
    total_bytes = 0
    try:
        with session.get(file_url, stream=True, timeout=timeout) as resp:
            resp.raise_for_status()
            with tmp_path.open("wb") as handle:
                for chunk in resp.iter_content(chunk_size=65536):
                    if not chunk:
                        continue
                    handle.write(chunk)
                    digest.update(chunk)
                    total_bytes += len(chunk)
        os.replace(tmp_path, dest_path)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink()
        raise
    return total_bytes, digest.hexdigest()


def download_dataset_files(
    session: requests.Session,
    meta: dict[str, Any],
    dataset_dir: Path,
    formats: set[str],
    force: bool = False,
    files_base_url: str = FILES_BASE_URL,
    timeout: int = DEFAULT_TIMEOUT,
) -> list[dict[str, Any]]:
    """Download matching format artifacts for a dataset using size-aware refresh."""
    results: list[dict[str, Any]] = []
    for archivo in meta.get("archivos") or []:
        filename = str(archivo.get("fileName") or "").strip()
        if not filename:
            continue
        ext = str(
            archivo.get("extension") or Path(filename).suffix.lstrip(".")
        ).lower()
        if ext not in formats:
            continue

        dest_path = dataset_dir / filename
        raw_size = archivo.get("size")
        upstream_size = int(raw_size) if raw_size is not None else None
        prev_hash = sha256_file(dest_path) if dest_path.is_file() else None

        if (
            not force
            and dest_path.is_file()
            and upstream_size is not None
            and dest_path.stat().st_size == upstream_size
        ):
            results.append(
                {
                    "fileName": filename,
                    "format": ext,
                    "status": "skipped_unchanged",
                    "bytes": upstream_size,
                    "sha256": prev_hash,
                    "changed": False,
                }
            )
            continue

        file_url = f"{files_base_url.rstrip('/')}/{archivo['url']}"
        downloaded_bytes, new_hash = _stream_download_atomic(
            session=session,
            file_url=file_url,
            dest_path=dest_path,
            timeout=timeout,
        )
        results.append(
            {
                "fileName": filename,
                "format": ext,
                "status": "downloaded",
                "bytes": downloaded_bytes,
                "sha256": new_hash,
                "changed": prev_hash != new_hash,
            }
        )
    return results


def compute_csv_stats(csv_path: Path, sample_limit: int = 200) -> dict[str, Any]:
    """Compute physical file stats, row count, completeness, and column samples."""
    size_bytes = csv_path.stat().st_size
    digest = sha256_file(csv_path)

    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        try:
            headers = next(reader)
        except StopIteration:
            return {
                "bytes": size_bytes,
                "sha256": digest,
                "row_count": 0,
                "headers": [],
                "completeness": 1.0,
                "samples": {},
            }

        row_count = 0
        non_null_cells = 0
        col_count = len(headers)
        samples: dict[str, list[str]] = {col: [] for col in headers}

        for row in reader:
            row_count += 1
            for idx, col in enumerate(headers):
                val = row[idx] if idx < len(row) else ""
                if val != "":
                    non_null_cells += 1
                    col_samples = samples[col]
                    if len(col_samples) < sample_limit:
                        col_samples.append(val)

    total_cells = row_count * col_count
    completeness = round(non_null_cells / total_cells, 4) if total_cells > 0 else 1.0
    return {
        "bytes": size_bytes,
        "sha256": digest,
        "row_count": row_count,
        "headers": headers,
        "completeness": completeness,
        "samples": samples,
    }


def _all_int(values: list[str]) -> bool:
    if not values:
        return False
    try:
        for val in values:
            int(val)
        return True
    except ValueError:
        return False


def _all_float(values: list[str]) -> bool:
    if not values:
        return False
    try:
        for val in values:
            float(val)
        return True
    except ValueError:
        return False


def infer_frictionless_field(
    col_name: str,
    api_col_meta: dict[str, Any] | None,
    samples: list[str],
) -> dict[str, Any]:
    """Map API column metadata and CSV samples to a valid Frictionless field."""
    raw_type = str((api_col_meta or {}).get("tipoDato") or "string").lower()
    description = strip_html((api_col_meta or {}).get("descripcion"))

    field: dict[str, Any] = {"name": col_name, "type": "string"}
    if description:
        field["description"] = description

    if raw_type in {"integer", "int"}:
        field["type"] = "integer"
    elif raw_type in {"number", "float", "decimal"}:
        if _all_int(samples) or any(
            col_name.endswith(suffix)
            for suffix in ("_gestion", "_mes", "_dia", "_dia_semana", "_hora", "_edad")
        ):
            field["type"] = "integer"
        else:
            field["type"] = "number"
    elif raw_type == "boolean":
        field["type"] = "boolean"
    elif samples and all(_DATETIME_DMY_RE.match(val) for val in samples):
        field["type"] = "datetime"
        field["format"] = "%d-%m-%Y %H:%M:%S"
    elif samples and all(_DATE_SLASH_RE.match(val) for val in samples):
        field["type"] = "date"
        field["format"] = "%d/%m/%Y"
    elif any(tag in col_name for tag in ("latitud", "longitud")) and _all_float(
        samples
    ):
        field["type"] = "number"

    return field


def scaffold_datapackage(
    dataset_dir: Path,
    slug: str,
    meta: dict[str, Any],
    csv_path: Path,
    csv_stats: dict[str, Any],
    sync_ts: str,
) -> dict[str, Any]:
    """Build and write Frictionless-valid datapackage.{yaml,json} for a new dataset."""
    api_cols = {
        col["nombreColumn"]: col
        for col in (meta.get("datasetColumns") or [])
        if isinstance(col, dict) and col.get("nombreColumn")
    }
    headers: list[str] = csv_stats["headers"]
    samples: dict[str, list[str]] = csv_stats["samples"]

    fields = [
        infer_frictionless_field(col, api_cols.get(col), samples.get(col, []))
        for col in headers
    ]

    keywords = [
        str(tag).strip() for tag in (meta.get("tags") or []) if str(tag).strip()
    ]
    title = str(meta.get("nombre") or slug).strip()
    description = strip_html(meta.get("descripcion")) or f"Dataset {title}."
    source_url = f"{PORTAL_URL}/{meta.get('url', slug)}"

    descriptor: dict[str, Any] = {
        "profile": "data-package",
        "name": slug,
        "title": title,
        "description": description,
        "version": "1.0.0",
        "license": "CC0-1.0",
        "keywords": keywords,
        "sources": [{"title": str(meta.get("fuente") or "Ministerio Público"), "path": source_url}],
        "spatial": {"country": "BO", "granularity": "municipality"},
        "quality": {
            "status": "raw",
            "row_count": csv_stats["row_count"],
            "completeness": csv_stats["completeness"],
        },
        "resources": [
            {
                "name": resource_slug(f"{slug}_csv"),
                "title": f"{title} (CSV)",
                "path": csv_path.name,
                "profile": "tabular-data-resource",
                "format": "csv",
                "mediatype": "text/csv",
                "encoding": "utf-8",
                "bytes": csv_stats["bytes"],
                "bytes_count": csv_stats["bytes"],
                "hash": f"sha256:{csv_stats['sha256']}",
                "hash_sha256": f"sha256:{csv_stats['sha256']}",
                "updated_at": sync_ts,
                "schema": {
                    "missingValues": [""],
                    "fields": fields,
                },
            }
        ],
    }

    dp_yaml = dataset_dir / "datapackage.yaml"
    dp_json = dataset_dir / "datapackage.json"
    dp_yaml.write_text(
        yaml.safe_dump(descriptor, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )
    dp_json.write_text(
        json.dumps(descriptor, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return descriptor


def _load_manifest(manifest_path: Path, loader: Any) -> dict[str, Any] | None:
    """Load a datapackage YAML or JSON manifest safely."""
    if not manifest_path.is_file():
        return None
    try:
        loaded = loader(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(f"[WARN] Failed reading {manifest_path}: {exc}", file=sys.stderr)
        return None
    return loaded if isinstance(loaded, dict) else None


def _find_primary_csv(dataset_dir: Path) -> Path | None:
    """Locate primary CSV in a dataset folder, checking datapackage paths first."""
    for manifest_name, loader in (
        ("datapackage.yaml", yaml.safe_load),
        ("datapackage.json", json.loads),
    ):
        loaded = _load_manifest(dataset_dir / manifest_name, loader)
        if loaded is None:
            continue
        for res in loaded.get("resources") or []:
            if isinstance(res, dict) and str(res.get("format", "")).lower() == "csv":
                rel = res.get("path")
                if isinstance(rel, str) and (dataset_dir / rel).is_file():
                    return dataset_dir / rel
    csvs = sorted(dataset_dir.glob("*.csv"))
    return csvs[0] if csvs else None


def _read_prev_csv_tracking(
    dataset_dir: Path, csv_name: str
) -> tuple[int | None, str | None]:
    """Read previous quality.row_count and CSV sha256 from datapackage manifest."""
    for manifest_name, loader in (
        ("datapackage.yaml", yaml.safe_load),
        ("datapackage.json", json.loads),
    ):
        loaded = _load_manifest(dataset_dir / manifest_name, loader)
        if loaded is None:
            continue
        quality = loaded.get("quality")
        prev_rows = (
            quality.get("row_count")
            if isinstance(quality, dict) and isinstance(quality.get("row_count"), int)
            else None
        )
        prev_hash: str | None = None
        for res in loaded.get("resources") or []:
            if isinstance(res, dict) and res.get("path") == csv_name:
                raw_hash = res.get("hash") or res.get("hash_sha256")
                if isinstance(raw_hash, str):
                    prev_hash = raw_hash
                break
        if prev_rows is not None or prev_hash is not None:
            return prev_rows, prev_hash
    return None, None


def _sync_datapackage_dict(
    dp: dict[str, Any],
    dataset_dir: Path,
    file_stats: dict[str, tuple[int, str]],
    row_count: int,
    completeness: float,
    sync_ts: str,
) -> dict[str, Any]:
    """Update only physical stats in datapackage without overwriting curated keys."""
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
                candidate = dataset_dir / rel_path
                if candidate.is_file():
                    stat_entry = (candidate.stat().st_size, sha256_file(candidate))
            if stat_entry is not None:
                size_bytes, digest = stat_entry
                digest_prefixed = f"sha256:{digest}"
                res["bytes"] = size_bytes
                res["bytes_count"] = size_bytes
                res["hash"] = digest_prefixed
                if "hash_sha256" in res:
                    res["hash_sha256"] = digest_prefixed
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
    parsed = yaml.safe_load(text[4:end_idx])
    if not isinstance(parsed, dict):
        return None
    return parsed, body


def _prepend_log_entry(log_path: Path, entry_heading: str, summary_line: str) -> None:
    """Prepend a newest-first date entry to log.md without YAML frontmatter."""
    existing = log_path.read_text(encoding="utf-8") if log_path.exists() else ""
    if entry_heading in existing:
        return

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


def sync_okf_metadata(
    dataset_dir: Path,
    csv_stats: dict[str, Any] | None = None,
    sync_ts: str | None = None,
    script_path: Path | None = None,
    update_log: bool = False,
    force_log: bool = False,
) -> dict[str, Any] | None:
    """Sync physical stats in datapackage.yaml, datapackage.json, index.md, and log.md."""
    csv_path = _find_primary_csv(dataset_dir)
    if csv_path is None:
        return None

    sync_ts = sync_ts or utc_now_iso()
    script_file = script_path or Path(__file__).resolve()
    stats = csv_stats or compute_csv_stats(csv_path)

    row_count: int = stats["row_count"]
    completeness: float = stats["completeness"]
    new_hash = f"sha256:{stats['sha256']}"

    prev_rows, prev_hash = _read_prev_csv_tracking(dataset_dir, csv_path.name)
    file_stats = {csv_path.name: (stats["bytes"], stats["sha256"])}

    dp_yaml_path = dataset_dir / "datapackage.yaml"
    if dp_yaml_path.is_file():
        dp_yaml = yaml.safe_load(dp_yaml_path.read_text(encoding="utf-8"))
        if isinstance(dp_yaml, dict):
            _sync_datapackage_dict(
                dp_yaml, dataset_dir, file_stats, row_count, completeness, sync_ts
            )
            dp_yaml_path.write_text(
                yaml.safe_dump(dp_yaml, sort_keys=False, allow_unicode=True),
                encoding="utf-8",
            )

    dp_json_path = dataset_dir / "datapackage.json"
    if dp_json_path.is_file():
        dp_json = json.loads(dp_json_path.read_text(encoding="utf-8"))
        if isinstance(dp_json, dict):
            _sync_datapackage_dict(
                dp_json, dataset_dir, file_stats, row_count, completeness, sync_ts
            )
            dp_json_path.write_text(
                json.dumps(dp_json, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

    index_path = dataset_dir / "index.md"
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

    changed = force_log or (
        (prev_rows is not None and prev_rows != row_count)
        or (prev_hash is not None and prev_hash != new_hash)
    )
    if update_log and changed:
        log_path = dataset_dir / "log.md"
        if log_path.is_file():
            date_str = sync_ts[:10]
            delta_str = (
                f" (prev {prev_rows})"
                if prev_rows is not None and prev_rows != row_count
                else ""
            )
            summary = (
                f"Actualización automática: {row_count} registros{delta_str}, "
                f"completitud {completeness:.4f}, CSV `{csv_path.name}` "
                f"(`{stats['sha256'][:12]}`)."
            )
            _prepend_log_entry(log_path, f"## {date_str}", summary)

    return {
        "dataset": dataset_dir.name,
        "csv": csv_path.name,
        "bytes": stats["bytes"],
        "sha256": stats["sha256"],
        "row_count": row_count,
        "completeness": completeness,
        "changed": changed,
    }


def discover_local_dataset_dirs(
    data_root: Path = DEFAULT_DATA_ROOT,
    filters: set[str] | None = None,
) -> list[Path]:
    """List non-endpoint dataset directories containing at least one CSV."""
    if not data_root.is_dir():
        return []
    dirs: list[Path] = []
    for entry in sorted(data_root.iterdir()):
        if not entry.is_dir() or entry.name.startswith("endpoint_"):
            continue
        if not list(entry.glob("*.csv")):
            continue
        if filters and entry.name.lower() not in filters:
            continue
        dirs.append(entry)
    return dirs


def run_probe(
    dataset_filter: str | None = None,
    timeout: int = 15,
    proxy: str | None = None,
) -> int:
    """Inspect live dataset list, details, and file sizes without mutating disk."""
    candidates = iter_candidate_proxies(proxy)
    filters = normalize_filter_tokens(dataset_filter)
    datasets: list[dict[str, Any]] | None = None
    active_session: requests.Session | None = None
    active_proxy: str | None = None
    last_error: dict[str, Any] = {
        "portal_url": PORTAL_URL,
        "list_url": LIST_API_URL,
        "error": "No proxy candidates",
    }

    for candidate in candidates:
        probe_retries = 4 if candidate else 1
        session = build_session(
            proxy=candidate if candidate is not None else "",
            retries=probe_retries,
            backoff_factor=0.5,
        )
        try:
            datasets = fetch_dataset_list(session=session, timeout=timeout)
            active_session = session
            active_proxy = candidate
            break
        except requests.exceptions.ConnectTimeout as exc:
            last_error = {
                "portal_url": PORTAL_URL,
                "list_url": LIST_API_URL,
                "error": str(exc),
                "hint": GEO_BLOCK_HINT,
            }
            if candidate:
                last_error["proxy"] = redact_proxy_url(candidate)
        except (requests.RequestException, ValueError) as exc:
            last_error = {
                "portal_url": PORTAL_URL,
                "list_url": LIST_API_URL,
                "error": str(exc),
            }
            if candidate:
                last_error["proxy"] = redact_proxy_url(candidate)

    if datasets is None or active_session is None:
        print(json.dumps(last_error, ensure_ascii=False, indent=2))
        return 1

    report_items: list[dict[str, Any]] = []
    for entry in datasets:
        slug = str(entry.get("url") or "")
        if not slug:
            continue
        if filters and slug.lower() not in filters:
            continue
        meta = fetch_dataset_detail(session=active_session, dataset_url=slug, timeout=timeout)
        if meta is None:
            report_items.append({"url": slug, "status": "skipped_422_or_empty"})
            continue
        files_info = []
        for archivo in meta.get("archivos") or []:
            size_val = int(archivo.get("size") or 0)
            files_info.append(
                {
                    "fileName": archivo.get("fileName"),
                    "extension": archivo.get("extension"),
                    "bytes": size_val,
                    "mib": round(size_val / (1024 * 1024), 2),
                    "exceeds_100mb": size_val >= MAX_GITHUB_RECOMMENDED_BYTES,
                }
            )
        report_items.append(
            {
                "url": slug,
                "nombre": meta.get("nombre"),
                "updatedAt": meta.get("updatedAt"),
                "files": files_info,
            }
        )

    payload: dict[str, Any] = {
        "portal_url": PORTAL_URL,
        "list_count": len(datasets),
        "inspected": report_items,
    }
    if active_proxy:
        payload["proxy"] = redact_proxy_url(active_proxy)
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Extract MP Datasets portal CSVs and synchronize OKF metadata."
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--probe",
        action="store_true",
        help="Inspect live dataset catalog and file sizes without modifying files.",
    )
    mode.add_argument(
        "--from-local",
        action="store_true",
        help="Scan local data/<dataset> CSVs and sync OKF/datapackage metadata offline.",
    )
    mode.add_argument(
        "--sync-only",
        action="store_true",
        help="Alias for --from-local: synchronize metadata from existing local CSVs.",
    )
    parser.add_argument(
        "--data-root",
        type=Path,
        default=DEFAULT_DATA_ROOT,
        help="Root directory holding dataset folders (default: data/).",
    )
    parser.add_argument(
        "--dataset",
        type=str,
        default=None,
        help="Optional comma-separated dataset slug filter (e.g. casos-cerrados-2025).",
    )
    parser.add_argument(
        "--formats",
        type=str,
        default="csv",
        help="Comma-separated formats to download in live mode (default: csv; or all).",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=None,
        help="HTTP timeout in seconds (default: 60 for extraction, 15 for --probe).",
    )
    parser.add_argument(
        "--proxy",
        type=str,
        default=None,
        help="Optional HTTP/HTTPS/SOCKS proxy URL or comma-separated list (overrides MP_PROXY_URL).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force re-download even when local file byte size matches upstream.",
    )
    parser.add_argument(
        "--no-sync-metadata",
        action="store_true",
        help="Skip updating datapackage.yaml, datapackage.json, and index.md stats.",
    )
    parser.add_argument(
        "--update-log",
        action="store_true",
        help="Prepend a new date entry to log.md when row count or CSV hash changes.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    args = parse_args(argv)
    if args.probe:
        probe_timeout = args.timeout if args.timeout is not None else 15
        return run_probe(
            dataset_filter=args.dataset,
            timeout=probe_timeout,
            proxy=args.proxy,
        )

    sync_ts = utc_now_iso()
    script_path = Path(__file__).resolve()
    filters = normalize_filter_tokens(args.dataset)

    if args.from_local or args.sync_only:
        summary = []
        for dataset_dir in discover_local_dataset_dirs(args.data_root, filters):
            res = sync_okf_metadata(
                dataset_dir=dataset_dir,
                sync_ts=sync_ts,
                script_path=script_path,
                update_log=args.update_log,
            )
            if res is not None:
                summary.append(res)
        print(
            json.dumps(
                {
                    "mode": "from-local",
                    "script_sha256": sha256_file(script_path),
                    "datasets": summary,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0

    formats = parse_formats(args.formats)
    candidates = iter_candidate_proxies(args.proxy)
    effective_timeout = args.timeout if args.timeout is not None else DEFAULT_TIMEOUT
    session: requests.Session | None = None
    datasets: list[dict[str, Any]] | None = None
    for idx, candidate in enumerate(candidates):
        candidate_session = build_session(proxy=candidate if candidate is not None else "")
        try:
            datasets = fetch_dataset_list(
                session=candidate_session, timeout=effective_timeout
            )
            session = candidate_session
            break
        except requests.exceptions.ConnectTimeout as exc:
            if idx + 1 < len(candidates):
                print(
                    f"[WARN] Datasets list failed via {redact_proxy_url(candidate) or 'direct'}: {exc}. "
                    "Trying next proxy...",
                    file=sys.stderr,
                )
                continue
            print(f"[ERROR] {exc}\n[HINT] {GEO_BLOCK_HINT}", file=sys.stderr)
            return 1
        except requests.RequestException as exc:
            if idx + 1 < len(candidates):
                print(
                    f"[WARN] Datasets list failed via {redact_proxy_url(candidate) or 'direct'}: {exc}. "
                    "Trying next proxy...",
                    file=sys.stderr,
                )
                continue
            raise
    assert session is not None and datasets is not None
    summary = []
    skipped_422: list[str] = []

    for entry in datasets:
        slug = str(entry.get("url") or "").strip()
        if not slug:
            continue
        clean_slug = slugify_name(slug)
        if filters and clean_slug not in filters and slug.lower() not in filters:
            continue

        try:
            meta = fetch_dataset_detail(
                session=session, dataset_url=slug, timeout=effective_timeout
            )
        except requests.exceptions.ConnectTimeout as exc:
            print(f"[ERROR] {exc}\n[HINT] {GEO_BLOCK_HINT}", file=sys.stderr)
            return 1
        if meta is None:
            skipped_422.append(slug)
            continue

        dataset_dir = resolve_dataset_dir(slug, data_root=args.data_root)
        dataset_dir.mkdir(parents=True, exist_ok=True)
        try:
            downloads = download_dataset_files(
                session=session,
                meta=meta,
                dataset_dir=dataset_dir,
                formats=formats,
                force=args.force,
                timeout=effective_timeout,
            )
        except requests.exceptions.ConnectTimeout as exc:
            print(f"[ERROR] {exc}\n[HINT] {GEO_BLOCK_HINT}", file=sys.stderr)
            return 1

        any_changed = any(d["changed"] for d in downloads)
        csv_path = _find_primary_csv(dataset_dir)
        csv_stats = compute_csv_stats(csv_path) if csv_path is not None else None

        has_manifest = (dataset_dir / "datapackage.yaml").is_file() or (
            dataset_dir / "datapackage.json"
        ).is_file()
        if not has_manifest and csv_path is not None and csv_stats is not None:
            scaffold_datapackage(
                dataset_dir=dataset_dir,
                slug=clean_slug,
                meta=meta,
                csv_path=csv_path,
                csv_stats=csv_stats,
                sync_ts=sync_ts,
            )

        sync_res = None
        if not args.no_sync_metadata and csv_path is not None:
            sync_res = sync_okf_metadata(
                dataset_dir=dataset_dir,
                csv_stats=csv_stats,
                sync_ts=sync_ts,
                script_path=script_path,
                update_log=args.update_log,
                force_log=any_changed and args.update_log,
            )

        summary.append(
            {
                "slug": clean_slug,
                "dir": dataset_dir.name,
                "downloads": downloads,
                "sync": sync_res,
            }
        )

    print(
        json.dumps(
            {
                "mode": "live",
                "formats": sorted(formats),
                "skipped_422": skipped_422,
                "script_sha256": sha256_file(script_path),
                "datasets": summary,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
