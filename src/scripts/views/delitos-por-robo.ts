import * as Inputs from "@observablehq/inputs";
import { loadDataset, updateProvenanceCount, getVSexo } from "../../lib/ojs/data";
import { createFilterController } from "../../lib/ojs/filters";
import { renderRoboLeafletMap, type RoboPoint } from "../../lib/ojs/leafletMap";
import { createOjsWorkspace } from "../../lib/ojs/runtime";
import {
  defineThematicCommonCells,
  registerThematicFilters,
  type ThematicDataset,
} from "../../lib/ojs/thematicHelpers";

async function init() {
  const ds = await loadDataset<ThematicDataset>("robo.json");
  updateProvenanceCount(ds.meta.totalRows, `${ds.meta.validCoords ?? 0} con ubicación en mapa`);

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

  const leafletCtrlEl = document.getElementById("leaflet-controls");
  if (leafletCtrlEl) {
    ws.viewof("leafletColor", leafletCtrlEl, [], () =>
      Inputs.select(["estado", "delito", "sexo"], {
        value: "estado",
        format: (v: string) =>
          v === "estado" ? "Color: Estado (Abierto/Cerrado)" : v === "delito" ? "Color: Tipo de delito" : "Color: Sexo víctima",
      })
    );
  } else {
    ws.calc("leafletColor", [], () => "estado");
  }

  ws.cell("chart-leaflet", ["filteredIndices", "leafletColor"], (idx: number[], colorMode: "estado" | "delito" | "sexo") => {
    const latCol = cols.lat ?? [];
    const lonCol = cols.lon ?? [];
    const delCol = cols.delito ?? [];
    const delDict = dicts.delito ?? [];
    const points: RoboPoint[] = [];

    for (let k = 0; k < idx.length; k++) {
      const i = idx[k];
      const la = latCol[i];
      const lo = lonCol[i];
      if (la === null || lo === null || la === undefined || lo === undefined) continue;
      points.push({
        lat: la,
        lon: lo,
        delito: delDict[delCol[i]] ?? "Sin dato",
        estado: cols.estado[i],
        diasCierre: cols.diasCierre[i],
        depto: cols.depto[i],
        muni: dicts.muni[cols.muni[i]] ?? "Sin dato",
        vSexo: getVSexo(cols.flags[i]),
        vEdad: cols.vEdad[i],
      });
    }

    return renderRoboLeafletMap("chart-leaflet", points, colorMode);
  });
}

init().catch(console.error);
