"""Build compact columnar JSON artifacts in public/dashboard-data/ from data/."""

from __future__ import annotations

import argparse
import csv
import json
import re
import unicodedata
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA_ROOT = REPO_ROOT / "data"
DEFAULT_OUT_DIR = REPO_ROOT / "public" / "dashboard-data"

DEPTOS = [
    "BENI",
    "CHUQUISACA",
    "COCHABAMBA",
    "LA PAZ",
    "ORURO",
    "PANDO",
    "POTOSI",
    "SANTA CRUZ",
    "TARIJA",
]
DEPTO_TO_IDX = {name: idx for idx, name in enumerate(DEPTOS)}
DEPTO_LABELS = [
    "Beni",
    "Chuquisaca",
    "Cochabamba",
    "La Paz",
    "Oruro",
    "Pando",
    "Potosí",
    "Santa Cruz",
    "Tarija",
]

# Numeric CUD leading digit mapping verified against edictos ubicacion_departamento.
CUD_DIGIT_TO_DEPTO = {
    "0": "ORURO",
    "1": "CHUQUISACA",
    "2": "LA PAZ",
    "3": "COCHABAMBA",
    "4": "ORURO",
    "5": "POTOSI",
    "6": "TARIJA",
    "7": "SANTA CRUZ",
    "8": "BENI",
    "9": "PANDO",
}

# Legacy CUD prefix mapping (e.g. SCZ-..., LP-..., TAR-..., CB-..., SSCC-...).
CUD_PREFIX_TO_DEPTO = {
    "SC": "SANTA CRUZ",
    "SCZ": "SANTA CRUZ",
    "SSCC": "SANTA CRUZ",
    "LP": "LA PAZ",
    "LPZ": "LA PAZ",
    "LLPP": "LA PAZ",
    "CB": "COCHABAMBA",
    "CBB": "COCHABAMBA",
    "CBBA": "COCHABAMBA",
    "CCBB": "COCHABAMBA",
    "OR": "ORURO",
    "ORU": "ORURO",
    "PT": "POTOSI",
    "POT": "POTOSI",
    "PTS": "POTOSI",
    "TJ": "TARIJA",
    "TAR": "TARIJA",
    "TJA": "TARIJA",
    "CH": "CHUQUISACA",
    "CHU": "CHUQUISACA",
    "CHQ": "CHUQUISACA",
    "BN": "BENI",
    "BEN": "BENI",
    "PD": "PANDO",
    "PAN": "PANDO",
    "PND": "PANDO",
}

VULNERABLE_LABELS = {
    "3": "Adulto mayor",
    "4": "Niñez / Adolescencia",
    "6": "Persona con discapacidad",
    "7": "Otro grupo vulnerable",
}

_NUMERIC_CUD_RE = re.compile(r"^\d{12,}$")
_PREFIX_CUD_RE = re.compile(r"^([A-Za-z]{2,5})[-/]")


def norm_text(value: str | None) -> str:
    """Trim and collapse internal whitespace."""
    if not value:
        return ""
    return " ".join(str(value).strip().split())


def strip_accents_upper(value: str | None) -> str:
    """Normalize text by stripping diacritics and uppercasing."""
    text = norm_text(value)
    if not text:
        return ""
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    return ascii_text.upper()


def norm_depto(value: str | None) -> int:
    """Return canonical department index 0..8, or -1 if missing/unknown."""
    key = strip_accents_upper(value)
    if not key:
        return -1
    if key in DEPTO_TO_IDX:
        return DEPTO_TO_IDX[key]
    return -1


def parse_dmy_dt(value: str | None) -> datetime | None:
    """Parse DD-MM-YYYY HH:MM:SS timestamps."""
    text = norm_text(value)
    if not text:
        return None
    for fmt in ("%d-%m-%Y %H:%M:%S", "%d-%m-%Y"):
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue
    return None


def parse_iso_dt(value: str | None) -> datetime | None:
    """Parse ISO-8601 timestamps."""
    text = norm_text(value)
    if not text:
        return None
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        return datetime.fromisoformat(text)
    except ValueError:
        return None


def parse_int(value: str | None, default: int = -1) -> int:
    """Parse integer string safely."""
    text = norm_text(value)
    if not text:
        return default
    try:
        return int(float(text))
    except ValueError:
        return default


def parse_age(value: str | None) -> int:
    """Parse human age in [0, 110], returning -1 if missing/invalid."""
    age = parse_int(value, -1)
    if 0 <= age <= 110:
        return age
    return -1


def parse_sexo_code(value: str | None) -> int:
    """Encode sex as 0=Sin dato, 1=F, 2=M."""
    s = strip_accents_upper(value)
    if s in {"F", "FEMENINO", "MUJER"}:
        return 1
    if s in {"M", "MASCULINO", "HOMBRE"}:
        return 2
    return 0


