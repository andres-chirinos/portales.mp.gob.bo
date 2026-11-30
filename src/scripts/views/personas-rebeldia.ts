import {
  DEPTOS,
  EDAD_GRUPOS,
  ageGroupIndex,
  aggregateByDepto,
  fmtInt,
  fmtPct,
  loadBoliviaGeo,
  loadDataset,
  medianFromNumbers,
  updateProvenanceCount,
} from "../../lib/ojs/data";
import {
  PALETTE,
  cardWidth,
  plotBinnedBars,
  plotBoliviaChoropleth,
  plotSimpleHorizontalBars,
  renderKpiStrip,
} from "../../lib/ojs/charts";
import {
  addRadioFilter,
  addSectionHeading,
  addSelectFilter,
  createFilterController,
} from "../../lib/ojs/filters";
import { DEPTO_LABELS } from "../../lib/ojs/data";
import { createOjsWorkspace } from "../../lib/ojs/runtime";

interface RebeldiaDataset {
  meta: {
    totalRows: number;
    portalRowCount: number;
    inferredDeptoCount: number;
    cudTipoLabels: string[];
  };
  cols: {
    anio: number[];
    mes: number[];
    edad: number[];
    activo: number[];
    depto: number[];
    deptoInferido: number[];
    cudTipo: number[];
  };
}

const CODIGO_TIPO_LABELS = ["Numeración nacional", "Código regional antiguo", "Otro formato"];

