export const DEPTOS = [
  "BENI",
  "CHUQUISACA",
  "COCHABAMBA",
  "LA PAZ",
  "ORURO",
  "PANDO",
  "POTOSI",
  "SANTA CRUZ",
  "TARIJA",
] as const;

export const DEPTO_LABELS = [
  "Beni",
  "Chuquisaca",
  "Cochabamba",
  "La Paz",
  "Oruro",
  "Pando",
  "Potosí",
  "Santa Cruz",
  "Tarija",
] as const;

export const DEPTO_NAME_TO_IDX = new Map<string, number>(DEPTOS.map((d, i) => [d, i]));

export const MESES_CORTOS = [
  "",
  "Ene",
  "Feb",
  "Mar",
  "Abr",
  "May",
  "Jun",
  "Jul",
  "Ago",
  "Sep",
  "Oct",
  "Nov",
  "Dic",
];

export const MESES_LARGOS = [
  "",
  "Enero",
  "Febrero",
  "Marzo",
  "Abril",
  "Mayo",
  "Junio",
  "Julio",
  "Agosto",
  "Septiembre",
  "Octubre",
  "Noviembre",
  "Diciembre",
];

export const SEXO_LABELS = ["Sin dato", "Mujer", "Hombre"] as const;
export const SEXO_CORTOS = ["Sin dato", "F", "M"] as const;

export const EDAD_GRUPOS = ["0-17", "18-29", "30-44", "45-59", "60+", "Sin dato"] as const;

const fetchCache = new Map<string, Promise<unknown>>();

export function getBaseUrl(): string {
  const raw = document.body?.dataset?.baseUrl || "/";
  return raw.endsWith("/") ? raw : `${raw}/`;
}

export function assetUrl(relPath: string): string {
  return `${getBaseUrl()}${relPath.replace(/^\/+/, "")}`;
}

export function fetchJsonCached<T>(relPath: string): Promise<T> {
  const url = assetUrl(relPath);
  const existing = fetchCache.get(url);
  if (existing) return existing as Promise<T>;
  const promise = fetch(url).then((res) => {
    if (!res.ok) throw new Error(`HTTP ${res.status} al cargar ${relPath}`);
    return res.json() as Promise<T>;
  });
  fetchCache.set(url, promise);
  return promise;
}

export function loadDataset<T = any>(fileName: string): Promise<T> {
  return fetchJsonCached<T>(`dashboard-data/${fileName}`);
}

export function loadBoliviaGeo(): Promise<GeoJSON.FeatureCollection> {
  return fetchJsonCached<GeoJSON.FeatureCollection>("geo/bolivia-departamentos.geojson");
}

// Bit-packed flag helpers: bit 0=flagrancia, bit 1=menores, bits 2-3=vSexo, bits 4-5=dSexo
export const getFlagrancia = (flags: number): boolean => (flags & 1) !== 0;
export const getMenores = (flags: number): boolean => (flags & 2) !== 0;
export const getVSexo = (flags: number): number => (flags >> 2) & 3;
export const getDSexo = (flags: number): number => (flags >> 4) & 3;

export const fmtInt = (n: number | null | undefined): string =>
  typeof n === "number" && Number.isFinite(n) ? Math.round(n).toLocaleString("es-BO") : "N/D";

export const fmtPct = (ratio: number | null | undefined, digits = 1): string =>
  typeof ratio === "number" && Number.isFinite(ratio) ? `${(ratio * 100).toFixed(digits)}%` : "N/D";

export const fmtDays = (days: number | null | undefined): string =>
  typeof days === "number" && Number.isFinite(days) ? `${days.toFixed(0)} d` : "N/D";

export function ageGroupIndex(age: number): number {
  if (age < 0) return 5;
  if (age < 18) return 0;
  if (age < 30) return 1;
  if (age < 45) return 2;
  if (age < 60) return 3;
  return 4;
}

