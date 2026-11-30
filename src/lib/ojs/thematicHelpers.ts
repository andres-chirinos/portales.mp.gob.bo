import * as Inputs from "@observablehq/inputs";
import {
  EDAD_GRUPOS,
  MESES_CORTOS,
  MESES_LARGOS,
  SEXO_LABELS,
  ageGroupIndex,
  aggregateByDepto,
  aggregateOpenClosedByDict,
  fmtDays,
  fmtInt,
  fmtPct,
  getDSexo,
  getVSexo,
  loadBoliviaGeo,
  medianFromNumbers,
} from "./data";
import {
  PALETTE,
  cardWidth,
  plotBinnedBars,
  plotBoliviaChoropleth,
  plotHourlyBars,
  plotMonthlyComparison,
  plotSexHeatmap,
  plotStackedHorizontalBars,
  renderKpiStrip,
  renderPaginatedTable,
} from "./charts";
import {
  addGeoCascadeFilters,
  addRadioFilter,
  addSectionHeading,
  addSelectFilter,
  addTextFilter,
  type FilterController,
} from "./filters";
import { escapeHtml, type OjsWorkspace } from "./runtime";

export interface ThematicDataset {
  meta: {
    slug: string;
    totalRows: number;
    rawRows?: number;
    validCoords?: number;
    missingCoords?: number;
    outOfBoundsCoords?: number;
    placeholderFields?: string[];
  };
  dicts: {
    delito?: string[];
    muni: string[];
    tipo: string[];
    vEdu?: string[];
    aEdu?: string[];
    vDisc?: string[];
  };
  cols: {
    delito?: number[];
    estado: number[];
    cierreMes: number[];
    diasCierre: number[];
    tipo: number[];
    flags: number[];
    depto: number[];
    muni: number[];
    regMes: number[];
    hechoHora: number[];
    vEdad: number[];
    aEdad?: number[];
    dEdad?: number[];
    vEdu?: number[];
    aEdu?: number[];
    vDisc?: number[];
    lat?: (number | null)[];
    lon?: (number | null)[];
    denunciaFecha?: string[];
  };
}

