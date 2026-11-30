import * as Inputs from "@observablehq/inputs";
import * as Plot from "@observablehq/plot";
import { withBase } from "../../lib/views";
import {
  DEPTOS,
  MESES_CORTOS,
  MESES_LARGOS,
  aggregateByDepto,
  aggregateOpenClosedByDict,
  fmtDays,
  fmtInt,
  fmtPct,
  getDSexo,
  getVSexo,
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
  plotMonthlyComparison,
  plotStackedHorizontalBars,
  renderKpiStrip,
  renderPaginatedTable,
  wrapWithLegend,
} from "../../lib/ojs/charts";
import {
  addGeoCascadeFilters,
  addRadioFilter,
  addSectionHeading,
  addSelectFilter,
  addTextFilter,
  createFilterController,
} from "../../lib/ojs/filters";
import { createOjsWorkspace, escapeHtml } from "../../lib/ojs/runtime";

interface AbiertosCerradosDataset {
  meta: {
    totalRows: number;
    rawCounts: {
      registradosRows: number;
      registradosUnique: number;
      cerradosRows: number;
      cerradosUnique: number;
    };
  };
  dicts: {
    delito: string[];
    muni: string[];
    tipo: string[];
  };
  cols: {
    delito: number[];
    depto: number[];
    muni: number[];
    estado: number[];
    regAnio: number[];
    regMes: number[];
    cierreMes: number[];
    diasCierre: number[];
    hechoHora: number[];
    tipo: number[];
    flags: number[];
    vEdad: number[];
    dEdad: number[];
    tematica: number[];
  };
}

const TEMATICA_DEFS = [
  { bit: 1, label: "Violencia Doméstica", slug: "violencia-domestica" },
  { bit: 2, label: "Género y Violencia", slug: "genero-violencia" },
  { bit: 4, label: "Delitos por Robo", slug: "delitos-por-robo" },
  { bit: 8, label: "Ambientes Digitales", slug: "ambientes-digitales" },
  { bit: 0, label: "Otros delitos (no temáticos)", slug: "" },
] as const;