export function medianFromNumbers(values: number[]): number | null {
  if (!values.length) return null;
  const sorted = values.slice().sort((a, b) => a - b);
  const mid = sorted.length >> 1;
  return sorted.length % 2 === 1 ? sorted[mid] : (sorted[mid - 1] + sorted[mid]) / 2;
}

export function updateProvenanceCount(totalRows: number, extraText?: string): void {
  const el = document.getElementById("obs-provenance");
  if (!el) return;
  const span = document.createElement("span");
  span.style.color = "var(--ink-subtle)";
  span.textContent = `· ${fmtInt(totalRows)} registros${extraText ? ` (${extraText})` : ""}`;
  el.appendChild(span);
}

/**
 * Compute sorted {key, idx, label, count} distribution from an integer index column.
 */
export function countByDict(
  indices: ArrayLike<number>,
  col: number[],
  dict: string[],
  limit?: number
): { idx: number; label: string; count: number }[] {
  const counts = new Uint32Array(dict.length);
  for (let k = 0; k < indices.length; k++) {
    const val = col[indices[k]];
    if (val >= 0 && val < dict.length) counts[val]++;
  }
  const out: { idx: number; label: string; count: number }[] = [];
  for (let i = 0; i < dict.length; i++) {
    if (counts[i] > 0) out.push({ idx: i, label: dict[i], count: counts[i] });
  }
  out.sort((a, b) => b.count - a.count);
  return limit ? out.slice(0, limit) : out;
}

/**
 * Aggregate Abierto (estado === 0) vs Cerrado (estado > 0) by a dictionary column.
 */
export function aggregateOpenClosedByDict(
  indices: ArrayLike<number>,
  col: number[],
  estadoCol: number[],
  dict: string[]
): { idx: number; label: string; abiertos: number; cerrados: number; total: number; tasaCierre: number }[] {
  const ab = new Uint32Array(dict.length);
  const ce = new Uint32Array(dict.length);
  for (let k = 0; k < indices.length; k++) {
    const i = indices[k];
    const val = col[i];
    if (val < 0 || val >= dict.length) continue;
    if (estadoCol[i] === 0) ab[val]++;
    else ce[val]++;
  }
  const out: { idx: number; label: string; abiertos: number; cerrados: number; total: number; tasaCierre: number }[] = [];
  for (let id = 0; id < dict.length; id++) {
    const total = ab[id] + ce[id];
    if (total > 0) {
      out.push({
        idx: id,
        label: dict[id],
        abiertos: ab[id],
        cerrados: ce[id],
        total,
        tasaCierre: ce[id] / total,
      });
    }
  }
  out.sort((a, b) => b.total - a.total);
  return out;
}

/**
 * Aggregate counts by Bolivia department index (0..8), with optional Abierto/Cerrado split.
 */
export function aggregateByDepto(
  indices: ArrayLike<number>,
  deptoCol: number[],
  estadoCol?: number[]
): { deptoIdx: number; departamento: string; label: string; total: number; abiertos: number; cerrados: number; tasaCierre: number }[] {
  const ab = new Uint32Array(9);
  const ce = new Uint32Array(9);
  for (let k = 0; k < indices.length; k++) {
    const i = indices[k];
    const d = deptoCol[i];
    if (d < 0 || d > 8) continue;
    if (!estadoCol || estadoCol[i] > 0) ce[d]++;
    else ab[d]++;
  }
  return DEPTOS.map((departamento, deptoIdx) => {
    const abiertos = estadoCol ? ab[deptoIdx] : 0;
    const cerrados = estadoCol ? ce[deptoIdx] : 0;
    const total = estadoCol ? abiertos + cerrados : ce[deptoIdx];
    return {
      deptoIdx,
      departamento,
      label: DEPTO_LABELS[deptoIdx],
      total,
      abiertos,
      cerrados,
      tasaCierre: total > 0 && estadoCol ? cerrados / total : 0,
    };
  });
}
