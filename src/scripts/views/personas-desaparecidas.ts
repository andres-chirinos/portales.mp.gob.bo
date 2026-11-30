import { SEXO_CORTOS, fmtInt, fmtPct, loadDataset, updateProvenanceCount } from "../../lib/ojs/data";
import {
  PALETTE,
  cardWidth,
  plotBinnedBars,
  plotSimpleHorizontalBars,
  renderKpiStrip,
  renderPaginatedTable,
} from "../../lib/ojs/charts";
import {
  addRadioFilter,
  addSectionHeading,
  addSelectFilter,
  addTextFilter,
  createFilterController,
} from "../../lib/ojs/filters";
import { createOjsWorkspace, escapeHtml } from "../../lib/ojs/runtime";

interface DesaparecidasDataset {
  meta: { totalRows: number };
  dicts: { vulnerable: string[] };
  cols: {
    fecha: string[];
    anio: number[];
    mes: number[];
    sexo: number[];
    activo: number[];
    vulnerable: number[];
    tieneFoto: number[];
    nombre: string[];
  };
}

async function init() {
  const ds = await loadDataset<DesaparecidasDataset>("desaparecidas.json");
  updateProvenanceCount(ds.meta.totalRows, "sin ubicación geográfica");

  const ws = createOjsWorkspace();
  const ctrl = createFilterController(ws);

  const { cols, dicts } = ds;
  const years = Array.from(new Set(cols.anio.filter((y) => y > 0))).sort((a, b) => b - a).map(String);

  addSectionHeading("core", "Persona y grupo");
  addTextFilter(ws, ctrl, {
    name: "qNombre",
    label: "Buscar por nombre",
    section: "core",
    placeholder: "Nombre o apellido…",
  });

  addRadioFilter(ws, ctrl, {
    name: "sexo",
    label: "Sexo",
    section: "core",
    options: ["Todos", "F", "M"],
    format: (v) => (v === "F" ? "Mujer" : v === "M" ? "Hombre" : v),
  });

  addSelectFilter(ws, ctrl, {
    name: "vulnerable",
    label: "Población vulnerable",
    section: "core",
    options: ["Todos", ...dicts.vulnerable],
  });

  addSelectFilter(ws, ctrl, {
    name: "anio",
    label: "Año de desaparición",
    section: "more",
    options: ["Todos", ...years],
  });

  addRadioFilter(ws, ctrl, {
    name: "tieneFoto",
    label: "Fotografía adjunta",
    section: "more",
    options: ["Todos", "Si", "No"],
  });

  const filterNames = ["qNombre", "sexo", "vulnerable", "anio", "tieneFoto"];

  ws.calc("filteredIndices", filterNames, (qNombre: string, sexo: string, vulnerable: string, anio: string, tieneFoto: string) => {
    const q = qNombre.trim().toLowerCase();
    const selSex = sexo === "F" ? 1 : sexo === "M" ? 2 : -1;
    const selVuln = vulnerable !== "Todos" ? dicts.vulnerable.indexOf(vulnerable) : -1;
    const selAnio = anio !== "Todos" ? Number(anio) : -1;
    const selFoto = tieneFoto === "Si" ? 1 : tieneFoto === "No" ? 0 : -1;

    const out: number[] = [];
    const n = cols.sexo.length;
    for (let i = 0; i < n; i++) {
      if (selSex >= 0 && cols.sexo[i] !== selSex) continue;
      if (selVuln >= 0 && cols.vulnerable[i] !== selVuln) continue;
      if (selAnio >= 0 && cols.anio[i] !== selAnio) continue;
      if (selFoto >= 0 && cols.tieneFoto[i] !== selFoto) continue;
      if (q && !cols.nombre[i].toLowerCase().includes(q)) continue;
      out.push(i);
    }
    ctrl.updateStateUI({ qNombre, sexo, vulnerable, anio, tieneFoto }, out.length, n);
    return out;
  });

  ws.effect("kpiRender", ["filteredIndices"], (idx: number[]) => {
    let fem = 0;
    let vuln = 0;
    let foto = 0;
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      if (cols.sexo[i] === 1) fem++;
      if (cols.vulnerable[i] > 0) vuln++;
      if (cols.tieneFoto[i] === 1) foto++;
    }
    renderKpiStrip("obs-kpis", [
      { label: "Reportes filtrados", value: fmtInt(idx.length), note: "Reportes vigentes" },
      { label: "Mujeres", value: fmtInt(fem), note: idx.length ? fmtPct(fem / idx.length) : "N/D", tone: "alert" },
      { label: "Con población vulnerable", value: fmtInt(vuln), note: idx.length ? fmtPct(vuln / idx.length) : "N/D" },
      { label: "Con fotografía", value: fmtInt(foto), note: idx.length ? fmtPct(foto / idx.length) : "N/D", tone: "accent" },
    ]);
    return idx.length;
  });

  ws.cell("chart-anual", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const byYear = new Map<number, { f: number; m: number }>();
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      const y = cols.anio[i];
      if (y <= 0) continue;
      const cur = byYear.get(y) ?? { f: 0, m: 0 };
      if (cols.sexo[i] === 1) cur.f++;
      else cur.m++;
      byYear.set(y, cur);
    }
    const sorted = Array.from(byYear.entries()).sort((a, b) => a[0] - b[0]);
    const bins = sorted.map(([y, v]) => ({ label: String(y), count: v.f, secondary: v.m }));
    return plotBinnedBars(bins, cardWidth("chart-anual", w, 0.56), {
      xLabel: "Año de desaparición reportada",
      yLabel: "Personas",
      legend: ["Mujer", "Hombre"],
      colors: [PALETTE.open, PALETTE.closed],
    });
  });

  ws.cell("chart-vulnerable", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const counts = new Uint32Array(dicts.vulnerable.length);
    for (let k = 0; k < idx.length; k++) {
      counts[cols.vulnerable[idx[k]]]++;
    }
    const rows = dicts.vulnerable
      .map((label, i) => ({ label, count: counts[i] }))
      .filter((r) => r.count > 0)
      .sort((a, b) => b.count - a.count);
    return plotSimpleHorizontalBars(rows, cardWidth("chart-vulnerable", w, 0.4), {
      color: PALETTE.closed,
      marginLeft: 170,
      xLabel: "Reportes",
    });
  });

  ws.cell("chart-tabla", ["filteredIndices"], (idx: number[]) => {
    const rows = idx
      .map((i) => ({
        fecha: cols.fecha[i],
        nombre: cols.nombre[i],
        sexo: SEXO_CORTOS[cols.sexo[i]] ?? "N/D",
        vuln: dicts.vulnerable[cols.vulnerable[i]] ?? "No especificado",
        foto: cols.tieneFoto[i] === 1,
      }))
      .sort((a, b) => b.fecha.localeCompare(a.fecha));

    return renderPaginatedTable(
      rows,
      [
        { label: "Fecha", render: (r) => escapeHtml(r.fecha || "N/D") },
        { label: "Nombre completo", render: (r) => escapeHtml(r.nombre || "Sin nombre") },
        { label: "Sexo", render: (r) => escapeHtml(r.sexo) },
        { label: "Población vulnerable", render: (r) => escapeHtml(r.vuln) },
        {
          label: "Foto",
          render: (r) =>
            r.foto
              ? `<span class="obs-pill obs-pill-closed">Sí</span>`
              : `<span class="obs-pill obs-pill-muted">No</span>`,
        },
      ],
      { pageSize: 12 }
    );
  });
}

init().catch(console.error);
