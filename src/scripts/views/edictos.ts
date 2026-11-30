import {
  DEPTO_LABELS,
  DEPTOS,
  aggregateByDepto,
  countByDict,
  fmtInt,
  fmtPct,
  loadBoliviaGeo,
  loadDataset,
  updateProvenanceCount,
} from "../../lib/ojs/data";
import {
  PALETTE,
  cardWidth,
  plotBinnedBars,
  plotBoliviaChoropleth,
  plotSimpleHorizontalBars,
  renderKpiStrip,
  renderPaginatedTable,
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

interface EdictosDataset {
  meta: {
    totalRows: number;
    sourceFiles: string[];
  };
  dicts: {
    anioMes: string[];
    actividad: string[];
    muni: string[];
    oficina: string[];
  };
  cols: {
    fecha: string[];
    anioMes: number[];
    actividad: number[];
    depto: number[];
    muni: number[];
    oficina: number[];
    activo: number[];
    casoCud: string[];
  };
}

async function init() {
  const ds = await loadDataset<EdictosDataset>("edictos.json");
  updateProvenanceCount(ds.meta.totalRows, `${ds.meta.sourceFiles.length} meses publicados`);

  const ws = createOjsWorkspace();
  const ctrl = createFilterController(ws);
  ws.calc("boliviaGeo", [], () => loadBoliviaGeo());

  const { cols, dicts } = ds;

  addSectionHeading("core", "Trámite");
  addTextFilter(ws, ctrl, {
    name: "qTexto",
    label: "Buscar trámite o código de caso",
    section: "core",
    placeholder: "Ej. Rechazo 304, Sobreseimiento…",
  });

  const actividadOpts = [
    "Todos",
    ...dicts.actividad.filter((a) => a !== "Sin dato").sort((a, b) => a.localeCompare(b, "es")),
  ];
  addSelectFilter(ws, ctrl, {
    name: "actividad",
    label: "Trámite notificado",
    section: "core",
    options: actividadOpts,
  });

  addGeoCascadeFilters(ws, ctrl, {
    deptoCol: cols.depto,
    muniCol: cols.muni,
    muniDict: dicts.muni,
  });

  const ymOpts = ["Todos", ...dicts.anioMes.filter((x) => x !== "Sin fecha").sort().reverse()];
  addSelectFilter(ws, ctrl, {
    name: "anioMes",
    label: "Periodo (Año-Mes)",
    section: "more",
    options: ymOpts,
  });

  const oficinaOpts = [
    "Todos",
    ...dicts.oficina.filter((o) => o !== "Sin dato").sort((a, b) => a.localeCompare(b, "es")),
  ];
  addSelectFilter(ws, ctrl, {
    name: "oficina",
    label: "Oficina fiscal",
    section: "more",
    options: oficinaOpts,
  });

  addRadioFilter(ws, ctrl, {
    name: "activo",
    label: "Estado activo",
    section: "more",
    options: ["Todos", "Si", "No"],
  });

  const filterNames = ["qTexto", "actividad", "depto", "muni", "anioMes", "oficina", "activo"];
  const deptoIdxMap = new Map<string, number>(DEPTOS.map((d, i) => [d, i]));

  ws.calc("filteredIndices", filterNames, (qTexto: string, actividad: string, depto: string, muni: string, anioMes: string, oficina: string, activo: string) => {
    const q = qTexto.trim().toLowerCase();
    const selAct = actividad !== "Todos" ? dicts.actividad.indexOf(actividad) : -1;
    const selDepto = depto !== "Todos" ? deptoIdxMap.get(depto) ?? -1 : -1;
    const selMuni = muni !== "Todos" ? dicts.muni.indexOf(muni) : -1;
    const selYm = anioMes !== "Todos" ? dicts.anioMes.indexOf(anioMes) : -1;
    const selOfi = oficina !== "Todos" ? dicts.oficina.indexOf(oficina) : -1;
    const selActivo = activo === "Si" ? 1 : activo === "No" ? 0 : -1;

    const actAllowed = q ? dicts.actividad.map((a) => a.toLowerCase().includes(q)) : null;

    const out: number[] = [];
    const n = cols.activo.length;
    for (let i = 0; i < n; i++) {
      if (selAct >= 0 && cols.actividad[i] !== selAct) continue;
      if (selDepto >= 0 && cols.depto[i] !== selDepto) continue;
      if (selMuni >= 0 && cols.muni[i] !== selMuni) continue;
      if (selYm >= 0 && cols.anioMes[i] !== selYm) continue;
      if (selOfi >= 0 && cols.oficina[i] !== selOfi) continue;
      if (selActivo >= 0 && cols.activo[i] !== selActivo) continue;
      if (actAllowed && !actAllowed[cols.actividad[i]] && !cols.casoCud[i].toLowerCase().includes(q)) continue;
      out.push(i);
    }

    ctrl.updateStateUI({ qTexto, actividad, depto, muni, anioMes, oficina, activo }, out.length, n);
    return out;
  });

  ws.effect("kpiRender", ["filteredIndices"], (idx: number[]) => {
    const munis = new Set<number>();
    const ofis = new Set<number>();
    let act = 0;
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      if (cols.muni[i] > 0) munis.add(cols.muni[i]);
      if (cols.oficina[i] > 0) ofis.add(cols.oficina[i]);
      if (cols.activo[i] === 1) act++;
    }
    renderKpiStrip("obs-kpis", [
      { label: "Edictos filtrados", value: fmtInt(idx.length) },
      { label: "Municipios", value: fmtInt(munis.size) },
      { label: "Oficinas fiscales", value: fmtInt(ofis.size), tone: "accent" },
      { label: "Edictos activos", value: fmtInt(act), note: idx.length ? fmtPct(act / idx.length) : "N/D" },
    ]);
    return idx.length;
  });

  ws.cell("chart-actividades", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const rows = countByDict(idx, cols.actividad, dicts.actividad, 12);
    return plotSimpleHorizontalBars(rows, cardWidth("chart-actividades", w, 0.56), {
      color: PALETTE.closed,
      maxLabelChars: 42,
      marginLeft: 240,
      xLabel: "Edictos",
    });
  });

  ws.cell("chart-periodo", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const counts = new Map<string, number>();
    for (let k = 0; k < idx.length; k++) {
      const ym = dicts.anioMes[cols.anioMes[idx[k]]];
      if (ym && ym !== "Sin fecha") counts.set(ym, (counts.get(ym) ?? 0) + 1);
    }
    const bins = Array.from(counts.entries())
      .sort((a, b) => a[0].localeCompare(b[0]))
      .map(([label, count]) => ({ label, count }));
    return plotBinnedBars(bins, cardWidth("chart-periodo", w, 0.4), {
      xLabel: "Mes de publicación",
      yLabel: "Edictos",
      color: PALETTE.legacy,
    });
  });

  ws.cell("chart-mapa", ["filteredIndices", "boliviaGeo", "depto", "mainWidth"], (idx: number[], geo: GeoJSON.FeatureCollection, depto: string, w: number) => {
    const stats = aggregateByDepto(idx, cols.depto);
    return plotBoliviaChoropleth(geo, stats, {
      width: cardWidth("chart-mapa", w, 0.48),
      metric: "total",
      selectedDepto: depto,
      onSelectDepto: (dep) => ctrl.setFilter("depto", dep),
    });
  });

  ws.cell("chart-oficinas", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const rows = countByDict(idx, cols.oficina, dicts.oficina, 12);
    return plotSimpleHorizontalBars(rows, cardWidth("chart-oficinas", w, 0.48), {
      color: PALETTE.neutral,
      maxLabelChars: 34,
      marginLeft: 210,
      xLabel: "Edictos",
    });
  });

  ws.cell("chart-tabla", ["filteredIndices"], (idx: number[]) => {
    const rows = idx.map((i) => ({
      fecha: cols.fecha[i],
      cud: cols.casoCud[i],
      actividad: dicts.actividad[cols.actividad[i]] ?? "Sin dato",
      oficina: dicts.oficina[cols.oficina[i]] ?? "Sin dato",
      muni: dicts.muni[cols.muni[i]] ?? "Sin dato",
      depto: DEPTO_LABELS[cols.depto[i]] ?? "Sin dato",
      activo: cols.activo[i] === 1,
    }));
    return renderPaginatedTable(
      rows,
      [
        { label: "Fecha", render: (r) => escapeHtml(r.fecha || "N/D") },
        { label: "Código de caso", render: (r) => escapeHtml(r.cud) },
        { label: "Trámite notificado", render: (r) => escapeHtml(r.actividad) },
        { label: "Oficina", render: (r) => escapeHtml(r.oficina) },
        { label: "Ubicación", render: (r) => `${escapeHtml(r.muni)}, ${escapeHtml(r.depto)}` },
        {
          label: "Vigente",
          render: (r) =>
            r.activo
              ? `<span class="obs-pill obs-pill-closed">Sí</span>`
              : `<span class="obs-pill obs-pill-muted">No</span>`,
        },
      ],
      { pageSize: 12 }
    );
  });
}

init().catch(console.error);
