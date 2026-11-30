import { countByDict, loadDataset, updateProvenanceCount } from "../../lib/ojs/data";
import { PALETTE, cardWidth, plotBinnedBars, plotSimpleHorizontalBars } from "../../lib/ojs/charts";
import { createFilterController } from "../../lib/ojs/filters";
import { createOjsWorkspace } from "../../lib/ojs/runtime";
import {
  defineThematicCommonCells,
  registerThematicFilters,
  type ThematicDataset,
} from "../../lib/ojs/thematicHelpers";

async function init() {
  const ds = await loadDataset<ThematicDataset>("genero-violencia.json");
  updateProvenanceCount(ds.meta.totalRows, "con estado del caso");

  const ws = createOjsWorkspace();
  const ctrl = createFilterController(ws);

  const filterNames = registerThematicFilters(ws, ctrl, ds, {
    hasDelito: true,
    secondarySexLabel: "Sexo agresor",
  });

  defineThematicCommonCells(ws, ctrl, ds, filterNames, {
    hasDelito: true,
    secondarySexAxis: "Sexo agresor",
  });

  const { cols, dicts } = ds;

  ws.cell("chart-dias-cierre", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const labels = ["0–7 d", "8–30 d", "31–90 d", "91–180 d", ">180 d"];
    const counts = new Uint32Array(5);
    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      if (cols.estado[i] === 0 || cols.diasCierre[i] < 0) continue;
      const d = cols.diasCierre[i];
      const b = d <= 7 ? 0 : d <= 30 ? 1 : d <= 90 ? 2 : d <= 180 ? 3 : 4;
      counts[b]++;
    }
    const bins = labels.map((label, b) => ({ label, count: counts[b] }));
    return plotBinnedBars(bins, cardWidth("chart-dias-cierre", w, 0.48), {
      xLabel: "Días transcurridos hasta el cierre",
      yLabel: "Casos cerrados",
      color: PALETTE.closed,
    });
  });

  ws.cell("chart-edu-agresor", ["filteredIndices", "mainWidth"], (idx: number[], w: number) => {
    const rows = countByDict(idx, cols.aEdu ?? [], dicts.aEdu ?? [], 10);
    return plotSimpleHorizontalBars(rows, cardWidth("chart-edu-agresor", w, 0.48), {
      color: PALETTE.neutral,
      marginLeft: 155,
      xLabel: "Casos",
    });
  });
}

init().catch(console.error);
