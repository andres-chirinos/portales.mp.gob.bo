"""Unit tests for scripts/extract_datasets.py."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Self

import frictionless
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import extract_datasets as etl


class _FakeResponse:
    def __init__(
        self,
        payload: dict[str, Any] | None = None,
        status_code: int = 200,
        chunks: list[bytes] | None = None,
    ) -> None:
        self._payload = payload or {}
        self.status_code = status_code
        self._chunks = chunks or []

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *args: object) -> None:
        return None

    def raise_for_status(self) -> None:
        if self.status_code >= 400:
            raise RuntimeError(f"HTTP {self.status_code}")

    def json(self) -> dict[str, Any]:
        return self._payload

    def iter_content(self, chunk_size: int = 65536) -> list[bytes]:
        return self._chunks


class _FakePortalSession:
    def __init__(
        self,
        list_items: list[dict[str, Any]],
        details_by_slug: dict[str, tuple[int, dict[str, Any] | None]],
        file_bytes_by_id: dict[str, bytes],
    ) -> None:
        self.list_items = list_items
        self.details_by_slug = details_by_slug
        self.file_bytes_by_id = file_bytes_by_id
        self.requested_file_urls: list[str] = []

    def post(self, url: str, json: dict, headers: dict, timeout: int) -> _FakeResponse:
        return _FakeResponse(
            {
                "status": 200,
                "response": {
                    "data": self.list_items,
                    "pagination": {
                        "page": 1,
                        "size": 100,
                        "total": len(self.list_items),
                    },
                },
            }
        )

    def get(
        self, url: str, stream: bool = False, timeout: int = 60
    ) -> _FakeResponse:
        if stream:
            self.requested_file_urls.append(url)
            file_id = url.rsplit("/", 1)[-1]
            content = self.file_bytes_by_id[file_id]
            return _FakeResponse(status_code=200, chunks=[content])

        slug = url.rsplit("/", 1)[-1]
        status_code, data = self.details_by_slug[slug]
        return _FakeResponse(
            payload={"status": status_code, "response": {"data": data}},
            status_code=status_code,
        )


def test_http_422_is_skipped_without_aborting(capsys: Any) -> None:
    """HTTP 422 on historical 2024 datasets logs a warning and returns None."""
    session = _FakePortalSession(
        list_items=[{"url": "casos-cerrados-2024"}],
        details_by_slug={"casos-cerrados-2024": (422, None)},
        file_bytes_by_id={},
    )
    detail = etl.fetch_dataset_detail(session=session, dataset_url="casos-cerrados-2024")
    assert detail is None
    err = capsys.readouterr().err
    assert "422" in err
    assert "casos-cerrados-2024" in err


def test_resolve_dataset_dir_honors_legacy_alias(tmp_path: Path) -> None:
    """casos-cerrados-2025 resolves to casos-cerrados--2025 only if present on disk."""
    assert etl.resolve_dataset_dir("casos-cerrados-2025", tmp_path) == (
        tmp_path / "casos-cerrados-2025"
    )
    legacy = tmp_path / "casos-cerrados--2025"
    legacy.mkdir()
    assert etl.resolve_dataset_dir("casos-cerrados-2025", tmp_path) == legacy


def test_download_csv_only_and_stale_size_refresh(tmp_path: Path) -> None:
    """Default CSV filter skips XML/JSON and refreshes stale local CSVs when size differs."""
    csv_v1 = b'"hash","hecho_gestion"\n"a1",2025\n'
    csv_v2 = b'"hash","hecho_gestion"\n"a1",2025\n"b2",2025\n'
    dataset_dir = tmp_path / "delitos-por-robo-2025"
    dataset_dir.mkdir()
    local_csv = dataset_dir / "DELITOS_POR ROBO 2025_publico__1.csv"
    local_csv.write_bytes(csv_v1)

    meta = {
        "url": "delitos-por-robo-2025",
        "archivos": [
            {
                "fileName": "DELITOS_POR ROBO 2025_publico__1.csv",
                "extension": "csv",
                "size": len(csv_v2),
                "url": "csv-id-1",
            },
            {
                "fileName": "DELITOS_POR ROBO 2025_publico_1.json",
                "extension": "json",
                "size": 120_000_000,
                "url": "json-id-1",
            },
            {
                "fileName": "DELITOS_POR ROBO 2025_publico_1.xml",
                "extension": "xml",
                "size": 160_000_000,
                "url": "xml-id-1",
            },
        ],
    }
    session = _FakePortalSession(
        list_items=[],
        details_by_slug={},
        file_bytes_by_id={"csv-id-1": csv_v2},
    )

    results = etl.download_dataset_files(
        session=session,
        meta=meta,
        dataset_dir=dataset_dir,
        formats=etl.parse_formats("csv"),
    )

    assert len(results) == 1
    assert results[0]["status"] == "downloaded"
    assert results[0]["changed"] is True
    assert local_csv.read_bytes() == csv_v2
    assert len(session.requested_file_urls) == 1
    assert session.requested_file_urls[0].endswith("/csv-id-1")

    # Second run with matching size skips download cleanly.
    results_2 = etl.download_dataset_files(
        session=session,
        meta=meta,
        dataset_dir=dataset_dir,
        formats=etl.parse_formats("csv"),
    )
    assert results_2[0]["status"] == "skipped_unchanged"
    assert results_2[0]["changed"] is False
    assert len(session.requested_file_urls) == 1


def test_scaffold_datapackage_csv_order_slug_and_frictionless(tmp_path: Path) -> None:
    """Scaffolded datapackage uses valid resource slug, CSV header order, and passes Frictionless."""
    dataset_dir = tmp_path / "nuevo-dataset-2026"
    dataset_dir.mkdir()
    csv_path = dataset_dir / "NUEVO DATASET_publico__1.csv"
    csv_path.write_text(
        '"hash","hecho_gestion","denuncia_fecha_hora","hecho_latitud"\n'
        '"abc",2026,"15-01-2026 10:30:00",-16.5\n',
        encoding="utf-8",
    )
    meta = {
        "url": "nuevo-dataset-2026",
        "nombre": "NUEVO DATASET 2026",
        "descripcion": "<p>Descripción&nbsp;con HTML</p>",
        "fuente": "Ministerio Público",
        "tags": ["justicia"],
        "datasetColumns": [
            {"nombreColumn": "denuncia_fecha_hora", "tipoDato": "string", "descripcion": "Fecha"},
            {"nombreColumn": "hash", "tipoDato": "string", "descripcion": "Hash"},
            {"nombreColumn": "hecho_gestion", "tipoDato": "number", "descripcion": "Año"},
            {"nombreColumn": "hecho_latitud", "tipoDato": "string", "descripcion": "Latitud"},
        ],
    }

    stats = etl.compute_csv_stats(csv_path)
    dp = etl.scaffold_datapackage(
        dataset_dir=dataset_dir,
        slug="nuevo-dataset-2026",
        meta=meta,
        csv_path=csv_path,
        csv_stats=stats,
        sync_ts="2026-11-28T18:00:00Z",
    )

    assert dp["description"] == "Descripción con HTML"
    res = dp["resources"][0]
    assert res["name"] == "nuevo_dataset_2026_csv"
    fields = res["schema"]["fields"]
    assert [f["name"] for f in fields] == [
        "hash",
        "hecho_gestion",
        "denuncia_fecha_hora",
        "hecho_latitud",
    ]
    assert [f["type"] for f in fields] == ["string", "integer", "datetime", "number"]
    assert fields[2]["format"] == "%d-%m-%Y %H:%M:%S"

    pkg = frictionless.Package.from_descriptor(
        yaml.safe_load((dataset_dir / "datapackage.yaml").read_text(encoding="utf-8")),
        basepath=str(dataset_dir),
    )
    report = pkg.validate()
    assert report.valid is True


def test_sync_okf_metadata_preserves_curated_keys_and_updates_log(tmp_path: Path) -> None:
    """sync_okf_metadata updates only physical stats and prepends log.md on change."""
    dataset_dir = tmp_path / "violencia-domestica-2025"
    dataset_dir.mkdir()
    csv_path = dataset_dir / "VIOLENCIA_DOMESTICA 2025_publico__1.csv"
    csv_path.write_text('"hash","victima_sexo"\n"h1","F"\n"h2",""\n', encoding="utf-8")

    dp_content = {
        "profile": "data-package",
        "name": "violencia-domestica-2025",
        "title": "Violencia Doméstica 2025",
        "description": "Curated description.",
        "quality": {"status": "curated", "row_count": 1, "completeness": 1.0},
        "resources": [
            {
                "name": "violencia_domestica_2025_csv",
                "path": csv_path.name,
                "format": "csv",
                "bytes": 1,
                "bytes_count": 1,
                "hash": "sha256:oldhash",
                "hash_sha256": "sha256:oldhash",
                "updated_at": "2026-01-01T00:00:00Z",
                "schema": {
                    "fields": [
                        {
                            "name": "victima_sexo",
                            "type": "string",
                            "concept": "concepts/victima_sexo.md",
                            "rdfType": "https://schema.org/gender",
                            "valueLabels": {"F": "Femenino", "M": "Masculino"},
                            "value_mapping": {"F": "concepts/sexo_femenino.md"},
                        }
                    ]
                },
            }
        ],
    }
    (dataset_dir / "datapackage.yaml").write_text(
        yaml.safe_dump(dp_content, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )
    (dataset_dir / "datapackage.json").write_text(
        json.dumps(dp_content, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    body = "\n## Description & Domain Context\nPreserved body.\n"
    fm = {
        "okf_version": "0.3",
        "type": "dcat:Dataset",
        "generated": {"by": "process:extract_datasets", "at": "2026-01-01T00:00:00Z"},
        "semantic_fields": [
            {
                "field_name": "victima_sexo",
                "concept_id": "violencia-domestica-2025:concepts/victima_sexo.md",
            }
        ],
        "lineage": {
            "version": "1.0.0",
            "updated_at": "2026-01-01T00:00:00Z",
            "transformations": [
                {
                    "step": "extract_datasets",
                    "tool": "scripts/extract_datasets.py",
                    "hash": "sha256:oldscript",
                }
            ],
        },
    }
    (dataset_dir / "index.md").write_text(
        f"---\n{yaml.safe_dump(fm, sort_keys=False).rstrip()}\n---\n{body}",
        encoding="utf-8",
    )
    (dataset_dir / "log.md").write_text(
        "# Registro de Cambios\n\n## 2026-03-27\n\n- Extracción inicial.\n",
        encoding="utf-8",
    )
    fake_script = tmp_path / "extract_datasets.py"
    fake_script.write_text("print('etl')\n", encoding="utf-8")

    result = etl.sync_okf_metadata(
        dataset_dir=dataset_dir,
        sync_ts="2026-11-28T18:00:00Z",
        script_path=fake_script,
        update_log=True,
    )
    assert result is not None
    assert result["row_count"] == 2
    assert result["completeness"] == 0.75
    assert result["changed"] is True

    expected_hash = f"sha256:{etl.sha256_file(csv_path)}"
    expected_bytes = csv_path.stat().st_size

    for loader, fname in (
        (yaml.safe_load, "datapackage.yaml"),
        (json.loads, "datapackage.json"),
    ):
        loaded = loader((dataset_dir / fname).read_text(encoding="utf-8"))
        assert loaded["description"] == "Curated description."
        assert loaded["quality"] == {
            "status": "curated",
            "row_count": 2,
            "completeness": 0.75,
        }
        res = loaded["resources"][0]
        assert res["bytes"] == expected_bytes
        assert res["bytes_count"] == expected_bytes
        assert res["hash"] == expected_hash
        assert res["hash_sha256"] == expected_hash
        assert res["updated_at"] == "2026-11-28T18:00:00Z"
        field = res["schema"]["fields"][0]
        assert field["concept"] == "concepts/victima_sexo.md"
        assert field["valueLabels"] == {"F": "Femenino", "M": "Masculino"}
        assert field["value_mapping"] == {"F": "concepts/sexo_femenino.md"}

    split = etl._split_frontmatter((dataset_dir / "index.md").read_text(encoding="utf-8"))
    assert split is not None
    fm_out, body_out = split
    assert body_out == body
    assert fm_out["generated"]["at"] == "2026-11-28T18:00:00Z"
    assert fm_out["lineage"]["updated_at"] == "2026-11-28T18:00:00Z"
    assert (
        fm_out["lineage"]["transformations"][0]["hash"]
        == f"sha256:{etl.sha256_file(fake_script)}"
    )
    assert (
        fm_out["semantic_fields"][0]["concept_id"]
        == "violencia-domestica-2025:concepts/victima_sexo.md"
    )

    log_text = (dataset_dir / "log.md").read_text(encoding="utf-8")
    assert "## 2026-11-28\n" in log_text
    assert log_text.index("## 2026-11-28") < log_text.index("## 2026-03-27")

    # Re-running with no CSV change does not duplicate log entries.
    result_2 = etl.sync_okf_metadata(
        dataset_dir=dataset_dir,
        sync_ts="2026-11-29T18:00:00Z",
        script_path=fake_script,
        update_log=True,
    )
    assert result_2 is not None
    assert result_2["changed"] is False
    assert "## 2026-11-29" not in (dataset_dir / "log.md").read_text(encoding="utf-8")


def test_probe_and_main_handle_connect_timeout(
    monkeypatch: object, capsys: object, tmp_path: Path
) -> None:
    """Datasets probe and live run report geo-block hint on ConnectTimeout."""
    import requests

    monkeypatch.setenv("MP_PROXY_URL", "http://127.0.0.1:9999")
    s = etl.build_session(retries=0)
    assert s.proxies["https"] == "http://127.0.0.1:9999"

    class _TimeoutSession:
        def post(self, *args: object, **kwargs: object) -> object:
            raise requests.exceptions.ConnectTimeout("datasets timeout")

    monkeypatch.setattr(etl, "build_session", lambda **kwargs: _TimeoutSession())

    rc_probe = etl.main(["--probe", "--timeout", "5"])
    assert rc_probe == 1
    out = json.loads(capsys.readouterr().out)
    assert "Bolivia" in out["hint"]

    rc_live = etl.main(["--data-root", str(tmp_path), "--timeout", "5"])
    assert rc_live == 1
    assert "[HINT]" in capsys.readouterr().err