def parse_bool_flag(value: str | None) -> int:
    """Encode Si/true flags as 1 or 0."""
    s = strip_accents_upper(value)
    return 1 if s in {"SI", "TRUE", "1", "S"} else 0


def pack_flags(flagrancia: int, menores: int, v_sexo: int, d_sexo: int) -> int:
    """Pack bit 0=flagrancia, bit 1=menores, bits 2-3=vSexo, bits 4-5=dSexo."""
    return (
        (flagrancia & 1)
        | ((menores & 1) << 1)
        | ((v_sexo & 3) << 2)
        | ((d_sexo & 3) << 4)
    )


def infer_depto_from_cud(cud: str | None) -> tuple[int, int]:
    """Infer department index from CUD. Returns (depto_idx, cud_tipo: 0=num, 1=prefix, 2=other)."""
    text = norm_text(cud)
    if not text:
        return -1, 2
    if _NUMERIC_CUD_RE.match(text):
        depto_name = CUD_DIGIT_TO_DEPTO.get(text[0])
        return (DEPTO_TO_IDX[depto_name] if depto_name else -1), 0
    m = _PREFIX_CUD_RE.match(text)
    if m:
        prefix = m.group(1).upper()
        depto_name = CUD_PREFIX_TO_DEPTO.get(prefix)
        if depto_name:
            return DEPTO_TO_IDX[depto_name], 1
        return -1, 1
    # Some legacy CUDs start with 2-3 letters without hyphen, e.g. FIS... or SCZ...
    upper = text.upper()
    for pfx, depto_name in CUD_PREFIX_TO_DEPTO.items():
        if upper.startswith(pfx) and (len(upper) == len(pfx) or not upper[len(pfx)].isalpha()):
            return DEPTO_TO_IDX[depto_name], 1
    return -1, 2


class StringDict:
    """Deterministic string-to-integer dictionary preserving index 0 for empty/fallback."""

    def __init__(self, empty_label: str = "Sin dato") -> None:
        self.empty_label = empty_label
        self._map: dict[str, int] = {empty_label: 0}
        self.items: list[str] = [empty_label]

    def get_id(self, value: str | None) -> int:
        text = norm_text(value)
        if not text:
            return 0
        idx = self._map.get(text)
        if idx is None:
            idx = len(self.items)
            self._map[text] = idx
            self.items.append(text)
        return idx


def find_primary_csv(dataset_dir: Path) -> Path:
    """Find the primary CSV inside a dataset directory using glob."""
    dp_path = dataset_dir / "datapackage.json"
    if dp_path.is_file():
        dp = json.loads(dp_path.read_text(encoding="utf-8"))
        for res in dp.get("resources") or []:
            if isinstance(res, dict) and str(res.get("format", "")).lower() == "csv":
                candidate = dataset_dir / str(res.get("path", ""))
                if candidate.is_file():
                    return candidate
    csvs = sorted(dataset_dir.glob("*.csv"))
    if not csvs:
        raise FileNotFoundError(f"No CSV file found in {dataset_dir}")
    return csvs[0]


def read_csv_rows(csv_path: Path) -> list[dict[str, str]]:
    """Read CSV rows using utf-8-sig."""
    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def merge_non_empty(target: dict[str, str], incoming: dict[str, str]) -> None:
    """Fill blank fields in target with non-empty values from incoming."""
    for key, val in incoming.items():
        if not norm_text(target.get(key)) and norm_text(val):
            target[key] = val


def dedupe_by_hash(rows: list[dict[str, str]], key_col: str = "hash") -> tuple[dict[str, dict[str, str]], int]:
    """Deduplicate rows by hash, merging blank fields. Returns (map, raw_count)."""
    out: dict[str, dict[str, str]] = {}
    for row in rows:
        h = norm_text(row.get(key_col))
        if not h:
            continue
        if h not in out:
            out[h] = dict(row)
        else:
            merge_non_empty(out[h], row)
    return out, len(rows)


