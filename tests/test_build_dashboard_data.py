"""Tests for scripts/build_dashboard_data.py."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import build_dashboard_data as bdd  # noqa: E402


def test_norm_depto_and_infer_cud() -> None:
    assert bdd.norm_depto("POTOSÍ") == bdd.DEPTO_TO_IDX["POTOSI"]
    assert bdd.norm_depto("  la paz ") == bdd.DEPTO_TO_IDX["LA PAZ"]
    assert bdd.norm_depto("") == -1

    assert bdd.infer_depto_from_cud("407102042600412") == (bdd.DEPTO_TO_IDX["ORURO"], 0)
    assert bdd.infer_depto_from_cud("701102012400123") == (bdd.DEPTO_TO_IDX["SANTA CRUZ"], 0)
    assert bdd.infer_depto_from_cud("SCZ-YA1700085") == (bdd.DEPTO_TO_IDX["SANTA CRUZ"], 1)
    assert bdd.infer_depto_from_cud("TAR-12345") == (bdd.DEPTO_TO_IDX["TARIJA"], 1)
    assert bdd.infer_depto_from_cud("") == (-1, 2)


def test_build_all_outputs_and_cross_joins(tmp_path: Path) -> None:
    summary = bdd.build_all(out_dir=tmp_path)

    assert summary["abiertosCerradosTotal"] == 229530
    assert summary["violenciaDomestica"] == 34527
    assert summary["generoViolencia"] == 39562
    assert summary["robo"] == 29139
    assert summary["ambientesDigitales"] == 65
    assert summary["rebeldia"] == 33558
    assert summary["desaparecidas"] == 573
    assert summary["perdidaDominio"] == 814
    assert summary["edictos"] == 1059

    ac = json.loads((tmp_path / "abiertos-cerrados.json").read_text(encoding="utf-8"))
    ec = ac["meta"]["estadoCounts"]
    assert ec["abiertos2025"] == 67940
    assert ec["cerrados2025"] == 93173
    assert ec["cerradosPrevios"] == 68417
    # No negative duration for closed cases
    for estado, dias in zip(ac["cols"]["estado"], ac["cols"]["diasCierre"]):
        if estado == 0:
            assert dias == -1
        else:
            assert dias >= 0

    # Thematic cross-join counts match bitmask flags in abiertos-cerrados
    tem = ac["cols"]["tematica"]
    assert sum(1 for t in tem if t & 1) == 34527
    assert sum(1 for t in tem if t & 2) == 39562
    assert sum(1 for t in tem if t & 4) == 29139
    assert sum(1 for t in tem if t & 8) == 65

    # Robo geographic bounds check
    robo = json.loads((tmp_path / "robo.json").read_text(encoding="utf-8"))
    assert robo["meta"]["outOfBoundsCoords"] == 22
    for lat, lon in zip(robo["cols"]["lat"], robo["cols"]["lon"]):
        if lat is not None and lon is not None:
            assert -23.5 <= lat <= -9.0
            assert -70.5 <= lon <= -57.0

    # Edictos department normalization (POTOSÍ -> POTOSI index 6)
    edictos = json.loads((tmp_path / "edictos.json").read_text(encoding="utf-8"))
    assert all(d in range(-1, 9) for d in edictos["cols"]["depto"])
    assert edictos["cols"]["depto"].count(bdd.DEPTO_TO_IDX["POTOSI"]) == 119
