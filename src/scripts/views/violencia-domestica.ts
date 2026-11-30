import { countByDict, fmtInt, loadDataset, updateProvenanceCount } from "../../lib/ojs/data";
import { PALETTE, cardWidth, plotSimpleHorizontalBars, renderPaginatedTable } from "../../lib/ojs/charts";
import { createFilterController } from "../../lib/ojs/filters";
import { createOjsWorkspace, escapeHtml } from "../../lib/ojs/runtime";
import {
  defineThematicCommonCells,
  registerThematicFilters,
  type ThematicDataset,
} from "../../lib/ojs/thematicHelpers";

async function init() {
  const ds = await loadDataset<ThematicDataset>("violencia-domestica.json");
  updateProvenanceCount(ds.meta.totalRows, "con estado del caso");

  const ws = createOjsWorkspace();
  const ctrl = createFilterController(ws);

  const filterNames = registerThematicFilters(ws, ctrl, ds, {
    hasDelito: false,
    secondarySexLabel: "Sexo agresor",
  });

  defineThematicCommonCells(ws, ctrl, ds, filterNames, {
    hasDelito: false,
    secondarySexAxis: "Sexo agresor",
  });

  const { cols, dicts } = ds;

  ws.cell("chart-edu-victima", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const rows = countByDict(idx, cols.vEdu ?? [], dicts.vEdu ?? [], 10);
    return plotSimpleHorizontalBars(rows, cardWidth("chart-edu-victima", w, 0.48), {
      color: PALETTE.closed,
      marginLeft: 155,
      xLabel: "Casos",
    });
  });

  ws.cell("chart-discapacidad", ["filteredIndices"], (idx: number[]) => {
    const rows = countByDict(idx, cols.vDisc ?? [], dicts.vDisc ?? []).filter(
      (r) => r.label !== "Sin reportar"
    );
    return renderPaginatedTable(
      rows,
      [
        { label: "Discapacidad reportada (víctima)", render: (r) => escapeHtml(r.label) },
        { label: "Casos", align: "right", render: (r) => `<strong>${fmtInt(r.count)}</strong>` },
      ],
      { pageSize: 10, emptyMsg: "Sin registros con discapacidad reportada bajo los filtros actuales." }
    );
  });
}

init().catch(console.error);
