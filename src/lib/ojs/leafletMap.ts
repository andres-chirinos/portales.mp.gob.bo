import L from "leaflet";
import "leaflet/dist/leaflet.css";
import { DEPTO_LABELS, SEXO_CORTOS, fmtDays, fmtInt, getVSexo } from "./data";
import { PALETTE, wrapWithLegend } from "./charts";
import { escapeHtml } from "./runtime";

export interface RoboPoint {
  lat: number;
  lon: number;
  delito: string;
  estado: number;
  diasCierre: number;
  depto: number;
  muni: string;
  vSexo: number;
  vEdad: number;
}

interface LeafletHost extends HTMLElement {
  _obsLeaflet?: {
    map: L.Map;
    canvas: L.Canvas;
    layerGroup: L.LayerGroup;
  };
}

const DELITO_COLORS: Record<string, string> = {
  "Robo, Art.331": "#1D4E6E",
  "Hurto, Art.326": "#C27D2C",
  "Robo agravado, Art.332": "#B84A39",
};

export function renderRoboLeafletMap(
  containerId: string,
  points: RoboPoint[],
  colorMode: "estado" | "delito" | "sexo"
): HTMLElement {
  const hostEl = document.getElementById(containerId) as LeafletHost | null;
  let wrapper: LeafletHost;
  let mapDiv: HTMLElement;

  if (hostEl && hostEl.firstElementChild instanceof HTMLElement && (hostEl.firstElementChild as LeafletHost)._obsLeaflet) {
    wrapper = hostEl.firstElementChild as LeafletHost;
  } else {
    wrapper = document.createElement("div") as LeafletHost;
    mapDiv = document.createElement("div");
    mapDiv.className = "obs-leaflet-box";
    wrapper.appendChild(mapDiv);

    const map = L.map(mapDiv, {
      center: [-16.65, -64.7],
      zoom: 5,
      preferCanvas: true,
      scrollWheelZoom: true,
    });

    L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
      attribution:
        '&copy; <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> contributors',
      maxZoom: 19,
    }).addTo(map);

    const canvas = L.canvas({ padding: 0.5 });
    const layerGroup = L.layerGroup().addTo(map);
    wrapper._obsLeaflet = { map, canvas, layerGroup };
  }

  const state = wrapper._obsLeaflet!;
  state.layerGroup.clearLayers();

  const colorOf = (p: RoboPoint): string => {
    if (colorMode === "estado") {
      return p.estado > 0 ? PALETTE.closed : PALETTE.open;
    }
    if (colorMode === "sexo") {
      if (p.vSexo === 1) return PALETTE.open;
      if (p.vSexo === 2) return PALETTE.closed;
      return PALETTE.neutral;
    }
    return DELITO_COLORS[p.delito] ?? "#5C6F68";
  };

  // Cap rendered canvas markers gracefully if needed (25k works cleanly on L.canvas, add in batch)
  const bounds: [number, number][] = [];
  for (let i = 0; i < points.length; i++) {
    const p = points[i];
    bounds.push([p.lat, p.lon]);
    const marker = L.circleMarker([p.lat, p.lon], {
      renderer: state.canvas,
      radius: points.length > 5000 ? 2.6 : 3.8,
      color: colorOf(p),
      weight: 0.5,
      opacity: 0.8,
      fillColor: colorOf(p),
      fillOpacity: 0.55,
    });
    marker.bindPopup(
      `<div style="font-size:12px;line-height:1.4">
        <strong>${escapeHtml(p.delito)}</strong><br/>
        ${escapeHtml(p.muni)}, ${escapeHtml(DEPTO_LABELS[p.depto] ?? "")}<br/>
        Estado: <strong>${p.estado > 0 ? `Cerrado (${fmtDays(p.diasCierre)})` : "Abierto"}</strong><br/>
        Víctima: ${SEXO_CORTOS[p.vSexo] ?? "Sin dato"}${p.vEdad >= 0 ? `, ${p.vEdad} años` : ""}
      </div>`
    );
    marker.addTo(state.layerGroup);
  }

  if (bounds.length > 0 && bounds.length < 24000) {
    state.map.fitBounds(L.latLngBounds(bounds), { padding: [24, 24], maxZoom: 12 });
  } else {
    state.map.setView([-16.65, -64.7], 5);
  }

  setTimeout(() => state.map.invalidateSize(), 60);

  const legendItems =
    colorMode === "estado"
      ? [
          { label: `Cerrados`, color: PALETTE.closed },
          { label: `Abiertos`, color: PALETTE.open },
        ]
      : colorMode === "sexo"
        ? [
            { label: "Víctima Mujer", color: PALETTE.open },
            { label: "Víctima Hombre", color: PALETTE.closed },
            { label: "Sin dato", color: PALETTE.neutral },
          ]
        : [
            { label: "Robo (Art. 331)", color: DELITO_COLORS["Robo, Art.331"] },
            { label: "Hurto (Art. 326)", color: DELITO_COLORS["Hurto, Art.326"] },
            { label: "Robo agravado (Art. 332)", color: DELITO_COLORS["Robo agravado, Art.332"] },
            { label: "Otros tipos", color: "#5C6F68" },
          ];

  // Maintain legend without detaching _obsLeaflet map wrapper
  const existingLeg = wrapper.querySelector(".obs-legend");
  const legHtml = legendItems
    .map(
      (item) =>
        `<span class="obs-legend-item"><span class="obs-legend-swatch" style="background:${item.color}"></span><span>${escapeHtml(item.label)}</span></span>`
    )
    .join("");
  if (existingLeg) {
    existingLeg.innerHTML = legHtml;
    const countSpan = wrapper.querySelector(".obs-map-hint");
    if (countSpan) countSpan.textContent = `Mostrando ${fmtInt(points.length)} hechos con ubicación dentro de Bolivia.`;
  } else {
    const leg = document.createElement("div");
    leg.className = "obs-legend";
    leg.innerHTML = legHtml;
    wrapper.prepend(leg);
    const hint = document.createElement("div");
    hint.className = "obs-map-hint";
    hint.textContent = `Mostrando ${fmtInt(points.length)} hechos con ubicación dentro de Bolivia.`;
    wrapper.appendChild(hint);
  }

  return wrapper;
}

// Keep unused imports clean for TS strictness
export { getVSexo, wrapWithLegend };