async function init() {
  const ds = await loadDataset<RebeldiaDataset>("rebeldia.json");
  updateProvenanceCount(ds.meta.totalRows, `listado público: ${fmtInt(ds.meta.portalRowCount)}`);

  const ws = createOjsWorkspace();
  const ctrl = createFilterController(ws);
  ws.calc("boliviaGeo", [], () => loadBoliviaGeo());

  const { cols } = ds;
  const years = Array.from(new Set(cols.anio.filter((y) => y >= 1980))).sort((a, b) => b - a).map(String);

  addSectionHeading("core", "Estado y territorio");
  addRadioFilter(ws, ctrl, {
    name: "activo",
    label: "Estado en registro",
    section: "core",
    options: ["Todos", "Activo", "Inactivo"],
  });

  addSelectFilter(ws, ctrl, {
    name: "depto",
    label: "Departamento (estimado)",
    section: "core",
    options: ["Todos", ...DEPTOS, "Sin ubicación"],
    format: (v) => {
      if (v === "Todos") return "Todos";
      if (v === "Sin ubicación") return "Sin código territorial";
      const idx = DEPTOS.indexOf(v as (typeof DEPTOS)[number]);
      return idx >= 0 ? DEPTO_LABELS[idx] : v;
    },
  });

  addSelectFilter(ws, ctrl, {
    name: "anio",
    label: "Año de inicio",
    section: "more",
    options: ["Todos", ...years],
  });

  addSelectFilter(ws, ctrl, {
    name: "cudTipo",
    label: "Tipo de código de caso",
    section: "more",
    options: ["Todos", ...CODIGO_TIPO_LABELS],
  });

  const filterNames = ["activo", "depto", "anio", "cudTipo"];
  const deptoIdxMap = new Map<string, number>(DEPTOS.map((d, i) => [d, i]));

  ws.calc("filteredIndices", filterNames, (activo: string, depto: string, anio: string, cudTipo: string) => {
    const selAct = activo === "Activo" ? 1 : activo === "Inactivo" ? 0 : -1;
    const selDepto = depto === "Sin ubicación" ? -2 : depto !== "Todos" ? deptoIdxMap.get(depto) ?? -1 : -1;
    const selAnio = anio !== "Todos" ? Number(anio) : -1;
    const selCudTipo = cudTipo !== "Todos" ? CODIGO_TIPO_LABELS.indexOf(cudTipo) : -1;

    const out: number[] = [];
    const n = cols.activo.length;
    for (let i = 0; i < n; i++) {
      if (selAct >= 0 && cols.activo[i] !== selAct) continue;
      if (selDepto === -2 && cols.depto[i] >= 0) continue;
      if (selDepto >= 0 && cols.depto[i] !== selDepto) continue;
      if (selAnio >= 0 && cols.anio[i] !== selAnio) continue;
      if (selCudTipo >= 0 && cols.cudTipo[i] !== selCudTipo) continue;
      out.push(i);
    }

    ctrl.updateStateUI({ activo, depto, anio, cudTipo }, out.length, n);
    return out;
  });

  ws.effect("kpiRender", ["filteredIndices"], (idx: number[]) => {
    let act = 0;
    let inf = 0;
    const ages: number[] = [];
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      if (cols.activo[i] === 1) act++;
      if (cols.depto[i] >= 0) inf++;
      if (cols.edad[i] >= 0) ages.push(cols.edad[i]);
    }
    const medAge = medianFromNumbers(ages);
    renderKpiStrip("obs-kpis", [
      { label: "Registros filtrados", value: fmtInt(idx.length), note: "Registro público Justicia Libre" },
      { label: "Declaratorias activas", value: fmtInt(act), note: idx.length ? fmtPct(act / idx.length) : "N/D", tone: "alert" },
      { label: "Edad típica al inicio", value: medAge !== null ? `${medAge.toFixed(0)} años` : "N/D", note: `${fmtInt(ages.length)} con edad` },
      { label: "Con ubicación estimada", value: fmtInt(inf), note: idx.length ? `${fmtPct(inf / idx.length)} con distrito` : "N/D", tone: "accent" },
    ]);
    return idx.length;
  });

  ws.cell("chart-anual", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const byYear = new Map<number, { act: number; inact: number }>();
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      const y = cols.anio[i];
      if (y < 2010) continue;
      const cur = byYear.get(y) ?? { act: 0, inact: 0 };
      if (cols.activo[i] === 1) cur.act++;
      else cur.inact++;
      byYear.set(y, cur);
    }
    const sorted = Array.from(byYear.entries()).sort((a, b) => a[0] - b[0]);
    const bins = sorted.map(([y, v]) => ({ label: String(y), count: v.act, secondary: v.inact }));
    return plotBinnedBars(bins, cardWidth("chart-anual", w, 0.56), {
      xLabel: "Año de inicio del proceso (desde 2010)",
      yLabel: "Personas",
      legend: ["Activo", "Inactivo"],
      colors: [PALETTE.open, PALETTE.neutral],
    });
  });

  ws.cell("chart-edad", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const counts = new Uint32Array(6);
    for (let k = 0; k < idx.length; k++) {
      counts[ageGroupIndex(cols.edad[idx[k]])]++;
    }
    const bins = EDAD_GRUPOS.map((label, g) => ({ label, count: counts[g] }));
    return plotBinnedBars(bins, cardWidth("chart-edad", w, 0.4), {
      xLabel: "Edad al inicio del proceso",
      yLabel: "Registros",
      color: PALETTE.closed,
    });
  });

  ws.cell("chart-mapa", ["filteredIndices", "boliviaGeo", "depto", "mainWidth"], (idx: number[], geo: GeoJSON.FeatureCollection, depto: string, w: number) => {
    const stats = aggregateByDepto(idx, cols.depto);
    const sinDepto = idx.filter((i) => cols.depto[i] < 0).length;
    return plotBoliviaChoropleth(geo, stats, {
      width: cardWidth("chart-mapa", w, 0.48),
      metric: "total",
      selectedDepto: depto,
      onSelectDepto: (dep) => ctrl.setFilter("depto", dep),
      inferredNote: `Estimado según código de caso (${fmtInt(sinDepto)} sin código territorial)`,
    });
  });

  ws.cell("chart-cud-tipo", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const counts = new Uint32Array(CODIGO_TIPO_LABELS.length);
    for (let k = 0; k < idx.length; k++) {
      const ct = cols.cudTipo[idx[k]];
      if (ct >= 0 && ct < counts.length) counts[ct]++;
    }
    const rows = CODIGO_TIPO_LABELS
      .map((label, i) => ({ label, count: counts[i] }))
      .sort((a, b) => b.count - a.count);
    return plotSimpleHorizontalBars(rows, cardWidth("chart-cud-tipo", w, 0.48), {
      color: PALETTE.closed,
      marginLeft: 175,
      xLabel: "Registros",
    });
  });
}

init().catch(console.error);
