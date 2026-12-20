"""Unit tests for scripts/extract_personas_desaparecidas.py."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import extract_personas_desaparecidas as etl


def _make_api_item(record_id: int, sexo: str = "F", vuln_id: int | None = None) -> dict:
    return {
        "id": record_id,
        "fechaDesaparecido": "2024-01-15T04:00:00.000Z",
        "fotografiaMsFileId": f"{record_id:024x}",
        "nombrePersonaContacto": f"CONTACTO {record_id}",
        "persona": {
            "nombres": f"NOMBRE {record_id}",
            "primerApellido": "APELLIDO1",
            "segundoApellido": "APELLIDO2" if record_id % 2 == 0 else None,
            "sexo": sexo,
            "poblacionVulnerableId": vuln_id,
            "fotoMsFileId": f"{record_id + 1000:024x}",
            "segipFotoMsFileId": f"{record_id + 2000:024x}",
        },
    }


class _FakeResponse:
    def __init__(self, payload: dict, status_code: int = 200) -> None:
        self._payload = payload
        self.status_code = status_code

    def raise_for_status(self) -> None:
        if self.status_code >= 400:
            raise RuntimeError(f"HTTP {self.status_code}")

    def json(self) -> dict:
        return self._payload


class _FakeSession:
    """Mock session simulating server-enforced size=50 even when client sends size=100."""

    def __init__(self, all_items: list[dict], server_size: int = 50) -> None:
        self.all_items = all_items
        self.server_size = server_size
        self.calls: list[dict] = []

    def post(self, url: str, json: dict, headers: dict, timeout: int) -> _FakeResponse:
        self.calls.append(json)
        page = int(json["page"])
        start = (page - 1) * self.server_size
        end = start + self.server_size
        chunk = self.all_items[start:end]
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
                        "total": len(self.all_items),
                    },
                },
            }
        )


def test_fetch_all_pages_server_size_50_vs_total_503_regression() -> None:
    """Ensure pagination completes all 11 pages (503 items) even if client asks size=100."""
    dataset = [_make_api_item(i) for i in range(1, 504)]
    session = _FakeSession(dataset, server_size=50)

    items, raw_pages = etl.fetch_all_pages(session=session, page_size=100, max_pages=50)

    assert len(items) == 503
    assert len(raw_pages) == 11
    assert [c["page"] for c in session.calls] == list(range(1, 12))
    assert items[0]["id"] == 1
    assert items[-1]["id"] == 503


def test_fetch_all_pages_deduplicates_overlapping_ids() -> None:
    """Duplicate IDs appearing across page boundaries must be deduplicated."""
    item1 = _make_api_item(1)
    item2 = _make_api_item(2)
    item3 = _make_api_item(3)

    class _OverlapSession:
        def post(
            self, url: str, json: dict, headers: dict, timeout: int
        ) -> _FakeResponse:
            page = json["page"]
            if page == 1:
                data = [item1, item2]
            elif page == 2:
                data = [item2, item3]
            else:
                data = []
            return _FakeResponse(
                {
                    "error": False,
                    "status": 200,
                    "response": {
                        "data": data,
                        "pagination": {"page": page, "size": 2, "total": 3},
                    },
                }
            )

    items, raw_pages = etl.fetch_all_pages(session=_OverlapSession(), page_size=2)
    assert [x["id"] for x in items] == [1, 2, 3]
    assert len(raw_pages) == 2


def test_merge_records_retains_missing_ids_as_inactive() -> None:
    """Previously seen records absent from latest fetch remain with activo=False."""
    prev_by_id = {
        1: {
            **etl.flatten_record(_make_api_item(1)),
            "activo": True,
            "primera_vez_visto": "2026-03-27T19:29:30Z",
            "ultima_vez_visto": "2026-03-27T19:36:37Z",
        },
        2: {
            **etl.flatten_record(_make_api_item(2)),
            "activo": True,
            "primera_vez_visto": "2026-03-27T19:29:30Z",
            "ultima_vez_visto": "2026-03-27T19:36:37Z",
        },
    }
    fetched = [_make_api_item(2), _make_api_item(3)]
    rows, stats = etl.merge_records(
        fetched,
        prev_by_id,
        run_ts="2026-11-28T10:00:00Z",
        preserve_existing_last_seen=False,
    )

    assert [r["id"] for r in rows] == [1, 2, 3]
    assert stats == {"added": 1, "updated": 1, "reactivated": 0, "deactivated": 1}

    row1, row2, row3 = rows
    assert row1["activo"] is False
    assert row1["primera_vez_visto"] == "2026-03-27T19:29:30Z"
    assert row1["ultima_vez_visto"] == "2026-03-27T19:36:37Z"

    assert row2["activo"] is True
    assert row2["primera_vez_visto"] == "2026-03-27T19:29:30Z"
    assert row2["ultima_vez_visto"] == "2026-11-28T10:00:00Z"

    assert row3["activo"] is True
    assert row3["primera_vez_visto"] == "2026-11-28T10:00:00Z"
    assert row3["ultima_vez_visto"] == "2026-11-28T10:00:00Z"


def test_from_raw_dedups_and_normalizes_la_paz_timestamps(tmp_path: Path) -> None:
    """Offline --from-raw deduplicates repeated raw pages and converts -04:00 timestamps to UTC Z."""
    raw_page = {
        "error": False,
        "message": "operacion Exitosa",
        "status": 200,
        "response": {
            "data": [
                _make_api_item(10, sexo="M", vuln_id=3),
                _make_api_item(2, sexo="F"),
            ],
            "pagination": {"page": 1, "size": 50, "total": 2},
        },
    }
    raw_path = tmp_path / "personas-desaparecidas_raw.json"
    raw_path.write_text(
        json.dumps(raw_page) + "\n" + json.dumps(raw_page) + "\n",
        encoding="utf-8",
    )

    prev_json = [
        {
            "id": 10,
            "primera_vez_visto": "2026-03-27T15:29:30.357790",
            "ultima_vez_visto": "2026-03-27T15:36:37.768367",
        }
    ]
    (tmp_path / "personas-desaparecidas.json").write_text(
        json.dumps(prev_json), encoding="utf-8"
    )

    rc = etl.main(["--from-raw", "--no-sync-metadata", "--data-dir", str(tmp_path)])
    assert rc == 0

    dedup_raw_lines = raw_path.read_text(encoding="utf-8").strip().splitlines()
    assert len(dedup_raw_lines) == 1

    out_json = json.loads(
        (tmp_path / "personas-desaparecidas.json").read_text(encoding="utf-8")
    )
    assert [r["id"] for r in out_json] == [2, 10]
    assert list(out_json[0].keys()) == list(etl.COLUMNS)
    assert out_json[1]["primera_vez_visto"] == "2026-03-27T19:29:30.357790Z"
    assert out_json[1]["ultima_vez_visto"] == "2026-03-27T19:36:37.768367Z"

    with (tmp_path / "personas-desaparecidas.csv").open(encoding="utf-8") as handle:
        csv_rows = list(csv.DictReader(handle))
    assert len(csv_rows) == 2
    assert csv_rows[0]["persona_poblacionVulnerableId"] == ""
    assert csv_rows[0]["activo"] == "true"
    assert csv_rows[1]["persona_segundoApellido"] == "APELLIDO2"


def test_sync_okf_metadata_preserves_curated_keys_and_body(tmp_path: Path) -> None:
    """sync_okf_metadata updates only physical stats and preserves curated OKF metadata."""
    rows = [
        {
            **etl.flatten_record(_make_api_item(1, sexo="F", vuln_id=None)),
            "activo": True,
            "primera_vez_visto": "2026-03-27T19:29:30Z",
            "ultima_vez_visto": "2026-11-28T10:00:00Z",
        }
    ]
    csv_path, json_path, _ = etl.write_outputs(tmp_path, rows)

    dp_content = {
        "profile": "tabular-data-package",
        "name": "personas-desaparecidas",
        "title": "Personas Desaparecidas",
        "description": "Curated description must survive.",
        "quality": {"status": "curated", "row_count": 0, "completeness": 0.0},
        "resources": [
            {
                "name": "personas_desaparecidas_csv",
                "path": "personas-desaparecidas.csv",
                "profile": "tabular-data-resource",
                "bytes": 1,
                "bytes_count": 1,
                "hash": "sha256:old",
                "updated_at": "2026-01-01T00:00:00Z",
                "schema": {
                    "fields": [
                        {
                            "name": "persona_sexo",
                            "type": "string",
                            "description": "Curated column description",
                            "concept": "concepts/persona_sexo.md",
                            "rdfType": "https://schema.org/gender",
                            "valueLabels": {"F": "Femenino", "M": "Masculino"},
                            "value_mapping": {"F": "concepts/sexo_femenino.md"},
                        }
                    ]
                },
            }
        ],
    }
    (tmp_path / "datapackage.yaml").write_text(
        yaml.safe_dump(dp_content, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )
    (tmp_path / "datapackage.json").write_text(
        json.dumps(dp_content, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    body_text = "\n## Description & Domain Context\nCurated markdown body.\n"
    index_fm = {
        "okf_version": "0.3",
        "type": "dcat:Dataset",
        "generated": {
            "by": "process:extract_personas_desaparecidas",
            "at": "2026-01-01T00:00:00Z",
        },
        "semantic_fields": [
            {
                "field_name": "persona_sexo",
                "concept_id": "personas-desaparecidas:concepts/persona_sexo.md",
            }
        ],
        "lineage": {
            "version": "1.0.0",
            "updated_at": "2026-01-01T00:00:00Z",
            "transformations": [
                {
                    "step": "extract_api",
                    "tool": "scripts/extract_personas_desaparecidas.py",
                    "hash": "sha256:oldscript",
                }
            ],
        },
    }
    (tmp_path / "index.md").write_text(
        f"---\n{yaml.safe_dump(index_fm, sort_keys=False).rstrip()}\n---\n{body_text}",
        encoding="utf-8",
    )
    (tmp_path / "log.md").write_text(
        "## 2026-03-27\n\n- Extracción inicial.\n", encoding="utf-8"
    )

    fake_script = tmp_path / "dummy_script.py"
    fake_script.write_text("print('ok')\n", encoding="utf-8")

    etl.sync_okf_metadata(
        data_dir=tmp_path,
        rows=rows,
        sync_ts="2026-11-28T12:00:00Z",
        script_path=fake_script,
        update_log=True,
        change_stats={"added": 1, "updated": 0, "reactivated": 0, "deactivated": 0},
    )

    expected_csv_hash = f"sha256:{etl.sha256_file(csv_path)}"
    expected_csv_bytes = csv_path.stat().st_size

    for loader, filename in (
        (yaml.safe_load, "datapackage.yaml"),
        (json.loads, "datapackage.json"),
    ):
        loaded = loader((tmp_path / filename).read_text(encoding="utf-8"))
        assert loaded["description"] == "Curated description must survive."
        assert loaded["quality"]["status"] == "curated"
        assert loaded["quality"]["row_count"] == 1
        assert loaded["quality"]["completeness"] > 0.8
        res = loaded["resources"][0]
        assert res["bytes"] == expected_csv_bytes
        assert res["bytes_count"] == expected_csv_bytes
        assert res["hash"] == expected_csv_hash
        assert res["updated_at"] == "2026-11-28T12:00:00Z"
        field = res["schema"]["fields"][0]
        assert field["concept"] == "concepts/persona_sexo.md"
        assert field["rdfType"] == "https://schema.org/gender"
        assert field["valueLabels"] == {"F": "Femenino", "M": "Masculino"}
        assert field["value_mapping"] == {"F": "concepts/sexo_femenino.md"}

    index_raw = (tmp_path / "index.md").read_text(encoding="utf-8")
    split = etl._split_frontmatter(index_raw)
    assert split is not None
    fm_out, body_out = split
    assert body_out == body_text
    assert fm_out["generated"]["at"] == "2026-11-28T12:00:00Z"
    assert fm_out["lineage"]["updated_at"] == "2026-11-28T12:00:00Z"
    assert (
        fm_out["lineage"]["transformations"][0]["hash"]
        == f"sha256:{etl.sha256_file(fake_script)}"
    )
    assert (
        fm_out["semantic_fields"][0]["concept_id"]
        == "personas-desaparecidas:concepts/persona_sexo.md"
    )

    log_out = (tmp_path / "log.md").read_text(encoding="utf-8")
    assert log_out.startswith("## 2026-11-28\n")
    assert "## 2026-03-27" in log_out
    assert json_path.exists()


def test_probe_and_main_handle_connect_timeout(
    monkeypatch: object, capsys: object, tmp_path: Path
) -> None:
    """Personas desaparecidas probe and live run report geo-block hint on ConnectTimeout."""
    import requests

    monkeypatch.setenv("MP_PROXY_URL", "http://127.0.0.1:8888")
    s = etl.build_session(retries=0)
    assert s.proxies["https"] == "http://127.0.0.1:8888"

    class _TimeoutSession:
        def get(self, *args: object, **kwargs: object) -> object:
            raise requests.exceptions.ConnectTimeout("portal timeout")

        def post(self, *args: object, **kwargs: object) -> object:
            raise requests.exceptions.ConnectTimeout("api timeout")

    monkeypatch.setattr(etl, "build_session", lambda **kwargs: _TimeoutSession())

    rc_probe = etl.main(["--probe", "--timeout", "5"])
    assert rc_probe == 1
    out = json.loads(capsys.readouterr().out)
    assert "Bolivia" in out["api"]["hint"]

    rc_live = etl.main(["--data-dir", str(tmp_path), "--timeout", "5"])
    assert rc_live == 1
    assert "[HINT]" in capsys.readouterr().err

