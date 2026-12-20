"""Unit tests for scripts/mp_etl_core.py and scripts/extract_mp_endpoints.py."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import extract_mp_endpoints as cli
import mp_etl_core as core


class _FakeResponse:
    def __init__(self, payload: dict, status_code: int = 200) -> None:
        self._payload = payload
        self.status_code = status_code

    def raise_for_status(self) -> None:
        if self.status_code >= 400:
            raise RuntimeError(f"HTTP {self.status_code}")

    def json(self) -> dict:
        return self._payload


class _PagedSession:
    """Fake paginated API session supporting variable items per page and server_size=50."""

    def __init__(
        self,
        pages_data: list[list[dict]],
        total: int,
        server_size: int = 50,
    ) -> None:
        self.pages_data = pages_data
        self.total = total
        self.server_size = server_size
        self.calls: list[dict] = []

    def post(self, url: str, json: dict, headers: dict, timeout: int) -> _FakeResponse:
        self.calls.append(json)
        page = int(json["page"])
        idx = page - 1
        chunk = self.pages_data[idx] if 0 <= idx < len(self.pages_data) else []
        return _FakeResponse(
            {
                "error": False,
                "message": "operacion Exitosa",
                "status": 200,
                "response": {
                    "data": chunk,
                    "pagination": {
                        "page": page,
                        "size": self.server_size,
                        "total": self.total,
                    },
                },
            }
        )


def _make_bien(record_id: int, with_ubicacion: bool = True) -> dict:
    return {
        "id": record_id,
        "estado": True,
        "nombre": f"BIEN {record_id}",
        "observacion": None if record_id % 2 else "ENTREGADO",
        "publicado": True,
        "municipioId": 227 if with_ubicacion else None,
        "creadoEn": "2026-02-06T15:07:48.151Z",
        "caso": {"cud": f"601102012500{record_id:03d}"},
        "tipoBien": {"nombre": "CASA"},
        "caracteristicasBienes": (
            [{"caracteristica": {"nombre": "Color"}, "descripcion": "BLANCO"}]
            if with_ubicacion
            else []
        ),
        "archivos": [],
        "ubicacion": (
            {
                "id": 227,
                "pais": "BOLIVIA",
                "departamento": "TARIJA",
                "municipio": "TARIJA",
                "codigoMunicipio": "060101",
            }
            if with_ubicacion
            else None
        ),
    }


def _make_rebeldia(idx: int, cud: str = "701102012309848") -> dict:
    return {
        "fechaInicio": f"2026-03-{(idx % 28) + 1:02d}T19:09:47.715Z",
        "archivoMsFileId": f"{idx:024x}" if idx % 2 == 0 else None,
        "casoCud": f"{cud}-{idx}",
        "personaNombres": f"PERSONA {idx}",
        "personaPrimerApellido": "MAMANI",
        "personaSegundoApellido": "QUISPE" if idx % 2 == 0 else None,
        "personaCi": f"****{idx:03d}",
        "personaSegipFotoMsFileId": f"{idx + 5000:024x}",
        "edadHastaInicioProceso": 25 + (idx % 40),
    }


def _make_edicto(record_id: int, created: str = "2026-03-27T19:25:57.039Z") -> dict:
    return {
        "id": record_id,
        "creadoEn": created,
        "sujeto": {"nombreCompleto": f"SUJETO {record_id}"},
        "solicitante": {"nombreCompleto": "FISCAL UNO"},
        "notificador": {"nombreCompleto": "NOTIFICADOR UNO"},
        "caso": {
            "cud": f"401503022500{record_id}",
            "actividad": "Citación",
            "descripcion": "CITACION POR EDICTO",
            "archivoId": f"{record_id:024x}",
            "institucionId": 1,
        },
        "ubicacion": {
            "id": 154,
            "pais": "BOLIVIA",
            "departamento": "ORURO",
            "municipio": "ORURO",
            "codigoMunicipio": "040101",
            "oficina": "EDIFICIO NUEVO FISCALIA ORURO",
        },
    }


def test_bienes_drops_spurious_ubicacion_and_serializes_json_arrays(tmp_path: Path) -> None:
    """perdida-dominio-bienes drops null `ubicacion`, keeps 19 columns, sorts by id."""
    raw_page = {
        "error": False,
        "status": 200,
        "response": {
            "data": [
                _make_bien(20, with_ubicacion=False),
                _make_bien(10, with_ubicacion=True),
                _make_bien(10, with_ubicacion=True),
            ],
            "pagination": {"page": 1, "size": 50, "total": 2},
        },
    }
    raw_path = tmp_path / "perdida-dominio-bienes_raw.json"
    raw_path.write_text(
        json.dumps(raw_page) + "\n" + json.dumps(raw_page) + "\n", encoding="utf-8"
    )
    prev_json = [
        {
            "id": 20,
            "primera_vez_visto": "2026-03-27T15:29:27.894772",
            "ultima_vez_visto": "2026-03-27T15:37:05.868818",
        }
    ]
    (tmp_path / "perdida-dominio-bienes.json").write_text(
        json.dumps(prev_json), encoding="utf-8"
    )

    rc = cli.main(
        [
            "--endpoint",
            "perdida-dominio-bienes",
            "--from-raw",
            "--no-sync-metadata",
            "--data-dir",
            str(tmp_path),
        ]
    )
    assert rc == 0

    dedup_raw = raw_path.read_text(encoding="utf-8").strip().splitlines()
    assert len(dedup_raw) == 1
    assert len(json.loads(dedup_raw[0])["response"]["data"]) == 2

    out_json = json.loads(
        (tmp_path / "perdida-dominio-bienes.json").read_text(encoding="utf-8")
    )
    assert [r["id"] for r in out_json] == [10, 20]
    assert list(out_json[0].keys()) == list(cli.BIENES_COLUMNS)
    assert "ubicacion" not in out_json[1]
    assert isinstance(out_json[0]["caracteristicasBienes"], list)
    assert out_json[1]["primera_vez_visto"] == "2026-03-27T19:29:27.894772Z"
    assert out_json[1]["ultima_vez_visto"] == "2026-03-27T19:37:05.868818Z"

    with (tmp_path / "perdida-dominio-bienes.csv").open(encoding="utf-8") as handle:
        csv_rows = list(csv.DictReader(handle))
    assert len(csv_rows) == 2
    assert list(csv_rows[0].keys()) == list(cli.BIENES_COLUMNS)
    assert csv_rows[0]["estado"] == "true"
    assert csv_rows[0]["ubicacion_departamento"] == "TARIJA"
    assert json.loads(csv_rows[0]["caracteristicasBienes"])[0]["descripcion"] == "BLANCO"
    assert csv_rows[1]["ubicacion_departamento"] == ""
    assert csv_rows[1]["municipioId"] == ""


def test_rebeldia_hash_deduplication_and_short_pages_pagination(tmp_path: Path) -> None:
    """personas-rebeldia deduplicates intra-page repeats and handles <50 item pages."""
    item_a = _make_rebeldia(1)
    item_b = _make_rebeldia(2)
    item_c = _make_rebeldia(3)

    # Page 1 has duplicate item_a and <50 items, page 2 has item_c, total=3 with server_size=2 -> 2 pages.
    session = _PagedSession(
        pages_data=[[item_a, item_a, item_b], [item_c]],
        total=3,
        server_size=2,
    )
    result = core.fetch_all_pages(
        session=session,
        api_url=cli.ENDPOINTS["personas-rebeldia"].api_url,
        pk_fn=cli.compute_rebeldia_row_hash,
        page_size=100,
    )
    assert result.completed_full_scan is True
    assert result.pages_fetched == 2
    assert len(result.items) == 3

    # Also test --from-raw CSV-only default with deterministic sort by row_hash
    raw_pages = [
        {
            "error": False,
            "status": 200,
            "response": {
                "data": [item_a, item_a, item_b],
                "pagination": {"page": 1, "size": 50, "total": 3},
            },
        },
        {
            "error": False,
            "status": 200,
            "response": {
                "data": [item_c],
                "pagination": {"page": 2, "size": 50, "total": 3},
            },
        },
    ]
    (tmp_path / "personas-rebeldia_raw.json").write_text(
        "\n".join(json.dumps(p) for p in raw_pages) + "\n", encoding="utf-8"
    )
    rc = cli.main(
        [
            "--endpoint",
            "personas-rebeldia",
            "--from-raw",
            "--no-sync-metadata",
            "--data-dir",
            str(tmp_path),
        ]
    )
    assert rc == 0
    assert not (tmp_path / "personas-rebeldia.json").exists()
    with (tmp_path / "personas-rebeldia.csv").open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 3
    assert list(rows[0].keys()) == list(cli.REBELDIA_COLUMNS)
    hashes = [r["row_hash"] for r in rows]
    assert hashes == sorted(hashes)
    assert all(len(h) == 16 for h in hashes)


def test_edictos_checkpoint_resume_and_stop_after_seen_pages(tmp_path: Path) -> None:
    """edictos supports checkpoint resume across --max-pages batches and stop_after_seen_pages."""
    e1 = _make_edicto(101, "2026-03-27T19:00:00.000Z")
    e2 = _make_edicto(102, "2026-03-28T19:00:00.000Z")
    e3 = _make_edicto(103, "2026-04-01T10:00:00.000Z")
    e4 = _make_edicto(104, "2026-04-02T10:00:00.000Z")

    session = _PagedSession(pages_data=[[e4], [e3], [e2], [e1]], total=4, server_size=1)
    ckpt = tmp_path / "edictos.ckpt.json"

    # First batch: max_pages=2 -> fetches pages 1..2 and writes checkpoint next_page=3
    res1 = core.fetch_all_pages(
        session=session,
        api_url=cli.ENDPOINTS["edictos"].api_url,
        pk_fn=cli.pk_int_id,
        max_pages=2,
        checkpoint_file=ckpt,
    )
    assert res1.stopped_reason == "max_pages"
    assert res1.completed_full_scan is False
    assert [x["id"] for x in res1.items] == [104, 103]
    assert ckpt.is_file()

    # Second batch resumes at page 3, completes full scan, removes checkpoint
    res2 = core.fetch_all_pages(
        session=session,
        api_url=cli.ENDPOINTS["edictos"].api_url,
        pk_fn=cli.pk_int_id,
        max_pages=5,
        checkpoint_file=ckpt,
    )
    assert res2.completed_full_scan is True
    assert [x["id"] for x in res2.items] == [104, 103, 102, 101]
    assert not ckpt.exists()

    # Incremental run with stop_after_seen_pages=2 when e4 is new and e3, e2 already known
    e5 = _make_edicto(105, "2026-04-03T10:00:00.000Z")
    inc_session = _PagedSession(
        pages_data=[[e5], [e3], [e2], [e1]], total=4, server_size=1
    )
    res_inc = core.fetch_all_pages(
        session=inc_session,
        api_url=cli.ENDPOINTS["edictos"].api_url,
        pk_fn=cli.pk_int_id,
        known_pks={101, 102, 103, 104},
        stop_after_seen_pages=2,
        max_pages=10,
    )
    assert res_inc.stopped_reason == "stop_after_seen_pages"
    assert res_inc.completed_full_scan is False
    assert res_inc.pages_fetched == 3
    assert [x["id"] for x in res_inc.items] == [105, 103, 102]


def test_edictos_monthly_partitions_and_metadata_sync(tmp_path: Path) -> None:
    """edictos partitions CSVs by creadoEn[:7] and sync_okf_metadata updates partitioned resources."""
    raw_pages = [
        {
            "error": False,
            "status": 200,
            "response": {
                "data": [
                    _make_edicto(2, "2026-03-27T19:00:00.000Z"),
                    _make_edicto(1, "2026-03-26T19:00:00.000Z"),
                    _make_edicto(3, "2026-04-01T12:00:00.000Z"),
                ],
                "pagination": {"page": 1, "size": 50, "total": 3},
            },
        }
    ]
    (tmp_path / "edictos_raw.json").write_text(
        json.dumps(raw_pages[0]) + "\n", encoding="utf-8"
    )

    dp_content = {
        "profile": "tabular-data-package",
        "name": "edictos",
        "quality": {"status": "curated", "row_count": 0, "completeness": 0.0},
        "resources": [
            {
                "name": "edictos_2026_03",
                "title": "Edictos (edictos_2026-03)",
                "path": "edictos_2026-03.csv",
                "profile": "tabular-data-resource",
                "format": "csv",
                "bytes": 1,
                "bytes_count": 1,
                "hash": "sha256:old",
                "updated_at": "2026-01-01T00:00:00Z",
                "schema": {"fields": [{"name": "id", "type": "integer"}]},
            }
        ],
    }
    (tmp_path / "datapackage.yaml").write_text(
        yaml.safe_dump(dp_content, sort_keys=False), encoding="utf-8"
    )
    (tmp_path / "datapackage.json").write_text(
        json.dumps(dp_content, indent=2), encoding="utf-8"
    )
    (tmp_path / "index.md").write_text(
        "---\nokf_version: '0.3'\ngenerated:\n  at: '2026-01-01T00:00:00Z'\n"
        "lineage:\n  updated_at: '2026-01-01T00:00:00Z'\n  transformations:\n"
        "    - step: extract\n      hash: 'sha256:old'\n---\n\nBody preserved.\n",
        encoding="utf-8",
    )
    (tmp_path / "log.md").write_text("# Log\n\n## 2026-03-27\n\n- Init.\n", encoding="utf-8")

    rc = cli.main(
        [
            "--endpoint",
            "edictos",
            "--from-raw",
            "--update-log",
            "--data-dir",
            str(tmp_path),
        ]
    )
    assert rc == 0

    march_csv = tmp_path / "edictos_2026-03.csv"
    april_csv = tmp_path / "edictos_2026-04.csv"
    assert march_csv.is_file()
    assert april_csv.is_file()

    with march_csv.open(encoding="utf-8") as handle:
        march_rows = list(csv.DictReader(handle))
    assert [int(r["id"]) for r in march_rows] == [1, 2]
    assert list(march_rows[0].keys()) == list(cli.EDICTOS_COLUMNS)

    dp_yaml = yaml.safe_load((tmp_path / "datapackage.yaml").read_text(encoding="utf-8"))
    assert dp_yaml["quality"]["row_count"] == 3
    assert dp_yaml["quality"]["completeness"] == 1.0
    assert [r["path"] for r in dp_yaml["resources"]] == [
        "edictos_2026-03.csv",
        "edictos_2026-04.csv",
    ]
    assert dp_yaml["resources"][0]["bytes"] == march_csv.stat().st_size
    assert dp_yaml["resources"][1]["bytes"] == april_csv.stat().st_size
    assert dp_yaml["resources"][1]["hash"] == f"sha256:{core.sha256_file(april_csv)}"

    idx_text = (tmp_path / "index.md").read_text(encoding="utf-8")
    assert "Body preserved." in idx_text
    assert "sha256:old" not in idx_text
    log_text = (tmp_path / "log.md").read_text(encoding="utf-8")
    assert "+3 nuevos" in log_text


def test_build_session_proxy_and_retries(monkeypatch: object) -> None:
    """build_session honors explicit proxy, MP_PROXY_URL env var, and retries=0."""
    monkeypatch.setenv("MP_PROXY_URL", "socks5h://127.0.0.1:1080")
    s_env = core.build_session(retries=0)
    assert s_env.proxies["https"] == "socks5h://127.0.0.1:1080"
    assert s_env.proxies["http"] == "socks5h://127.0.0.1:1080"

    s_explicit = core.build_session(proxy="http://10.0.0.2:8080")
    assert s_explicit.proxies["https"] == "http://10.0.0.2:8080"


def test_run_probe_and_main_handle_connect_timeout(
    monkeypatch: object, capsys: object
) -> None:
    """run_probe and main handle ConnectTimeout cleanly with geo-block hint."""
    import requests

    class _TimeoutSession:
        def post(self, *args: object, **kwargs: object) -> object:
            raise requests.exceptions.ConnectTimeout("connect timeout=10")

    monkeypatch.setattr(core, "build_session", lambda **kwargs: _TimeoutSession())

    report = cli.run_probe(cli.ENDPOINTS["perdida-dominio-bienes"], timeout=5)
    assert report["endpoint"] == "perdida-dominio-bienes"
    assert "connect timeout=10" in report["error"]
    assert "Bolivia" in report["hint"]

    rc = cli.main(["--endpoint", "perdida-dominio-bienes", "--timeout", "5"])
    assert rc == 1
    err = capsys.readouterr().err
    assert "[HINT]" in err
    assert "Bolivia" in err


def test_extractor_workflows_parse_and_fallback_to_ubuntu() -> None:
    """All extractor workflows are valid YAML defaulting to ubuntu-latest with EXTRACTOR_RUNNER override."""
    workflows_dir = REPO_ROOT / ".github" / "workflows"
    for name in (
        "extract_mp_endpoints.yml",
        "extract_personas_desaparecidas.yml",
        "extract_datasets.yml",
    ):
        wf = yaml.safe_load((workflows_dir / name).read_text(encoding="utf-8"))
        job = wf["jobs"]["extract"]
        assert "vars.EXTRACTOR_RUNNER" in job["runs-on"]
        assert "ubuntu-latest" in job["runs-on"]
        assert "MP_PROXY_URL" in job["env"]
        assert "concurrency" in wf

    deploy = yaml.safe_load((workflows_dir / "deploy.yml").read_text(encoding="utf-8"))
    assert deploy["jobs"]["build-and-deploy"]["runs-on"] == "ubuntu-latest"


def test_multi_proxy_parsing_and_failover(monkeypatch: object) -> None:
    """run_probe fails over across comma-separated proxies and redacts credentials."""
    import requests

    assert core.parse_proxy_list("socks4://a:1, http://b:2 , socks4://a:1") == [
        "socks4://a:1",
        "http://b:2",
    ]
    assert core.redact_proxy_url("http://user:secret@1.2.3.4:8080") == "http://***@1.2.3.4:8080"

    tried: list[str] = []

    class _FailoverSession:
        def __init__(self, proxy: str) -> None:
            self.proxy = proxy

        def post(self, *args: object, **kwargs: object) -> object:
            tried.append(self.proxy)
            if self.proxy == "socks4://dead:1":
                raise requests.exceptions.ConnectionError("Connection reset by peer")
            resp = _FakeResponse(
                {
                    "response": {
                        "data": [{"id": 1}],
                        "pagination": {"page": 1, "size": 50, "total": 1},
                    }
                }
            )
            resp.ok = True  # type: ignore[attr-defined]
            return resp

    monkeypatch.setattr(
        core,
        "build_session",
        lambda proxy=None, **kwargs: _FailoverSession(proxy or ""),
    )

    report = cli.run_probe(
        cli.ENDPOINTS["perdida-dominio-bienes"],
        timeout=5,
        proxy="socks4://dead:1,socks4://good:2",
    )
    assert tried == ["socks4://dead:1", "socks4://good:2"]
    assert report["status_code"] == 200
    assert report["proxy"] == "socks4://good:2"


