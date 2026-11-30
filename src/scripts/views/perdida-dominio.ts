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

interface PerdidaDominioDataset {
  meta: {
    totalRows: number;
    explicitGeoCount: number;
    inferredGeoCount: number;
  };
  dicts: {
    tipoBien: string[];
    muni: string[];
  };
  cols: {
    anio: number[];
    mes: number[];
    tipoBien: number[];
    depto: number[];
    deptoInferido: number[];
    muni: number[];
    tieneCaract: number[];
    nombre: string[];
    casoCud: string[];
  };
}

async function init() {
  const ds = await loadDataset<PerdidaDominioDataset>("perdida-dominio.json");
  updateProvenanceCount(ds.meta.totalRows);

  const ws = createOjsWorkspace();
  const ctrl = createFilterController(ws);
  ws.calc("boliviaGeo", [], () => loadBoliviaGeo());

  const { cols, dicts } = ds;
  const years = Array.from(new Set(cols.anio.filter((y) => y > 0))).sort((a, b) => b - a).map(String);
  const tipos = [
    "Todos",
    ...dicts.tipoBien.filter((t) => t !== "Sin dato").sort((a, b) => a.localeCompare(b, "es")),
  ];

  addSectionHeading("core", "Bien incautado");
  addTextFilter(ws, ctrl, {
    name: "qBien",
    label: "Buscar bien o código de caso",
    section: "core",
    placeholder: "Ej. Vehículo, Casa…",
  });
  addSelectFilter(ws, ctrl, {
    name: "tipoBien",
    label: "Tipo de bien",
    section: "core",
    options: tipos,
  });

  addGeoCascadeFilters(ws, ctrl, {
    deptoCol: cols.depto,
    muniCol: cols.muni,
    muniDict: dicts.muni,
  });

  addSelectFilter(ws, ctrl, {
    name: "anio",
    label: "Año de registro",
    section: "more",
    options: ["Todos", ...years],
  });
  addSelectFilter(ws, ctrl, {
    name: "geoOrigen",
    label: "Origen de ubicación",
    section: "more",
    options: ["Todos", "Reportada", "Estimada por código", "Sin ubicación"],
  });
  addRadioFilter(ws, ctrl, {
    name: "tieneCaract",
    label: "Con características",
    section: "more",
    options: ["Todos", "Si", "No"],
  });

  const filterNames = ["qBien", "tipoBien", "depto", "muni", "anio", "geoOrigen", "tieneCaract"];
  const deptoIdxMap = new Map<string, number>(DEPTOS.map((d, i) => [d, i]));

  ws.calc("filteredIndices", filterNames, (qBien: string, tipoBien: string, depto: string, muni: string, anio: string, geoOrigen: string, tieneCaract: string) => {
    const q = qBien.trim().toLowerCase();
    const selTipo = tipoBien !== "Todos" ? dicts.tipoBien.indexOf(tipoBien) : -1;
    const selDepto = depto !== "Todos" ? deptoIdxMap.get(depto) ?? -1 : -1;
    const selMuni = muni !== "Todos" ? dicts.muni.indexOf(muni) : -1;
    const selAnio = anio !== "Todos" ? Number(anio) : -1;
    const selCar = tieneCaract === "Si" ? 1 : tieneCaract === "No" ? 0 : -1;

    const out: number[] = [];
    const n = cols.anio.length;
    for (let i = 0; i < n; i++) {
      if (selTipo >= 0 && cols.tipoBien[i] !== selTipo) continue;
      if (selDepto >= 0 && cols.depto[i] !== selDepto) continue;
      if (selMuni >= 0 && cols.muni[i] !== selMuni) continue;
      if (selAnio >= 0 && cols.anio[i] !== selAnio) continue;
      if (selCar >= 0 && cols.tieneCaract[i] !== selCar) continue;
      if (geoOrigen === "Reportada" && !(cols.depto[i] >= 0 && cols.deptoInferido[i] === 0)) continue;
      if (geoOrigen === "Estimada por código" && !(cols.depto[i] >= 0 && cols.deptoInferido[i] === 1)) continue;
      if (geoOrigen === "Sin ubicación" && cols.depto[i] >= 0) continue;
      if (q && !cols.nombre[i].toLowerCase().includes(q) && !cols.casoCud[i].toLowerCase().includes(q)) continue;
      out.push(i);
    }

    ctrl.updateStateUI({ qBien, tipoBien, depto, muni, anio, geoOrigen, tieneCaract }, out.length, n);
    return out;
  });

  ws.effect("kpiRender", ["filteredIndices"], (idx: number[]) => {
    const tiposUniq = new Set<number>();
    let withGeo = 0;
    let explicitGeo = 0;
    let car = 0;
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      tiposUniq.add(cols.tipoBien[i]);
      if (cols.depto[i] >= 0) {
        withGeo++;
        if (cols.deptoInferido[i] === 0) explicitGeo++;
      }
      if (cols.tieneCaract[i] === 1) car++;
    }
    renderKpiStrip("obs-kpis", [
      { label: "Bienes filtrados", value: fmtInt(idx.length) },
      { label: "Tipos de bien", value: fmtInt(tiposUniq.size), tone: "accent" },
      { label: "Con ubicación departamental", value: fmtInt(withGeo), note: `${fmtInt(explicitGeo)} reportadas · ${fmtInt(withGeo - explicitGeo)} estimadas` },
      { label: "Con características", value: fmtInt(car), note: idx.length ? fmtPct(car / idx.length) : "N/D" },
    ]);
    return idx.length;
  });

  ws.cell("chart-tipos", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const rows = countByDict(idx, cols.tipoBien, dicts.tipoBien, 12);
    return plotSimpleHorizontalBars(rows, cardWidth("chart-tipos", w, 0.48), {
      color: PALETTE.closed,
      marginLeft: 165,
      xLabel: "Bienes",
    });
  });

  ws.cell("chart-anual", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const counts = new Map<number, number>();
    for (let k = 0; k < idx.length; k++) {
      const y = cols.anio[idx[k]];
      if (y > 0) counts.set(y, (counts.get(y) ?? 0) + 1);
    }
    const bins = Array.from(counts.entries())
      .sort((a, b) => a[0] - b[0])
      .map(([y, count]) => ({ label: String(y), count }));
    return plotBinnedBars(bins, cardWidth("chart-anual", w, 0.48), {
      xLabel: "Año de registro",
      yLabel: "Bienes",
      color: PALETTE.legacy,
    });
  });

  ws.cell("chart-mapa", ["filteredIndices", "boliviaGeo", "depto", "mainWidth"], (idx: number[], geo: GeoJSON.FeatureCollection, depto: string, w: number) => {
    const stats = aggregateByDepto(idx, cols.depto);
    const sinGeo = idx.filter((i) => cols.depto[i] < 0).length;
    return plotBoliviaChoropleth(geo, stats, {
      width: cardWidth("chart-mapa", w, 0.48),
      metric: "total",
      selectedDepto: depto,
      onSelectDepto: (dep) => ctrl.setFilter("depto", dep),
      inferredNote: `Combina ubicación reportada y estimada por código (${fmtInt(sinGeo)} sin ubicar)`,
    });
  });

  ws.cell("chart-tabla", ["filteredIndices"], (idx: number[]) => {
    const rows = idx.map((i) => ({
      anio: cols.anio[i],
      tipo: dicts.tipoBien[cols.tipoBien[i]] ?? "Sin dato",
      nombre: cols.nombre[i],
      cud: cols.casoCud[i],
      depto: cols.depto[i] >= 0 ? DEPTO_LABELS[cols.depto[i]] : "Sin dato",
      inferido: cols.depto[i] >= 0 && cols.deptoInferido[i] === 1,
    }));
    return renderPaginatedTable(
      rows,
      [
        { label: "Año", render: (r) => (r.anio > 0 ? String(r.anio) : "N/D") },
        { label: "Tipo", render: (r) => escapeHtml(r.tipo) },
        { label: "Descripción", render: (r) => escapeHtml(r.nombre || "Sin descripción") },
        { label: "Código de caso", render: (r) => escapeHtml(r.cud || "N/D") },
        {
          label: "Departamento",
          render: (r) =>
            r.inferido
              ? `${escapeHtml(r.depto)} <span class="obs-pill obs-pill-muted">Estimado</span>`
              : escapeHtml(r.depto),
        },
      ],
      { pageSize: 10 }
    );
  });
}

init().catch(console.error);
