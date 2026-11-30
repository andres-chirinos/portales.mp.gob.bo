import { DEPTO_LABELS, SEXO_CORTOS, fmtDays, loadDataset, updateProvenanceCount, getVSexo, getDSexo } from "../../lib/ojs/data";
import { renderPaginatedTable } from "../../lib/ojs/charts";
import { createFilterController } from "../../lib/ojs/filters";
import { createOjsWorkspace, escapeHtml } from "../../lib/ojs/runtime";
import {
  defineThematicCommonCells,
  registerThematicFilters,
  type ThematicDataset,
} from "../../lib/ojs/thematicHelpers";

async function init() {
  const ds = await loadDataset<ThematicDataset>("ambientes-digitales.json");
  updateProvenanceCount(ds.meta.totalRows, "con estado del caso");

  const ws = createOjsWorkspace();
  const ctrl = createFilterController(ws);

  const filterNames = registerThematicFilters(ws, ctrl, ds, {
    hasDelito: true,
    secondarySexLabel: "Sexo denunciado",
  });

  defineThematicCommonCells(ws, ctrl, ds, filterNames, {
    hasDelito: true,
    secondarySexAxis: "Sexo denunciado",
  });

  const { cols, dicts } = ds;

  ws.cell("chart-tabla-digitales", ["filteredIndices"], (idx: number[]) => {
    const rows = idx.map((i) => ({
      fecha: cols.denunciaFecha?.[i] ?? "",
      delito: dicts.delito?.[cols.delito?.[i] ?? 0] ?? "Sin dato",
      depto: DEPTO_LABELS[cols.depto[i]] ?? "Sin dato",
      muni: dicts.muni[cols.muni[i]] ?? "Sin dato",
      estado: cols.estado[i],
      diasCierre: cols.diasCierre[i],
      vSexo: SEXO_CORTOS[getVSexo(cols.flags[i])],
      dSexo: SEXO_CORTOS[getDSexo(cols.flags[i])],
    }));
    return renderPaginatedTable(
      rows,
      [
        { label: "Denuncia", render: (r) => escapeHtml(r.fecha || "N/D") },
        { label: "Delito", render: (r) => escapeHtml(r.delito) },
        { label: "Departamento", render: (r) => escapeHtml(r.depto) },
        { label: "Municipio", render: (r) => escapeHtml(r.muni) },
        {
          label: "Estado",
          render: (r) =>
            r.estado > 0
              ? `<span class="obs-pill obs-pill-closed">Cerrado (${escapeHtml(fmtDays(r.diasCierre))})</span>`
              : `<span class="obs-pill obs-pill-open">Abierto</span>`,
        },
        { label: "Víctima / Denunciado", render: (r) => `${escapeHtml(r.vSexo)} / ${escapeHtml(r.dSexo)}` },
      ],
      { pageSize: 15 }
    );
  });
}

init().catch(console.error);