def write_json(path: Path, payload: dict[str, Any]) -> None:
    """Write compact JSON artifact."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )


def read_datapackage_meta(dataset_dir: Path) -> dict[str, Any]:
    """Extract summary metadata from datapackage.json if present."""
    dp_path = dataset_dir / "datapackage.json"
    if not dp_path.is_file():
        return {}
    dp = json.loads(dp_path.read_text(encoding="utf-8"))
    resources = dp.get("resources") or []
    updated_at = None
    csv_files = []
    for res in resources:
        if isinstance(res, dict) and str(res.get("format", "")).lower() == "csv":
            csv_files.append(res.get("path"))
            if res.get("updated_at") and not updated_at:
                updated_at = res.get("updated_at")
    sources = dp.get("sources") or []
    source_url = sources[0].get("path") if sources and isinstance(sources[0], dict) else None
    return {
        "name": dp.get("name"),
        "title": dp.get("title"),
        "description": dp.get("description"),
        "row_count": (dp.get("quality") or {}).get("row_count"),
        "updated_at": updated_at,
        "source_url": source_url,
        "csv_files": csv_files,
    }


def build_all(data_root: Path = DEFAULT_DATA_ROOT, out_dir: Path = DEFAULT_OUT_DIR) -> dict[str, Any]:
    """Build all 9 dataset JSON artifacts and catalog.json."""
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Load primary base datasets: casos-registrados-2025 & casos-cerrados--2025
    reg_csv = find_primary_csv(data_root / "casos-registrados-2025")
    cer_csv = find_primary_csv(data_root / "casos-cerrados--2025")
    reg_map, reg_raw_count = dedupe_by_hash(read_csv_rows(reg_csv))
    cer_map, cer_raw_count = dedupe_by_hash(read_csv_rows(cer_csv))

    # Load thematic hash sets for cross-join bitmask
    thematic_specs = [
        ("violencia-domestica-2025", 1),
        ("delitos-de-genero-y-violencia-2025", 2),
        ("delitos-por-robo-2025", 4),
        ("delitos-en-ambientes-digitales", 8),
    ]
    thematic_rows: dict[str, tuple[dict[str, dict[str, str]], int]] = {}
    hash_tematica: dict[str, int] = {}
    for slug, bit in thematic_specs:
        csv_path = find_primary_csv(data_root / slug)
        deduped, raw_cnt = dedupe_by_hash(read_csv_rows(csv_path))
        thematic_rows[slug] = (deduped, raw_cnt)
        for h in deduped:
            hash_tematica[h] = hash_tematica.get(h, 0) | bit

    # Build lookup of case status/attributes for all thematic datasets
    # Note: estado_2025: 0=Abierto (solo registrados), 1=Cerrado cohorte 2025 (ambos), 2=Cerrado previo (solo cerrados)
    case_lookup: dict[str, dict[str, Any]] = {}
    all_hashes = sorted(set(reg_map.keys()) | set(cer_map.keys()))

    ac_delito = StringDict("Sin dato")
    ac_muni = StringDict("Sin dato")
    ac_tipo = StringDict("Sin dato")

    ac_cols: dict[str, list[int]] = {
        "delito": [],
        "depto": [],
        "muni": [],
        "estado": [],
        "regAnio": [],
        "regMes": [],
        "cierreMes": [],
        "diasCierre": [],
        "hechoHora": [],
        "tipo": [],
        "flags": [],
        "vEdad": [],
        "dEdad": [],
        "tematica": [],
    }

    counts_estado = Counter()
    for h in all_hashes:
        r = reg_map.get(h)
        c = cer_map.get(h)
        if r is not None and c is not None:
            estado = 1
            base = dict(r)
            merge_non_empty(base, c)
        elif r is not None:
            estado = 0
            base = r
        else:
            estado = 2
            base = c  # type: ignore[assignment]
        counts_estado[estado] += 1

        dt_den = parse_dmy_dt(base.get("denuncia_fecha_hora"))
        dt_cie = parse_dmy_dt(c.get("fecha_hora_cierre")) if c is not None else None

        reg_anio = parse_int(base.get("registro_denuncia_gestion"), dt_den.year if dt_den else -1)
        reg_mes = parse_int(base.get("registro_denuncia_mes"), dt_den.month if dt_den else 0)
        if not (1 <= reg_mes <= 12):
            reg_mes = dt_den.month if dt_den else 0

        if dt_cie is not None:
            cierre_mes = dt_cie.month
            if dt_den is not None:
                diff_days = (dt_cie - dt_den).total_seconds() / 86400.0
                dias_cierre = max(0, int(round(diff_days)))
            else:
                dias_cierre = -1
        else:
            cierre_mes = 0
            dias_cierre = -1

        hecho_hora = parse_int(base.get("hecho_hora"), -1)
        if not (0 <= hecho_hora <= 23):
            hecho_hora = -1

        depto_idx = norm_depto(base.get("hecho_departamento"))
        muni_idx = ac_muni.get_id(base.get("hecho_municipio"))
        delito_idx = ac_delito.get_id(base.get("delito"))
        tipo_text = norm_text(base.get("tipo_denuncia"))
        tipo_idx = ac_tipo.get_id(tipo_text)

        flagrancia = parse_bool_flag(base.get("Flagrancia"))
        menores = parse_bool_flag(base.get("Menores"))
        v_sexo = parse_sexo_code(base.get("victima_sexo"))
        d_sexo = parse_sexo_code(base.get("denunciado_sexo"))
        flags = pack_flags(flagrancia, menores, v_sexo, d_sexo)

        v_edad = parse_age(base.get("victima_edad"))
        d_edad = parse_age(base.get("denunciado_edad"))
        tematica = hash_tematica.get(h, 0)

        ac_cols["delito"].append(delito_idx)
        ac_cols["depto"].append(depto_idx)
        ac_cols["muni"].append(muni_idx)
        ac_cols["estado"].append(estado)
        ac_cols["regAnio"].append(reg_anio)
        ac_cols["regMes"].append(reg_mes)
        ac_cols["cierreMes"].append(cierre_mes)
        ac_cols["diasCierre"].append(dias_cierre)
        ac_cols["hechoHora"].append(hecho_hora)
        ac_cols["tipo"].append(tipo_idx)
        ac_cols["flags"].append(flags)
        ac_cols["vEdad"].append(v_edad)
        ac_cols["dEdad"].append(d_edad)
        ac_cols["tematica"].append(tematica)

        case_lookup[h] = {
            "estado": 1 if c is not None else 0,
            "cierreMes": cierre_mes,
            "diasCierre": dias_cierre,
            "tipo": tipo_text,
            "flagrancia": flagrancia,
            "menores": menores,
            "regMes": reg_mes,
        }

    write_json(
        out_dir / "abiertos-cerrados.json",
        {
            "meta": {
                "slug": "abiertos-cerrados",
                "totalRows": len(all_hashes),
                "rawCounts": {
                    "registradosRows": reg_raw_count,
                    "registradosUnique": len(reg_map),
                    "cerradosRows": cer_raw_count,
                    "cerradosUnique": len(cer_map),
                },
                "estadoCounts": {
                    "abiertos2025": counts_estado[0],
                    "cerrados2025": counts_estado[1],
                    "cerradosPrevios": counts_estado[2],
                },
                "estadoLabels": [
                    "Abierto (cohorte 2025)",
                    "Cerrado (cohorte 2025)",
                    "Cerrado (gestión previa)",
                ],
                "tematicaLabels": [
                    "Violencia Doméstica",
                    "Género y Violencia",
                    "Delitos por Robo",
                    "Ambientes Digitales",
                ],
                "deptos": DEPTOS,
                "deptoLabels": DEPTO_LABELS,
            },
            "dicts": {
                "delito": ac_delito.items,
                "muni": ac_muni.items,
                "tipo": ac_tipo.items,
            },
            "cols": ac_cols,
        },
    )

    # Helper to build thematic dataset JSONs enriched with case_lookup
    def build_violencia_or_genero(slug: str, out_name: str, include_delito: bool) -> int:
        deduped, raw_cnt = thematic_rows[slug]
        delito_dict = StringDict("Sin dato")
        muni_dict = StringDict("Sin dato")
        tipo_dict = StringDict("Sin dato")
        v_edu_dict = StringDict("Sin dato")
        a_edu_dict = StringDict("Sin dato")
        v_disc_dict = StringDict("Sin reportar")

        cols: dict[str, list[int]] = {
            "estado": [],
            "cierreMes": [],
            "diasCierre": [],
            "tipo": [],
            "flags": [],
            "depto": [],
            "muni": [],
            "regMes": [],
            "hechoHora": [],
            "vEdad": [],
            "aEdad": [],
            "vEdu": [],
            "aEdu": [],
            "vDisc": [],
        }
        if include_delito:
            cols["delito"] = []

        for h in sorted(deduped.keys()):
            row = deduped[h]
            lk = case_lookup.get(h, {})
            dt_den = parse_dmy_dt(row.get("denuncia_fecha_hora"))
            reg_mes = lk.get("regMes") or (dt_den.month if dt_den else 0)
            hecho_hora = parse_int(row.get("hecho_hora"), -1)
            if not (0 <= hecho_hora <= 23):
                hecho_hora = -1

            v_sexo = parse_sexo_code(row.get("victima_sexo"))
            a_sexo = parse_sexo_code(row.get("agresor_sexo"))
            flags = pack_flags(lk.get("flagrancia", 0), lk.get("menores", 0), v_sexo, a_sexo)

            cols["estado"].append(lk.get("estado", 0))
            cols["cierreMes"].append(lk.get("cierreMes", 0))
            cols["diasCierre"].append(lk.get("diasCierre", -1))
            cols["tipo"].append(tipo_dict.get_id(lk.get("tipo", "")))
            cols["flags"].append(flags)
            cols["depto"].append(norm_depto(row.get("hecho_departamento")))
            cols["muni"].append(muni_dict.get_id(row.get("hecho_municipio")))
            cols["regMes"].append(reg_mes)
            cols["hechoHora"].append(hecho_hora)
            cols["vEdad"].append(parse_age(row.get("victima_edad")))
            cols["aEdad"].append(parse_age(row.get("agresor_edad")))
            cols["vEdu"].append(v_edu_dict.get_id(row.get("victima_nivel_educacion")))
            cols["aEdu"].append(a_edu_dict.get_id(row.get("agresor_nivel_educacion")))
            cols["vDisc"].append(v_disc_dict.get_id(row.get("victima_discapacidad")))
            if include_delito:
                cols["delito"].append(delito_dict.get_id(row.get("delito")))

        dicts: dict[str, list[str]] = {
            "muni": muni_dict.items,
            "tipo": tipo_dict.items,
            "vEdu": v_edu_dict.items,
            "aEdu": a_edu_dict.items,
            "vDisc": v_disc_dict.items,
        }
        if include_delito:
            dicts["delito"] = delito_dict.items

        write_json(
            out_dir / out_name,
            {
                "meta": {
                    "slug": slug,
                    "totalRows": len(deduped),
                    "rawRows": raw_cnt,
                    "deptos": DEPTOS,
                    "deptoLabels": DEPTO_LABELS,
                },
                "dicts": dicts,
                "cols": cols,
            },
        )
        return len(deduped)

    vd_count = build_violencia_or_genero("violencia-domestica-2025", "violencia-domestica.json", include_delito=False)
    gv_count = build_violencia_or_genero("delitos-de-genero-y-violencia-2025", "genero-violencia.json", include_delito=True)

    # 4. Delitos por Robo (with valid lat/lon filtering)
    robo_deduped, robo_raw = thematic_rows["delitos-por-robo-2025"]
    rb_delito = StringDict("Sin dato")
    rb_muni = StringDict("Sin dato")
    rb_tipo = StringDict("Sin dato")
    rb_cols: dict[str, list[Any]] = {
        "delito": [],
        "estado": [],
        "cierreMes": [],
        "diasCierre": [],
        "tipo": [],
        "flags": [],
        "depto": [],
        "muni": [],
        "regMes": [],
        "hechoHora": [],
        "vEdad": [],
        "dEdad": [],
        "lat": [],
        "lon": [],
    }
    out_of_bounds_coords = 0
    missing_coords = 0
    valid_coords = 0
    for h in sorted(robo_deduped.keys()):
        row = robo_deduped[h]
        lk = case_lookup.get(h, {})
        dt_den = parse_dmy_dt(row.get("denuncia_fecha_hora"))
        reg_mes = lk.get("regMes") or (dt_den.month if dt_den else 0)
        hecho_hora = parse_int(row.get("hecho_hora"), -1)
        if not (0 <= hecho_hora <= 23):
            hecho_hora = -1

        v_sexo = parse_sexo_code(row.get("victima_sexo"))
        d_sexo = parse_sexo_code(row.get("denunciado_sexo"))
        flags = pack_flags(lk.get("flagrancia", 0), lk.get("menores", 0), v_sexo, d_sexo)

        lat_str = norm_text(row.get("hecho_latitud"))
        lon_str = norm_text(row.get("hecho_longitud"))
        lat_val: float | None = None
        lon_val: float | None = None
        if not lat_str or not lon_str:
            missing_coords += 1
        else:
            try:
                la = float(lat_str)
                lo = float(lon_str)
                if -23.5 <= la <= -9.0 and -70.5 <= lo <= -57.0:
                    lat_val = round(la, 4)
                    lon_val = round(lo, 4)
                    valid_coords += 1
                else:
                    out_of_bounds_coords += 1
            except ValueError:
                missing_coords += 1

        rb_cols["delito"].append(rb_delito.get_id(row.get("delito")))
        rb_cols["estado"].append(lk.get("estado", 0))
        rb_cols["cierreMes"].append(lk.get("cierreMes", 0))
        rb_cols["diasCierre"].append(lk.get("diasCierre", -1))
        rb_cols["tipo"].append(rb_tipo.get_id(lk.get("tipo", "")))
        rb_cols["flags"].append(flags)
        rb_cols["depto"].append(norm_depto(row.get("hecho_departamento")))
        rb_cols["muni"].append(rb_muni.get_id(row.get("hecho_municipio")))
        rb_cols["regMes"].append(reg_mes)
        rb_cols["hechoHora"].append(hecho_hora)
        rb_cols["vEdad"].append(parse_age(row.get("victima_edad")))
        rb_cols["dEdad"].append(parse_age(row.get("denunciado_edad")))
        rb_cols["lat"].append(lat_val)
        rb_cols["lon"].append(lon_val)

    write_json(
        out_dir / "robo.json",
        {
            "meta": {
                "slug": "delitos-por-robo-2025",
                "totalRows": len(robo_deduped),
                "rawRows": robo_raw,
                "validCoords": valid_coords,
                "missingCoords": missing_coords,
                "outOfBoundsCoords": out_of_bounds_coords,
                "placeholderFields": ["robo_modalidad", "bien_sustraido"],
                "deptos": DEPTOS,
                "deptoLabels": DEPTO_LABELS,
            },
            "dicts": {
                "delito": rb_delito.items,
                "muni": rb_muni.items,
                "tipo": rb_tipo.items,
            },
            "cols": rb_cols,
        },
    )

    # 5. Delitos en Ambientes Digitales
    ad_deduped, ad_raw = thematic_rows["delitos-en-ambientes-digitales"]
    ad_delito = StringDict("Sin dato")
    ad_muni = StringDict("Sin dato")
    ad_tipo = StringDict("Sin dato")
    ad_cols: dict[str, list[Any]] = {
        "delito": [],
        "estado": [],
        "cierreMes": [],
        "diasCierre": [],
        "tipo": [],
        "flags": [],
        "depto": [],
        "muni": [],
        "regMes": [],
        "hechoHora": [],
        "vEdad": [],
        "dEdad": [],
        "denunciaFecha": [],
    }
    for h in sorted(ad_deduped.keys()):
        row = ad_deduped[h]
        lk = case_lookup.get(h, {})
        dt_den = parse_dmy_dt(row.get("denuncia_fecha_hora"))
        reg_mes = lk.get("regMes") or (dt_den.month if dt_den else 0)
        hecho_hora = parse_int(row.get("hecho_hora"), -1)
        if not (0 <= hecho_hora <= 23):
            hecho_hora = -1
        v_sexo = parse_sexo_code(row.get("victima_sexo"))
        d_sexo = parse_sexo_code(row.get("denunciado_sexo"))
        flags = pack_flags(lk.get("flagrancia", 0), lk.get("menores", 0), v_sexo, d_sexo)

        ad_cols["delito"].append(ad_delito.get_id(row.get("delito")))
        ad_cols["estado"].append(lk.get("estado", 0))
        ad_cols["cierreMes"].append(lk.get("cierreMes", 0))
        ad_cols["diasCierre"].append(lk.get("diasCierre", -1))
        ad_cols["tipo"].append(ad_tipo.get_id(lk.get("tipo", "")))
        ad_cols["flags"].append(flags)
        ad_cols["depto"].append(norm_depto(row.get("hecho_departamento")))
        ad_cols["muni"].append(ad_muni.get_id(row.get("hecho_municipio")))
        ad_cols["regMes"].append(reg_mes)
        ad_cols["hechoHora"].append(hecho_hora)
        ad_cols["vEdad"].append(parse_age(row.get("victima_edad")))
        ad_cols["dEdad"].append(parse_age(row.get("denunciado_edad")))
        ad_cols["denunciaFecha"].append(dt_den.strftime("%Y-%m-%d") if dt_den else "")

    write_json(
        out_dir / "ambientes-digitales.json",
        {
            "meta": {
                "slug": "delitos-en-ambientes-digitales",
                "totalRows": len(ad_deduped),
                "rawRows": ad_raw,
                "deptos": DEPTOS,
                "deptoLabels": DEPTO_LABELS,
            },
            "dicts": {
                "delito": ad_delito.items,
                "muni": ad_muni.items,
                "tipo": ad_tipo.items,
            },
            "cols": ad_cols,
        },
    )

    # 6. Personas en Rebeldia (API endpoint + metadata reference to portal dataset)
    reb_rows = read_csv_rows(find_primary_csv(data_root / "endpoint_personas-rebeldia"))
    portal_reb_rows = len(read_csv_rows(find_primary_csv(data_root / "personas-en-rebeldia")))
    reb_cols: dict[str, list[int]] = {
        "anio": [],
        "mes": [],
        "edad": [],
        "activo": [],
        "depto": [],
        "deptoInferido": [],
        "cudTipo": [],
    }
    inferred_cnt = 0
    for row in reb_rows:
        dt = parse_iso_dt(row.get("fechaInicio"))
        anio = dt.year if dt else -1
        mes = dt.month if dt else 0
        edad = parse_age(row.get("edadHastaInicioProceso"))
        activo = parse_bool_flag(row.get("activo"))
        depto_idx, cud_tipo = infer_depto_from_cud(row.get("casoCud"))
        depto_inf = 1 if depto_idx >= 0 else 0
        if depto_inf:
            inferred_cnt += 1
        reb_cols["anio"].append(anio)
        reb_cols["mes"].append(mes)
        reb_cols["edad"].append(edad)
        reb_cols["activo"].append(activo)
        reb_cols["depto"].append(depto_idx)
        reb_cols["deptoInferido"].append(depto_inf)
        reb_cols["cudTipo"].append(cud_tipo)

    write_json(
        out_dir / "rebeldia.json",
        {
            "meta": {
                "slug": "endpoint_personas-rebeldia",
                "totalRows": len(reb_rows),
                "portalRowCount": portal_reb_rows,
                "inferredDeptoCount": inferred_cnt,
                "cudTipoLabels": ["CUD numérico", "Prefijo regional/fiscalía", "Otro formato"],
                "deptos": DEPTOS,
                "deptoLabels": DEPTO_LABELS,
            },
            "dicts": {},
            "cols": reb_cols,
        },
    )

    # 7. Personas Desaparecidas
    des_rows = read_csv_rows(find_primary_csv(data_root / "endpoint_personas-desaparecidas"))
    des_vuln = StringDict("No especificado")
    des_cols: dict[str, list[Any]] = {
        "fecha": [],
        "anio": [],
        "mes": [],
        "sexo": [],
        "activo": [],
        "vulnerable": [],
        "tieneFoto": [],
        "nombre": [],
    }
    for row in des_rows:
        dt = parse_iso_dt(row.get("fechaDesaparecido"))
        fecha_str = dt.strftime("%Y-%m-%d") if dt else ""
        anio = dt.year if dt else -1
        mes = dt.month if dt else 0
        sexo = parse_sexo_code(row.get("persona_sexo"))
        activo = parse_bool_flag(row.get("activo"))
        v_raw = norm_text(row.get("persona_poblacionVulnerableId"))
        v_label = VULNERABLE_LABELS.get(v_raw, f"Código {v_raw}" if v_raw else "")
        tiene_foto = 1 if (norm_text(row.get("fotografiaMsFileId")) or norm_text(row.get("persona_fotoMsFileId"))) else 0
        nombre = norm_text(
            " ".join(
                p
                for p in (
                    row.get("persona_nombres"),
                    row.get("persona_primerApellido"),
                    row.get("persona_segundoApellido"),
                )
                if norm_text(p)
            )
        )
        des_cols["fecha"].append(fecha_str)
        des_cols["anio"].append(anio)
        des_cols["mes"].append(mes)
        des_cols["sexo"].append(sexo)
        des_cols["activo"].append(activo)
        des_cols["vulnerable"].append(des_vuln.get_id(v_label))
        des_cols["tieneFoto"].append(tiene_foto)
        des_cols["nombre"].append(nombre)

    write_json(
        out_dir / "desaparecidas.json",
        {
            "meta": {
                "slug": "endpoint_personas-desaparecidas",
                "totalRows": len(des_rows),
            },
            "dicts": {
                "vulnerable": des_vuln.items,
            },
            "cols": des_cols,
        },
    )

    # 8. Perdida de Dominio de Bienes
    pdb_rows = read_csv_rows(find_primary_csv(data_root / "endpoint_perdida-dominio-bienes"))
    pdb_tipo = StringDict("Sin dato")
    pdb_muni = StringDict("Sin dato")
    pdb_cols: dict[str, list[Any]] = {
        "anio": [],
        "mes": [],
        "tipoBien": [],
        "depto": [],
        "deptoInferido": [],
        "muni": [],
        "tieneCaract": [],
        "nombre": [],
        "casoCud": [],
    }
    pdb_explicit_geo = 0
    pdb_inferred_geo = 0
    for row in pdb_rows:
        dt = parse_iso_dt(row.get("creadoEn"))
        anio = dt.year if dt else -1
        mes = dt.month if dt else 0
        depto_explicit = norm_depto(row.get("ubicacion_departamento"))
        if depto_explicit >= 0:
            depto_idx = depto_explicit
            depto_inf = 0
            pdb_explicit_geo += 1
        else:
            depto_idx, _ = infer_depto_from_cud(row.get("caso_cud"))
            depto_inf = 1 if depto_idx >= 0 else 0
            if depto_inf:
                pdb_inferred_geo += 1

        caract_raw = norm_text(row.get("caracteristicasBienes"))
        tiene_caract = 1 if caract_raw and caract_raw != "[]" else 0

        pdb_cols["anio"].append(anio)
        pdb_cols["mes"].append(mes)
        pdb_cols["tipoBien"].append(pdb_tipo.get_id(row.get("tipoBien_nombre")))
        pdb_cols["depto"].append(depto_idx)
        pdb_cols["deptoInferido"].append(depto_inf)
        pdb_cols["muni"].append(pdb_muni.get_id(row.get("ubicacion_municipio")))
        pdb_cols["tieneCaract"].append(tiene_caract)
        pdb_cols["nombre"].append(norm_text(row.get("nombre")))
        pdb_cols["casoCud"].append(norm_text(row.get("caso_cud")))

    write_json(
        out_dir / "perdida-dominio.json",
        {
            "meta": {
                "slug": "endpoint_perdida-dominio-bienes",
                "totalRows": len(pdb_rows),
                "explicitGeoCount": pdb_explicit_geo,
                "inferredGeoCount": pdb_inferred_geo,
                "deptos": DEPTOS,
                "deptoLabels": DEPTO_LABELS,
            },
            "dicts": {
                "tipoBien": pdb_tipo.items,
                "muni": pdb_muni.items,
            },
            "cols": pdb_cols,
        },
    )

    # 9. Edictos Judiciales (combine all edictos_*.csv and deduplicate by id)
    edictos_dir = data_root / "endpoint_edictos"
    edictos_files = sorted(edictos_dir.glob("edictos_*.csv"))
    ed_by_id: dict[str, dict[str, str]] = {}
    ed_raw_total = 0
    for fpath in edictos_files:
        for row in read_csv_rows(fpath):
            ed_raw_total += 1
            eid = norm_text(row.get("id"))
            if eid:
                ed_by_id[eid] = row

    ed_ym = StringDict("Sin fecha")
    ed_act = StringDict("Sin dato")
    ed_muni = StringDict("Sin dato")
    ed_ofi = StringDict("Sin dato")
    ed_cols: dict[str, list[Any]] = {
        "fecha": [],
        "anioMes": [],
        "actividad": [],
        "depto": [],
        "muni": [],
        "oficina": [],
        "activo": [],
        "casoCud": [],
    }
    for eid in sorted(ed_by_id.keys(), key=lambda x: parse_int(x, 0), reverse=True):
        row = ed_by_id[eid]
        dt = parse_iso_dt(row.get("creadoEn"))
        fecha_str = dt.strftime("%Y-%m-%d") if dt else ""
        ym_str = dt.strftime("%Y-%m") if dt else ""
        ed_cols["fecha"].append(fecha_str)
        ed_cols["anioMes"].append(ed_ym.get_id(ym_str))
        ed_cols["actividad"].append(ed_act.get_id(row.get("caso_actividad")))
        ed_cols["depto"].append(norm_depto(row.get("ubicacion_departamento")))
        ed_cols["muni"].append(ed_muni.get_id(row.get("ubicacion_municipio")))
        ed_cols["oficina"].append(ed_ofi.get_id(row.get("ubicacion_oficina")))
        ed_cols["activo"].append(parse_bool_flag(row.get("activo")))
        ed_cols["casoCud"].append(norm_text(row.get("caso_cud")))

    write_json(
        out_dir / "edictos.json",
        {
            "meta": {
                "slug": "endpoint_edictos",
                "totalRows": len(ed_by_id),
                "rawRows": ed_raw_total,
                "sourceFiles": [p.name for p in edictos_files],
                "deptos": DEPTOS,
                "deptoLabels": DEPTO_LABELS,
            },
            "dicts": {
                "anioMes": ed_ym.items,
                "actividad": ed_act.items,
                "muni": ed_muni.items,
                "oficina": ed_ofi.items,
            },
            "cols": ed_cols,
        },
    )

    # 10. Consolidated OKF catalog summary for footer/methodology
    dataset_dirs = [
        "casos-registrados-2025",
        "casos-cerrados--2025",
        "violencia-domestica-2025",
        "delitos-de-genero-y-violencia-2025",
        "delitos-por-robo-2025",
        "delitos-en-ambientes-digitales",
        "endpoint_personas-rebeldia",
        "personas-en-rebeldia",
        "endpoint_personas-desaparecidas",
        "endpoint_perdida-dominio-bienes",
        "endpoint_edictos",
    ]
    catalog = {
        "datasets": {
            slug: read_datapackage_meta(data_root / slug)
            for slug in dataset_dirs
            if (data_root / slug).is_dir()
        },
        "summary": {
            "abiertosCerradosTotal": len(all_hashes),
            "violenciaDomestica": vd_count,
            "generoViolencia": gv_count,
            "robo": len(robo_deduped),
            "ambientesDigitales": len(ad_deduped),
            "rebeldia": len(reb_rows),
            "desaparecidas": len(des_rows),
            "perdidaDominio": len(pdb_rows),
            "edictos": len(ed_by_id),
        },
    }
    write_json(out_dir / "catalog.json", catalog)
    return catalog["summary"]


def main() -> int:
    parser = argparse.ArgumentParser(description="Build dashboard JSON artifacts from data/.")
    parser.add_argument("--data-root", type=Path, default=DEFAULT_DATA_ROOT)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR)
    args = parser.parse_args()
    summary = build_all(data_root=args.data_root, out_dir=args.out_dir)
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