async function init() {
  const ds = await loadDataset<AbiertosCerradosDataset>("abiertos-cerrados.json");
  updateProvenanceCount(ds.meta.totalRows, "casos únicos");

  const ws = createOjsWorkspace();
  const ctrl = createFilterController(ws);
  ws.calc("boliviaGeo", [], () => loadBoliviaGeo());

  const { cols, dicts } = ds;

  // Core sidebar filters
  addSectionHeading("core", "Delito y estado");
  addTextFilter(ws, ctrl, {
    name: "qDelito",
    label: "Buscar delito",
    section: "core",
    placeholder: "Ej. Estafa, Lesiones, Robo…",
  });

  const delitoOpts = [
    "Todos",
    ...dicts.delito.filter((d) => d !== "Sin dato").sort((a, b) => a.localeCompare(b, "es")),
  ];
  addSelectFilter(ws, ctrl, {
    name: "delito",
    label: "Delito",
    section: "core",
    options: delitoOpts,
  });

  addSelectFilter(ws, ctrl, {
    name: "estado",
    label: "Estado del caso",
    section: "core",
    options: ["Todos", "Abiertos 2025", "Cerrados 2025", "Cerrados previos", "Solo denuncias de 2025"],
  });

  addGeoCascadeFilters(ws, ctrl, {
    deptoCol: cols.depto,
    muniCol: cols.muni,
    muniDict: dicts.muni,
  });

  // Secondary filters inside "Más filtros"
  addSelectFilter(ws, ctrl, {
    name: "tematica",
    label: "Área temática",
    section: "more",
    options: [
      "Todos",
      "Violencia Doméstica",
      "Género y Violencia",
      "Delitos por Robo",
      "Ambientes Digitales",
      "Otros delitos",
    ],
  });

  addSelectFilter(ws, ctrl, {
    name: "mes",
    label: "Mes (denuncia/cierre)",
    section: "more",
    options: ["Todos", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"],
    format: (v) => (v === "Todos" ? "Todos los meses" : MESES_LARGOS[Number(v)] ?? v),
  });

  addSelectFilter(ws, ctrl, {
    name: "tipo",
    label: "Tipo de denuncia",
    section: "more",
    options: ["Todos", ...dicts.tipo.filter((t) => t !== "Sin dato")],
  });

  addRadioFilter(ws, ctrl, {
    name: "vSexo",
    label: "Sexo víctima",
    section: "more",
    options: ["Todos", "F", "M", "Sin dato"],
    format: (v) => (v === "F" ? "Mujer" : v === "M" ? "Hombre" : v),
  });

  addRadioFilter(ws, ctrl, {
    name: "dSexo",
    label: "Sexo denunciado",
    section: "more",
    options: ["Todos", "M", "F", "Sin dato"],
    format: (v) => (v === "F" ? "Mujer" : v === "M" ? "Hombre" : v),
  });

  addRadioFilter(ws, ctrl, {
    name: "flagrancia",
    label: "Flagrancia",
    section: "more",
    options: ["Todos", "Si", "No"],
  });

  addRadioFilter(ws, ctrl, {
    name: "menores",
    label: "Involucra menores",
    section: "more",
    options: ["Todos", "Si", "No"],
  });

  const filterNames = [
    "qDelito",
    "delito",
    "estado",
    "depto",
    "muni",
    "tematica",
    "mes",
    "tipo",
    "vSexo",
    "dSexo",
    "flagrancia",
    "menores",
  ];

  const deptoIdxMap = new Map<string, number>(DEPTOS.map((d, i) => [d, i]));

  ws.calc("filteredIndices", filterNames, (...vals: string[]) => {
    const f: Record<string, string> = {};
    filterNames.forEach((n, idx) => (f[n] = vals[idx] ?? "Todos"));

    const qDel = (f.qDelito ?? "").trim().toLowerCase();
    const selDel = f.delito !== "Todos" ? dicts.delito.indexOf(f.delito) : -1;
    const selDepto = f.depto !== "Todos" ? deptoIdxMap.get(f.depto) ?? -1 : -1;
    const selMuni = f.muni !== "Todos" ? dicts.muni.indexOf(f.muni) : -1;
    const selMes = f.mes !== "Todos" ? Number(f.mes) : -1;
    const selTipo = f.tipo !== "Todos" ? dicts.tipo.indexOf(f.tipo) : -1;
    const selVSex = f.vSexo === "F" ? 1 : f.vSexo === "M" ? 2 : f.vSexo === "Sin dato" ? 0 : -1;
    const selDSex = f.dSexo === "F" ? 1 : f.dSexo === "M" ? 2 : f.dSexo === "Sin dato" ? 0 : -1;
    const selFlag = f.flagrancia === "Si" ? 1 : f.flagrancia === "No" ? 0 : -1;
    const selMen = f.menores === "Si" ? 1 : f.menores === "No" ? 0 : -1;

    const temMask =
      f.tematica === "Violencia Doméstica"
        ? 1
        : f.tematica === "Género y Violencia"
          ? 2
          : f.tematica === "Delitos por Robo"
            ? 4
            : f.tematica === "Ambientes Digitales"
              ? 8
              : f.tematica === "Otros delitos"
                ? 0
                : -1;

    const delitoAllowed = qDel ? dicts.delito.map((name) => name.toLowerCase().includes(qDel)) : null;

    const out: number[] = [];
    const n = cols.estado.length;
    for (let i = 0; i < n; i++) {
      const est = cols.estado[i];
      if (f.estado === "Abiertos 2025" && est !== 0) continue;
      if (f.estado === "Cerrados 2025" && est !== 1) continue;
      if (f.estado === "Cerrados previos" && est !== 2) continue;
      if (f.estado === "Solo denuncias de 2025" && est === 2) continue;

      if (selDepto >= 0 && cols.depto[i] !== selDepto) continue;
      if (selMuni >= 0 && cols.muni[i] !== selMuni) continue;
      if (selTipo >= 0 && cols.tipo[i] !== selTipo) continue;
      if (selDel >= 0 && cols.delito[i] !== selDel) continue;
      if (delitoAllowed && !delitoAllowed[cols.delito[i]]) continue;

      if (temMask > 0 && (cols.tematica[i] & temMask) === 0) continue;
      if (temMask === 0 && cols.tematica[i] !== 0) continue;

      if (selMes >= 0) {
        const matchMes = est === 2 ? cols.cierreMes[i] === selMes : cols.regMes[i] === selMes;
        if (!matchMes) continue;
      }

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
    let ce25 = 0;
    let cePrev = 0;
    const durs25: number[] = [];
    const dursAll: number[] = [];
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      const est = cols.estado[i];
      if (est === 0) ab++;
      else if (est === 1) {
        ce25++;
        if (cols.diasCierre[i] >= 0) {
          durs25.push(cols.diasCierre[i]);
          dursAll.push(cols.diasCierre[i]);
        }
      } else {
        cePrev++;
        if (cols.diasCierre[i] >= 0) dursAll.push(cols.diasCierre[i]);
      }
    }
    const cohorte25 = ab + ce25;
    const tasa25 = cohorte25 > 0 ? ce25 / cohorte25 : NaN;
    const med25 = medianFromNumbers(durs25);
    const medAll = medianFromNumbers(dursAll);

    renderKpiStrip("obs-kpis", [
      { label: "Casos filtrados", value: fmtInt(idx.length), note: `${fmtInt(cohorte25)} ingresados en 2025` },
      { label: "Abiertos 2025", value: fmtInt(ab), note: cohorte25 ? `${fmtPct(ab / cohorte25)} de 2025` : "N/D", tone: "alert" },
      { label: "Cerrados de 2025", value: fmtInt(ce25), note: `Tasa de cierre: ${fmtPct(tasa25)}`, tone: "accent" },
      { label: "Cerrados de años previos", value: fmtInt(cePrev), note: "Ingresados 2003–2024" },
      { label: "Tiempo típico al cierre (2025)", value: fmtDays(med25), note: `Con años previos: ${fmtDays(medAll)}` },
    ]);
    return idx.length;
  });

  // 1. Cross-join with the 4 thematic datasets
  ws.cell("chart-cruce-tematico", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const stats = TEMATICA_DEFS.map((t) => {
      let ab = 0;
      let ce25 = 0;
      let cePrev = 0;
      const durs: number[] = [];
      for (let k = 0; k < idx.length; k++) {
        const i = idx[k];
        const mask = cols.tematica[i];
        const match = t.bit === 0 ? mask === 0 : (mask & t.bit) !== 0;
        if (!match) continue;
        const est = cols.estado[i];
        if (est === 0) ab++;
        else if (est === 1) {
          ce25++;
          if (cols.diasCierre[i] >= 0) durs.push(cols.diasCierre[i]);
        } else {
          cePrev++;
          if (cols.diasCierre[i] >= 0) durs.push(cols.diasCierre[i]);
        }
      }
      const cohorte = ab + ce25;
      return {
        ...t,
        abiertos: ab,
        cerrados25: ce25,
        cerradosPrev: cePrev,
        total: ab + ce25 + cePrev,
        tasa25: cohorte > 0 ? ce25 / cohorte : 0,
        medianaDias: medianFromNumbers(durs),
      };
    });

    const chartW = cardWidth("chart-cruce-tematico", w, 0.56);
    const flat = stats.flatMap((s) => [
      { label: s.label, estado: "Cerrados 2025", casos: s.cerrados25, total: s.total, tasa: s.tasa25 },
      { label: s.label, estado: "Cerrados previos", casos: s.cerradosPrev, total: s.total, tasa: s.tasa25 },
      { label: s.label, estado: "Abiertos 2025", casos: s.abiertos, total: s.total, tasa: s.tasa25 },
    ]);

    const chart = Plot.plot({
      width: chartW,
      height: 215,
      marginLeft: 175,
      marginRight: 64,
      marginTop: 8,
      marginBottom: 30,
      style: { background: "transparent", fontFamily: "Inter, sans-serif", fontSize: "12px", overflow: "visible" },
      x: { label: "Casos", grid: true, nice: true },
      y: { label: null, domain: stats.map((s) => s.label) },
      color: {
        domain: ["Cerrados 2025", "Cerrados previos", "Abiertos 2025"],
        range: [PALETTE.closed, PALETTE.legacy, PALETTE.open],
      },
      marks: [
        Plot.barX(
          flat,
          Plot.stackX({
            x: "casos",
            y: "label",
            fill: "estado",
            title: (d) => `${d.label}\n${d.estado}: ${fmtInt(d.casos)}\nCierre de ingresos 2025: ${fmtPct(d.tasa)}`,
            tip: true,
          })
        ),
        Plot.text(stats, {
          x: "total",
          y: "label",
          text: (d) => `${fmtInt(d.total)} (${(d.tasa25 * 100).toFixed(0)}%)`,
          dx: 6,
          textAnchor: "start",
          fontSize: 11,
          fill: PALETTE.muted,
        }),
        Plot.ruleX([0], { stroke: PALETTE.border }),
      ],
    });

    const wrap = document.createElement("div");
    wrap.appendChild(
      wrapWithLegend(
        [
          { label: "Cerrados 2025", color: PALETTE.closed },
          { label: "Cerrados años previos", color: PALETTE.legacy },
          { label: "Abiertos 2025", color: PALETTE.open },
        ],
        chart
      )
    );

    const tableWrap = document.createElement("div");
    tableWrap.style.marginTop = "12px";
    tableWrap.appendChild(
      renderPaginatedTable(
        stats,
        [
          {
            label: "Tema especializado",
            render: (r) =>
              r.slug
                ? `<a class="obs-table-link" href="${escapeHtml(withBase(r.slug))}">${escapeHtml(r.label)} →</a>`
                : escapeHtml(r.label),
          },
          { label: "Abiertos 2025", align: "right", render: (r) => fmtInt(r.abiertos) },
          { label: "Cerrados 2025", align: "right", render: (r) => fmtInt(r.cerrados25) },
          { label: "% Cierre 25", align: "right", render: (r) => `<strong>${fmtPct(r.tasa25)}</strong>` },
          { label: "Días típicos", align: "right", render: (r) => fmtDays(r.medianaDias) },
        ],
        { pageSize: 10 }
      )
    );
    wrap.appendChild(tableWrap);
    return wrap;
  });

  // 2. Days to close histogram
  ws.cell("chart-dias-cierre", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const labels = ["0–7 d", "8–30 d", "31–90 d", "91–180 d", "181–365 d", ">365 d"];
    const c25 = new Uint32Array(6);
    const cPrev = new Uint32Array(6);
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      const est = cols.estado[i];
      const d = cols.diasCierre[i];
      if (est === 0 || d < 0) continue;
      const b = d <= 7 ? 0 : d <= 30 ? 1 : d <= 90 ? 2 : d <= 180 ? 3 : d <= 365 ? 4 : 5;
      if (est === 1) c25[b]++;
      else cPrev[b]++;
    }
    const bins = labels.map((label, b) => ({ label, count: c25[b], secondary: cPrev[b] }));
    return plotBinnedBars(bins, cardWidth("chart-dias-cierre", w, 0.4), {
      xLabel: "Días transcurridos entre denuncia y cierre",
      yLabel: "Casos cerrados",
      legend: ["Ingresados en 2025", "Años anteriores"],
      colors: [PALETTE.closed, PALETTE.legacy],
    });
  });

  // Map metric selector
  const mapCtrlEl = document.getElementById("map-controls");
  if (mapCtrlEl) {
    ws.viewof("mapMetric", mapCtrlEl, [], () =>
      Inputs.select(["total", "tasaCierre", "abiertos"], {
        value: "total",
        format: (m: string) =>
          m === "tasaCierre" ? "Tasa de cierre %" : m === "abiertos" ? "Casos abiertos" : "Total casos",
      })
    );
  }

  // 3. Bolivia Choropleth
  ws.cell(
    "chart-mapa",
    ["filteredIndices", "boliviaGeo", "mapMetric", "depto", "mainWidth"],
    (idx: number[], geo: GeoJSON.FeatureCollection, metric: "total" | "tasaCierre" | "abiertos", selectedDepto: string, w: number) => {
      const stats = aggregateByDepto(idx, cols.depto, cols.estado);
      return plotBoliviaChoropleth(geo, stats, {
        width: cardWidth("chart-mapa", w, 0.48),
        metric,
        selectedDepto,
        onSelectDepto: (dep) => ctrl.setFilter("depto", dep),
      });
    }
  );

  // 4. Top municipios table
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

  // 5. Monthly registrations vs closures in 2025
  ws.cell("chart-mensual", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const ing25 = new Uint32Array(13);
    const cie25 = new Uint32Array(13);
    const ciePrev = new Uint32Array(13);
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      const est = cols.estado[i];
      if (est !== 2) {
        const rm = cols.regMes[i];
        if (rm >= 1 && rm <= 12) ing25[rm]++;
      }
      if (est === 1) {
        const cm = cols.cierreMes[i];
        if (cm >= 1 && cm <= 12) cie25[cm]++;
      } else if (est === 2) {
        const cm = cols.cierreMes[i];
        if (cm >= 1 && cm <= 12) ciePrev[cm]++;
      }
    }
    const series = [];
    for (let m = 1; m <= 12; m++) {
      series.push({ mes: MESES_CORTOS[m], mesNum: m, serie: "Ingresos 2025", casos: ing25[m] });
      series.push({ mes: MESES_CORTOS[m], mesNum: m, serie: "Cierres de 2025", casos: cie25[m] });
      series.push({ mes: MESES_CORTOS[m], mesNum: m, serie: "Cierres años previos", casos: ciePrev[m] });
    }
    return plotMonthlyComparison(series, cardWidth("chart-mensual", w, 0.48), {
      domainColors: {
        "Ingresos 2025": PALETTE.open,
        "Cierres de 2025": PALETTE.closed,
        "Cierres años previos": PALETTE.legacy,
      },
    });
  });

  // 6. Top 15 Delitos Abiertos vs Cerrados
  ws.cell("chart-top-delitos", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const rows = aggregateOpenClosedByDict(idx, cols.delito, cols.estado, dicts.delito)
      .filter((r) => r.label !== "Sin dato")
      .slice(0, 14);
    return plotStackedHorizontalBars(rows, cardWidth("chart-top-delitos", w, 0.48), { maxLabelChars: 34, marginLeft: 205 });
  });

  // 7. Tipo de denuncia
  ws.cell("chart-tipo-denuncia", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const rows = aggregateOpenClosedByDict(idx, cols.tipo, cols.estado, dicts.tipo).filter(
      (r) => r.label !== "Sin dato"
    );
    return plotStackedHorizontalBars(rows, cardWidth("chart-tipo-denuncia", w, 0.48), { marginLeft: 130 });
  });

  // 8. Flagrancia / Menores / Sexo víctima breakdown
  ws.cell("chart-perfil-especial", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const cats = [
      { label: "Con flagrancia", test: (i: number) => (cols.flags[i] & 1) === 1 },
      { label: "Involucra menores", test: (i: number) => ((cols.flags[i] >> 1) & 1) === 1 },
      { label: "Víctima mujer", test: (i: number) => getVSexo(cols.flags[i]) === 1 },
      { label: "Víctima hombre", test: (i: number) => getVSexo(cols.flags[i]) === 2 },
      { label: "Denunciado hombre", test: (i: number) => getDSexo(cols.flags[i]) === 2 },
      { label: "Denunciado mujer", test: (i: number) => getDSexo(cols.flags[i]) === 1 },
    ];
    const rows = cats.map((c) => {
      let ab = 0;
      let ce = 0;
      for (let k = 0; k < idx.length; k++) {
        const i = idx[k];
        if (!c.test(i)) continue;
        if (cols.estado[i] === 0) ab++;
        else ce++;
      }
      const total = ab + ce;
      return { label: c.label, abiertos: ab, cerrados: ce, total, tasaCierre: total > 0 ? ce / total : 0 };
    });
    return plotStackedHorizontalBars(rows, cardWidth("chart-perfil-especial", w, 0.48), { marginLeft: 145 });
  });
}

init().catch((err) => {
  console.error(err);
});