export function registerThematicFilters(
  ws: OjsWorkspace,
  ctrl: FilterController,
  ds: ThematicDataset,
  opts: { hasDelito: boolean; secondarySexLabel: string }
): string[] {
  const filterNames: string[] = [];

  if (opts.hasDelito && ds.dicts.delito) {
    addSectionHeading("core", "Delito y estado");
    addTextFilter(ws, ctrl, {
      name: "qDelito",
      label: "Buscar delito",
      section: "core",
      placeholder: "Ej. Violación, Robo agravado…",
    });
    filterNames.push("qDelito");
    const delitoOpts = [
      "Todos",
      ...ds.dicts.delito.filter((d) => d !== "Sin dato").sort((a, b) => a.localeCompare(b, "es")),
    ];
    addSelectFilter(ws, ctrl, {
      name: "delito",
      label: "Delito",
      section: "core",
      options: delitoOpts,
    });
    filterNames.push("delito");
  } else {
    addSectionHeading("core", "Estado procesal");
  }

  addRadioFilter(ws, ctrl, {
    name: "estado",
    label: "Estado del caso",
    section: "core",
    options: ["Todos", "Abierto", "Cerrado"],
  });
  filterNames.push("estado");

  addGeoCascadeFilters(ws, ctrl, {
    deptoCol: ds.cols.depto,
    muniCol: ds.cols.muni,
    muniDict: ds.dicts.muni,
  });
  filterNames.push("depto", "muni");

  // Secondary filters inside "Más filtros"
  addSelectFilter(ws, ctrl, {
    name: "mes",
    label: "Mes de denuncia",
    section: "more",
    options: ["Todos", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"],
    format: (v) => (v === "Todos" ? "Todos los meses" : MESES_LARGOS[Number(v)] ?? v),
  });
  filterNames.push("mes");

  addRadioFilter(ws, ctrl, {
    name: "vSexo",
    label: "Sexo víctima",
    section: "more",
    options: ["Todos", "F", "M", "Sin dato"],
    format: (v) => (v === "F" ? "Mujer" : v === "M" ? "Hombre" : v),
  });
  filterNames.push("vSexo");

  addRadioFilter(ws, ctrl, {
    name: "dSexo",
    label: opts.secondarySexLabel,
    section: "more",
    options: ["Todos", "M", "F", "Sin dato"],
    format: (v) => (v === "F" ? "Mujer" : v === "M" ? "Hombre" : v),
  });
  filterNames.push("dSexo");

  const tipoOpts = ["Todos", ...ds.dicts.tipo.filter((t) => t !== "Sin dato")];
  addSelectFilter(ws, ctrl, {
    name: "tipo",
    label: "Tipo de denuncia",
    section: "more",
    options: tipoOpts,
  });
  filterNames.push("tipo");

  addRadioFilter(ws, ctrl, {
    name: "flagrancia",
    label: "Flagrancia",
    section: "more",
    options: ["Todos", "Si", "No"],
  });
  filterNames.push("flagrancia");

  addRadioFilter(ws, ctrl, {
    name: "menores",
    label: "Involucra menores",
    section: "more",
    options: ["Todos", "Si", "No"],
  });
  filterNames.push("menores");

  return filterNames;
}

export function defineThematicCommonCells(
  ws: OjsWorkspace,
  ctrl: FilterController,
  ds: ThematicDataset,
  filterNames: string[],
  opts: {
    hasDelito: boolean;
    secondarySexAxis: string;
  }
): void {
  const { cols, dicts } = ds;
  ws.calc("boliviaGeo", [], () => loadBoliviaGeo());
  const deptoIdxMap = new Map<string, number>([
    ["BENI", 0], ["CHUQUISACA", 1], ["COCHABAMBA", 2], ["LA PAZ", 3],
    ["ORURO", 4], ["PANDO", 5], ["POTOSI", 6], ["SANTA CRUZ", 7], ["TARIJA", 8],
  ]);

  ws.calc("filteredIndices", filterNames, (...vals: string[]) => {
    const f: Record<string, string> = {};
    filterNames.forEach((n, idx) => (f[n] = vals[idx] ?? "Todos"));

    const qDel = (f.qDelito ?? "").trim().toLowerCase();
    const selDel = f.delito && f.delito !== "Todos" ? dicts.delito?.indexOf(f.delito) ?? -1 : -1;
    const selEstado = f.estado === "Abierto" ? 0 : f.estado === "Cerrado" ? 1 : -1;
    const selDepto = f.depto && f.depto !== "Todos" ? deptoIdxMap.get(f.depto) ?? -1 : -1;
    const selMuni = f.muni && f.muni !== "Todos" ? dicts.muni.indexOf(f.muni) : -1;
    const selMes = f.mes && f.mes !== "Todos" ? Number(f.mes) : -1;
    const selVSex = f.vSexo === "F" ? 1 : f.vSexo === "M" ? 2 : f.vSexo === "Sin dato" ? 0 : -1;
    const selDSex = f.dSexo === "F" ? 1 : f.dSexo === "M" ? 2 : f.dSexo === "Sin dato" ? 0 : -1;
    const selTipo = f.tipo && f.tipo !== "Todos" ? dicts.tipo.indexOf(f.tipo) : -1;
    const selFlag = f.flagrancia === "Si" ? 1 : f.flagrancia === "No" ? 0 : -1;
    const selMen = f.menores === "Si" ? 1 : f.menores === "No" ? 0 : -1;

    const delitoAllowed =
      qDel && dicts.delito
        ? dicts.delito.map((name) => name.toLowerCase().includes(qDel))
        : null;

    const out: number[] = [];
    const n = cols.estado.length;
    for (let i = 0; i < n; i++) {
      if (selEstado >= 0 && cols.estado[i] !== selEstado) continue;
      if (selDepto >= 0 && cols.depto[i] !== selDepto) continue;
      if (selMuni >= 0 && cols.muni[i] !== selMuni) continue;
      if (selMes >= 0 && cols.regMes[i] !== selMes) continue;
      if (selTipo >= 0 && cols.tipo[i] !== selTipo) continue;
      if (selDel >= 0 && cols.delito && cols.delito[i] !== selDel) continue;
      if (delitoAllowed && cols.delito && !delitoAllowed[cols.delito[i]]) continue;

      const fl = cols.flags[i];
      if (selVSex >= 0 && getVSexo(fl) !== selVSex) continue;
      if (selDSex >= 0 && getDSexo(fl) !== selDSex) continue;
      if (selFlag >= 0 && (fl & 1) !== selFlag) continue;
      if (selMen >= 0 && ((fl >> 1) & 1) !== selMen) continue;

      out.push(i);
    }

    ctrl.updateStateUI(f, out.length, n);
    return out;
  });

  // KPI strip
  ws.effect("kpiRender", ["filteredIndices"], (idx: number[]) => {
    let ab = 0;
    let ce = 0;
    const durs: number[] = [];
    const vAges: number[] = [];
    let munisSet = new Set<number>();
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      if (cols.estado[i] === 0) ab++;
      else {
        ce++;
        if (cols.diasCierre[i] >= 0) durs.push(cols.diasCierre[i]);
      }
      if (cols.vEdad[i] >= 0) vAges.push(cols.vEdad[i]);
      if (cols.muni[i] > 0) munisSet.add(cols.muni[i]);
    }
    const medDias = medianFromNumbers(durs);
    const medEdad = medianFromNumbers(vAges);
    renderKpiStrip("obs-kpis", [
      { label: "Casos filtrados", value: fmtInt(idx.length), note: `${fmtInt(munisSet.size)} municipios` },
      { label: "Abiertos", value: fmtInt(ab), note: idx.length ? fmtPct(ab / idx.length) : "N/D", tone: "alert" },
      { label: "Cerrados", value: fmtInt(ce), note: `Tasa: ${idx.length ? fmtPct(ce / idx.length) : "N/D"}`, tone: "accent" },
      { label: "Tiempo típico al cierre", value: fmtDays(medDias), note: `${fmtInt(durs.length)} casos cerrados` },
      { label: "Edad típica víctima", value: medEdad !== null ? `${medEdad.toFixed(0)} años` : "N/D", note: `${fmtInt(vAges.length)} con edad` },
    ]);
    return idx.length;
  });

  // Map metric selector
  const mapCtrlEl = document.getElementById("map-controls");
  if (mapCtrlEl) {
    ws.viewof("mapMetric", mapCtrlEl, [], () =>
      Inputs.select(
        ["total", "tasaCierre", "abiertos"],
        {
          value: "total",
          format: (m: string) =>
            m === "tasaCierre" ? "Tasa de cierre %" : m === "abiertos" ? "Casos abiertos" : "Total casos",
        }
      )
    );
  } else {
    ws.calc("mapMetric", [], () => "total");
  }

  // Monthly comparison (Denuncias vs Cierres 2025)
  ws.cell("chart-mensual", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const regM = new Uint32Array(13);
    const cieM = new Uint32Array(13);
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      const rm = cols.regMes[i];
      if (rm >= 1 && rm <= 12) regM[rm]++;
      const cm = cols.cierreMes[i];
      if (cm >= 1 && cm <= 12) cieM[cm]++;
    }
    const series = [];
    for (let m = 1; m <= 12; m++) {
      series.push({ mes: MESES_CORTOS[m], mesNum: m, serie: "Denuncias", casos: regM[m] });
      series.push({ mes: MESES_CORTOS[m], mesNum: m, serie: "Cierres 2025", casos: cieM[m] });
    }
    return plotMonthlyComparison(series, cardWidth("chart-mensual", w, 0.48), {
      domainColors: { Denuncias: PALETTE.open, "Cierres 2025": PALETTE.closed },
    });
  });

  // Hourly pattern
  ws.cell("chart-horario", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const ab = new Uint32Array(24);
    const ce = new Uint32Array(24);
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      const h = cols.hechoHora[i];
      if (h >= 0 && h <= 23) {
        if (cols.estado[i] === 0) ab[h]++;
        else ce[h]++;
      }
    }
    const rows = Array.from({ length: 24 }, (_, hora) => ({
      hora,
      abiertos: ab[hora],
      cerrados: ce[hora],
      count: ab[hora] + ce[hora],
    }));
    return plotHourlyBars(rows, cardWidth("chart-horario", w, 0.48), true);
  });

  // Bolivia Choropleth
  ws.cell("chart-mapa", ["filteredIndices", "boliviaGeo", "mapMetric", "depto", "mainWidth"], (idx: number[], geo: GeoJSON.FeatureCollection, metric: "total" | "tasaCierre" | "abiertos", selectedDepto: string, w: number) => {
    const stats = aggregateByDepto(idx, cols.depto, cols.estado);
    return plotBoliviaChoropleth(geo, stats, {
      width: cardWidth("chart-mapa", w, 0.48),
      metric,
      selectedDepto,
      onSelectDepto: (dep) => ctrl.setFilter("depto", dep),
    });
  });

  // Top municipios table
  ws.cell("chart-municipios", ["filteredIndices"], (idx: number[]) => {
    const rows = aggregateOpenClosedByDict(idx, cols.muni, cols.estado, dicts.muni).filter(
      (r) => r.label !== "Sin dato"
    );
    return renderPaginatedTable(
      rows,
      [
        { label: "Municipio", render: (r) => escapeHtml(r.label) },
        { label: "Abiertos", align: "right", render: (r) => fmtInt(r.abiertos) },
        { label: "Cerrados", align: "right", render: (r) => fmtInt(r.cerrados) },
        { label: "Total", align: "right", render: (r) => `<strong>${fmtInt(r.total)}</strong>` },
        { label: "% Cierre", align: "right", render: (r) => fmtPct(r.tasaCierre) },
      ],
      { pageSize: 10 }
    );
  });

  // Sex matrix heatmap
  ws.cell("chart-sexo-matriz", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const mat = Array.from({ length: 3 }, () => [0, 0, 0]);
    for (let k = 0; k < idx.length; k++) {
      const fl = cols.flags[idx[k]];
      mat[getDSexo(fl)][getVSexo(fl)]++;
    }
    const cells: { x: string; y: string; count: number }[] = [];
    for (let y = 0; y < 3; y++) {
      for (let x = 0; x < 3; x++) {
        cells.push({ x: SEXO_LABELS[x], y: SEXO_LABELS[y], count: mat[y][x] });
      }
    }
    return plotSexHeatmap(cells, cardWidth("chart-sexo-matriz", w, 0.48), {
      xLabel: "Sexo víctima",
      yLabel: opts.secondarySexAxis,
    });
  });

  // Victim age groups
  ws.cell("chart-edad-victima", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const ab = new Uint32Array(6);
    const ce = new Uint32Array(6);
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      const g = ageGroupIndex(cols.vEdad[i]);
      if (cols.estado[i] === 0) ab[g]++;
      else ce[g]++;
    }
    const bins = EDAD_GRUPOS.map((label, g) => ({
      label,
      count: ce[g],
      secondary: ab[g],
    }));
    return plotBinnedBars(bins, cardWidth("chart-edad-victima", w, 0.48), {
      xLabel: "Edad de la víctima",
      yLabel: "Casos",
      legend: ["Cerrados", "Abiertos"],
      colors: [PALETTE.closed, PALETTE.open],
    });
  });

  // Tipo de denuncia stacked
  if (document.getElementById("chart-tipo-denuncia")) {
    ws.cell("chart-tipo-denuncia", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
      const rows = aggregateOpenClosedByDict(idx, cols.tipo, cols.estado, dicts.tipo).filter(
        (r) => r.label !== "Sin dato"
      );
      return plotStackedHorizontalBars(rows, cardWidth("chart-tipo-denuncia", w, 0.48), { marginLeft: 135 });
    });
  }

  // Optional delito breakdown
  if (opts.hasDelito && dicts.delito && cols.delito && document.getElementById("chart-delitos")) {
    ws.cell("chart-delitos", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
      const rows = aggregateOpenClosedByDict(idx, cols.delito!, cols.estado, dicts.delito!)
        .filter((r) => r.label !== "Sin dato")
        .slice(0, 14);
      return plotStackedHorizontalBars(rows, cardWidth("chart-delitos", w, 0.94), { maxLabelChars: 48, marginLeft: 260 });
    });
  }
}
