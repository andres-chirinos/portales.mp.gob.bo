import * as Plot from "@observablehq/plot";
import * as d3 from "d3";
import { DEPTO_LABELS, fmtInt, fmtPct } from "./data";
import { escapeHtml } from "./runtime";

export const PALETTE = {
  closed: "#1D4E6E",
  open: "#B84A39",
  legacy: "#C27D2C",
  neutral: "#8E969E",
  ink: "#16181A",
  muted: "#5A626A",
  grid: "#EAE8E1",
  border: "#D8D4CA",
  surface: "#FFFFFF",
};

const BASE_PLOT_STYLE: Record<string, string> = {
  background: "transparent",
  fontFamily: "Inter, -apple-system, BlinkMacSystemFont, sans-serif",
  fontSize: "12px",
  color: PALETTE.ink,
  overflow: "visible",
};

export interface KpiItem {
  label: string;
  value: string;
  note?: string;
  tone?: "default" | "accent" | "alert";
}

export function renderKpiStrip(containerId: string, items: KpiItem[]): void {
  const el = document.getElementById(containerId);
  if (!el) return;
  el.innerHTML = items
    .map((item) => {
      const cls = item.tone === "accent" ? " is-accent" : item.tone === "alert" ? " is-alert" : "";
      return `<div class="obs-kpi-cell">
        <span class="obs-kpi-label">${escapeHtml(item.label)}</span>
        <span class="obs-kpi-value${cls}">${escapeHtml(item.value)}</span>
        ${item.note ? `<span class="obs-kpi-note">${escapeHtml(item.note)}</span>` : ""}
      </div>`;
    })
    .join("");
}

export function cardWidth(cellId: string, mainWidth: number, desktopFrac = 0.48): number {
  const el = document.getElementById(cellId);
  if (el && el.clientWidth > 100) {
    return el.clientWidth;
  }
  return mainWidth < 900
    ? Math.max(280, mainWidth - 36)
    : Math.max(280, Math.floor(mainWidth * desktopFrac));
}

export function emptyNode(msg = "Sin registros para los filtros seleccionados."): HTMLElement {
  const div = document.createElement("div");
  div.className = "obs-empty";
  div.textContent = msg;
  return div;
}

export function wrapWithLegend(
  legendItems: { label: string; color: string }[],
  plotEl: Node
): HTMLElement {
  const wrap = document.createElement("div");
  const leg = document.createElement("div");
  leg.className = "obs-legend";
  leg.innerHTML = legendItems
    .map(
      (item) =>
        `<span class="obs-legend-item"><span class="obs-legend-swatch" style="background:${item.color}"></span><span>${escapeHtml(item.label)}</span></span>`
    )
    .join("");
  wrap.appendChild(leg);
  wrap.appendChild(plotEl);
  return wrap;
}

export interface DeptoStat {
  deptoIdx: number;
  departamento: string;
  label: string;
  total: number;
  abiertos: number;
  cerrados: number;
  tasaCierre: number;
}

export function plotBoliviaChoropleth(
  geo: GeoJSON.FeatureCollection,
  stats: DeptoStat[],
  opts: {
    width: number;
    metric?: "total" | "tasaCierre" | "abiertos";
    selectedDepto?: string;
    onSelectDepto?: (deptoName: string) => void;
    inferredNote?: string;
  }
): HTMLElement {
  const metric = opts.metric ?? "total";
  const byName = new Map(stats.map((s) => [s.departamento, s]));
  const selected = opts.selectedDepto && opts.selectedDepto !== "Todos" ? opts.selectedDepto : null;

  const features = geo.features.map((f) => {
    const depName = String(f.properties?.departamento || "");
    const st = byName.get(depName);
    const val = st
      ? metric === "tasaCierre"
        ? st.tasaCierre * 100
        : metric === "abiertos"
          ? st.abiertos
          : st.total
      : 0;
    const centroid = d3.geoCentroid(f as unknown as d3.GeoPermissibleObjects);
    return {
      ...f,
      properties: {
        ...f.properties,
        departamento: depName,
        label: String(f.properties?.label || depName),
        deptoIdx: st?.deptoIdx ?? -1,
        total: st?.total ?? 0,
        abiertos: st?.abiertos ?? 0,
        cerrados: st?.cerrados ?? 0,
        tasaCierre: st?.tasaCierre ?? 0,
        value: val,
        cx: centroid[0],
        cy: centroid[1],
      },
    };
  });

  const metricLabel =
    metric === "tasaCierre" ? "Tasa de cierre (%)" : metric === "abiertos" ? "Casos abiertos" : "Registros";

  const colorScheme = metric === "abiertos" ? "OrRd" : "Blues";
  const maxVal = d3.max(features, (d) => d.properties.value) ?? 0;
  const chartW = Math.min(opts.width, 560);

  const svg = Plot.plot({
    width: chartW,
    height: 390,
    marginTop: 10,
    marginBottom: 10,
    marginLeft: 10,
    marginRight: 10,
    style: BASE_PLOT_STYLE,
    projection: {
      type: "mercator",
      domain: geo,
    },
    color: {
      type: "linear",
      scheme: colorScheme,
      domain: [0, Math.max(1, maxVal)],
      legend: true,
      label: metricLabel,
    },
    marks: [
      Plot.geo(features, {
        fill: (d) => d.properties.value,
        fillOpacity: (d) => (selected && d.properties.departamento !== selected ? 0.45 : 0.92),
        stroke: (d) => (selected && d.properties.departamento === selected ? PALETTE.ink : "#FFFFFF"),
        strokeWidth: (d) => (selected && d.properties.departamento === selected ? 2.2 : 1.1),
        tip: {
          format: {
            fill: false,
            stroke: false,
          },
        },
        title: (d) => {
          const p = d.properties;
          if (p.abiertos > 0 || p.cerrados > 0) {
            return `${p.label}\nTotal: ${fmtInt(p.total)}\nAbiertos: ${fmtInt(p.abiertos)} | Cerrados: ${fmtInt(p.cerrados)}\nTasa cierre: ${fmtPct(p.tasaCierre)}`;
          }
          return `${p.label}\nRegistros: ${fmtInt(p.total)}`;
        },
      }),
      Plot.text(features, {
        x: (d) => d.properties.cx,
        y: (d) => d.properties.cy,
        text: (d) => {
          const p = d.properties;
          const shortVal = metric === "tasaCierre" ? `${(p.tasaCierre * 100).toFixed(0)}%` : fmtInt(p.value);
          return `${p.label}\n${shortVal}`;
        },
        fontSize: 10,
        fontWeight: 600,
        fill: PALETTE.ink,
        stroke: "rgba(255,255,255,0.88)",
        strokeWidth: 3,
        paintOrder: "stroke",
        pointerEvents: "none",
      }),
    ],
  });

  // Wire click-to-filter on department polygons
  if (opts.onSelectDepto) {
    const geoGroup = svg.querySelector('g[aria-label="geo"]');
    if (geoGroup) {
      const paths = Array.from(geoGroup.querySelectorAll("path"));
      paths.forEach((pathEl, idx) => {
        const feat = features[idx];
        if (!feat) return;
        const depName = String(feat.properties.departamento);
        pathEl.setAttribute("data-depto", depName);
        pathEl.addEventListener("click", () => {
          opts.onSelectDepto!(selected === depName ? "Todos" : depName);
        });
      });
    }
  }

  const wrap = document.createElement("div");
  wrap.className = "obs-map-wrap";
  wrap.appendChild(svg);
  const hint = document.createElement("div");
  hint.className = "obs-map-hint";
  hint.textContent = opts.inferredNote
    ? `${opts.inferredNote} · Haz clic en un departamento para filtrar.`
    : selected
      ? `Filtrando por ${DEPTO_LABELS[stats.find((s) => s.departamento === selected)?.deptoIdx ?? 0] ?? selected}. Haz clic nuevamente para ver todo el país.`
      : "Haz clic en un departamento del mapa para filtrar.";
  wrap.appendChild(hint);
  return wrap;
}

export function plotStackedHorizontalBars(
  rows: { label: string; abiertos: number; cerrados: number; total: number; tasaCierre: number }[],
  width: number,
  opts?: { maxLabelChars?: number; height?: number; marginLeft?: number }
): HTMLElement {
  if (!rows.length) return emptyNode();
  const maxChars = opts?.maxLabelChars ?? 30;
  const trim = (s: string) => (s.length > maxChars ? `${s.slice(0, maxChars - 1)}…` : s);

  const flat = rows.flatMap((r) => [
    { label: trim(r.label), fullLabel: r.label, estado: "Cerrados", casos: r.cerrados, total: r.total, tasa: r.tasaCierre },
    { label: trim(r.label), fullLabel: r.label, estado: "Abiertos", casos: r.abiertos, total: r.total, tasa: r.tasaCierre },
  ]);

  const requestedMargin = opts?.marginLeft ?? Math.min(220, Math.max(120, Math.round(width * 0.34)));
  const marginLeft = Math.min(requestedMargin, Math.round(width * 0.44));
  const height = opts?.height ?? Math.max(220, rows.length * 28 + 46);

  const chart = Plot.plot({
    width,
    height,
    marginLeft,
    marginRight: 58,
    marginTop: 12,
    marginBottom: 32,
    style: BASE_PLOT_STYLE,
    x: { label: "Casos", grid: true, nice: true },
    y: { label: null, domain: rows.map((r) => trim(r.label)) },
    color: {
      domain: ["Cerrados", "Abiertos"],
      range: [PALETTE.closed, PALETTE.open],
    },
    marks: [
      Plot.barX(
        flat,
        Plot.stackX({
          x: "casos",
          y: "label",
          fill: "estado",
          title: (d) =>
            `${d.fullLabel}\n${d.estado}: ${fmtInt(d.casos)} (${fmtPct(d.total > 0 ? d.casos / d.total : 0)})\nTotal: ${fmtInt(d.total)} | Tasa cierre: ${fmtPct(d.tasa)}`,
          tip: true,
        })
      ),
      Plot.text(rows, {
        x: "total",
        y: (d) => trim(d.label),
        text: (d) => `${fmtInt(d.total)} (${(d.tasaCierre * 100).toFixed(0)}%)`,
        dx: 6,
        textAnchor: "start",
        fontSize: 11,
        fill: PALETTE.muted,
      }),
      Plot.ruleX([0], { stroke: PALETTE.border }),
    ],
  });

  return wrapWithLegend(
    [
      { label: "Cerrados", color: PALETTE.closed },
      { label: "Abiertos", color: PALETTE.open },
    ],
    chart
  );
}

export function plotSimpleHorizontalBars(
  rows: { label: string; count: number }[],
  width: number,
  opts?: { color?: string; maxLabelChars?: number; marginLeft?: number; xLabel?: string }
): HTMLElement {
  if (!rows.length) return emptyNode();
  const maxChars = opts?.maxLabelChars ?? 34;
  const trim = (s: string) => (s.length > maxChars ? `${s.slice(0, maxChars - 1)}…` : s);
  const data = rows.map((r) => ({ ...r, short: trim(r.label) }));
  const requestedMargin = opts?.marginLeft ?? Math.min(230, Math.max(120, Math.round(width * 0.34)));
  const marginLeft = Math.min(requestedMargin, Math.round(width * 0.44));
  const height = Math.max(200, rows.length * 26 + 44);
  const total = d3.sum(rows, (d) => d.count);

  const chart = Plot.plot({
    width,
    height,
    marginLeft,
    marginRight: 52,
    marginTop: 10,
    marginBottom: 32,
    style: BASE_PLOT_STYLE,
    x: { label: opts?.xLabel ?? "Registros", grid: true, nice: true },
    y: { label: null, domain: data.map((d) => d.short) },
    marks: [
      Plot.barX(data, {
        x: "count",
        y: "short",
        fill: opts?.color ?? PALETTE.closed,
        title: (d) => `${d.label}\n${fmtInt(d.count)} (${fmtPct(total > 0 ? d.count / total : 0)})`,
        tip: true,
      }),
      Plot.text(data, {
        x: "count",
        y: "short",
        text: (d) => fmtInt(d.count),
        dx: 5,
        textAnchor: "start",
        fontSize: 11,
        fill: PALETTE.muted,
      }),
      Plot.ruleX([0], { stroke: PALETTE.border }),
    ],
  });
  return chart as unknown as HTMLElement;
}

export function plotMonthlyComparison(
  series: { mes: string; mesNum: number; serie: string; casos: number }[],
  width: number,
  opts?: { domainColors?: Record<string, string>; yLabel?: string }
): HTMLElement {
  if (!series.length) return emptyNode();
  const colors = opts?.domainColors ?? {
    "Registrados 2025": PALETTE.open,
    "Cerrados 2025": PALETTE.closed,
  };
  const domain = Object.keys(colors);
  const range = Object.values(colors);

  const chart = Plot.plot({
    width,
    height: 270,
    marginLeft: 50,
    marginRight: 18,
    marginTop: 14,
    marginBottom: 32,
    style: BASE_PLOT_STYLE,
    x: { label: null, domain: series.filter((d) => d.serie === domain[0]).map((d) => d.mes) },
    y: { label: opts?.yLabel ?? "Casos", grid: true, zero: true, nice: true },
    color: { domain, range },
    marks: [
      Plot.lineY(series, {
        x: "mes",
        y: "casos",
        stroke: "serie",
        strokeWidth: 2,
        curve: "monotone-x",
      }),
      Plot.dot(series, {
        x: "mes",
        y: "casos",
        fill: "serie",
        r: 3.2,
        title: (d) => `${d.mes} · ${d.serie}: ${fmtInt(d.casos)}`,
        tip: true,
      }),
      Plot.ruleY([0], { stroke: PALETTE.border }),
    ],
  });

  return wrapWithLegend(
    domain.map((label, idx) => ({ label, color: range[idx] })),
    chart
  );
}

export function plotHourlyBars(
  rows: { hora: number; abiertos?: number; cerrados?: number; count: number }[],
  width: number,
  stacked = false
): HTMLElement {
  if (!rows.some((r) => r.count > 0)) return emptyNode("Sin registros con hora del hecho.");
  if (stacked) {
    const flat = rows.flatMap((r) => [
      { hora: r.hora, estado: "Cerrados", casos: r.cerrados ?? 0, total: r.count },
      { hora: r.hora, estado: "Abiertos", casos: r.abiertos ?? 0, total: r.count },
    ]);
    const chart = Plot.plot({
      width,
      height: 250,
      marginLeft: 48,
      marginRight: 16,
      marginTop: 12,
      marginBottom: 34,
      style: BASE_PLOT_STYLE,
      x: {
        label: "Hora del hecho",
        tickFormat: (d) => (Number(d) % 3 === 0 ? `${String(d).padStart(2, "0")}h` : ""),
      },
      y: { label: "Casos", grid: true, zero: true },
      color: { domain: ["Cerrados", "Abiertos"], range: [PALETTE.closed, PALETTE.open] },
      marks: [
        Plot.barY(
          flat,
          Plot.stackY({
            x: "hora",
            y: "casos",
            fill: "estado",
            title: (d) => `${String(d.hora).padStart(2, "0")}:00h · ${d.estado}: ${fmtInt(d.casos)} (Total: ${fmtInt(d.total)})`,
            tip: true,
          })
        ),
        Plot.ruleY([0], { stroke: PALETTE.border }),
      ],
    });
    return wrapWithLegend(
      [
        { label: "Cerrados", color: PALETTE.closed },
        { label: "Abiertos", color: PALETTE.open },
      ],
      chart
    );
  }

  const chart = Plot.plot({
    width,
    height: 250,
    marginLeft: 48,
    marginRight: 16,
    marginTop: 12,
    marginBottom: 34,
    style: BASE_PLOT_STYLE,
    x: {
      label: "Hora del hecho",
      tickFormat: (d) => (Number(d) % 3 === 0 ? `${String(d).padStart(2, "0")}h` : ""),
    },
    y: { label: "Casos", grid: true, zero: true },
    marks: [
      Plot.barY(rows, {
        x: "hora",
        y: "count",
        fill: PALETTE.closed,
        title: (d) => `${String(d.hora).padStart(2, "0")}:00h: ${fmtInt(d.count)}`,
        tip: true,
      }),
      Plot.ruleY([0], { stroke: PALETTE.border }),
    ],
  });
  return chart as unknown as HTMLElement;
}

export function plotBinnedBars(
  bins: { label: string; count: number; secondary?: number }[],
  width: number,
  opts?: { xLabel?: string; yLabel?: string; color?: string; legend?: [string, string]; colors?: [string, string] }
): HTMLElement {
  if (!bins.some((b) => b.count > 0 || (b.secondary ?? 0) > 0)) return emptyNode();
  if (opts?.legend) {
    const pairColors: [string, string] = opts.colors ?? [PALETTE.closed, PALETTE.legacy];
    const flat = bins.flatMap((b) => [
      { label: b.label, grupo: opts.legend![0], count: b.count },
      { label: b.label, grupo: opts.legend![1], count: b.secondary ?? 0 },
    ]);
    const chart = Plot.plot({
      width,
      height: 260,
      marginLeft: 50,
      marginRight: 16,
      marginTop: 12,
      marginBottom: 38,
      style: BASE_PLOT_STYLE,
      x: { label: opts.xLabel ?? null, domain: bins.map((b) => b.label) },
      y: { label: opts.yLabel ?? "Casos", grid: true, zero: true },
      color: { domain: opts.legend, range: pairColors },
      marks: [
        Plot.barY(
          flat,
          Plot.stackY({
            x: "label",
            y: "count",
            fill: "grupo",
            title: (d) => `${d.label} · ${d.grupo}: ${fmtInt(d.count)}`,
            tip: true,
          })
        ),
        Plot.ruleY([0], { stroke: PALETTE.border }),
      ],
    });
    return wrapWithLegend(
      [
        { label: opts.legend[0], color: pairColors[0] },
        { label: opts.legend[1], color: pairColors[1] },
      ],
      chart
    );
  }

  const chart = Plot.plot({
    width,
    height: 250,
    marginLeft: 50,
    marginRight: 16,
    marginTop: 12,
    marginBottom: 36,
    style: BASE_PLOT_STYLE,
    x: { label: opts?.xLabel ?? null, domain: bins.map((b) => b.label) },
    y: { label: opts?.yLabel ?? "Casos", grid: true, zero: true },
    marks: [
      Plot.barY(bins, {
        x: "label",
        y: "count",
        fill: opts?.color ?? PALETTE.closed,
        title: (d) => `${d.label}: ${fmtInt(d.count)}`,
        tip: true,
      }),
      Plot.text(bins, {
        x: "label",
        y: "count",
        text: (d) => (d.count > 0 ? fmtInt(d.count) : ""),
        dy: -6,
        fontSize: 10,
        fill: PALETTE.muted,
      }),
      Plot.ruleY([0], { stroke: PALETTE.border }),
    ],
  });
  return chart as unknown as HTMLElement;
}

export function plotSexHeatmap(
  cells: { x: string; y: string; count: number }[],
  width: number,
  opts: { xLabel: string; yLabel: string }
): HTMLElement {
  if (!cells.some((c) => c.count > 0)) return emptyNode();
  const maxVal = d3.max(cells, (c) => c.count) ?? 1;
  const chart = Plot.plot({
    width: Math.min(width, 540),
    height: 240,
    marginLeft: 86,
    marginRight: 20,
    marginTop: 14,
    marginBottom: 42,
    style: BASE_PLOT_STYLE,
    x: { label: opts.xLabel, domain: ["Mujer", "Hombre", "Sin dato"] },
    y: { label: opts.yLabel, domain: ["Hombre", "Mujer", "Sin dato"] },
    color: { scheme: "Blues", zero: true },
    marks: [
      Plot.cell(cells, {
        x: "x",
        y: "y",
        fill: "count",
        inset: 1.5,
      }),
      Plot.text(cells, {
        x: "x",
        y: "y",
        text: (d) => fmtInt(d.count),
        fill: (d) => (d.count > maxVal * 0.55 ? "#FFFFFF" : PALETTE.ink),
        fontWeight: 600,
        fontSize: 12,
      }),
    ],
  });
  return chart as unknown as HTMLElement;
}

export interface TableColumn<T> {
  label: string;
  align?: "left" | "right";
  render: (row: T) => string;
}

export function renderPaginatedTable<T>(
  rows: T[],
  columns: TableColumn<T>[],
  opts?: { pageSize?: number; emptyMsg?: string }
): HTMLElement {
  if (!rows.length) return emptyNode(opts?.emptyMsg);
  const pageSize = opts?.pageSize ?? 12;
  let page = 0;
  const totalPages = Math.max(1, Math.ceil(rows.length / pageSize));

  const container = document.createElement("div");

  function draw() {
    const start = page * pageSize;
    const slice = rows.slice(start, start + pageSize);
    const thead = columns
      .map((c) => `<th class="${c.align === "right" ? "is-num" : ""}">${escapeHtml(c.label)}</th>`)
      .join("");
    const tbody = slice
      .map(
        (r) =>
          `<tr>${columns
            .map((c) => `<td class="${c.align === "right" ? "is-num" : ""}">${c.render(r)}</td>`)
            .join("")}</tr>`
      )
      .join("");

    const pagerHtml =
      totalPages > 1
        ? `<div class="obs-pagination">
            <span>Mostrando ${fmtInt(start + 1)}–${fmtInt(Math.min(start + pageSize, rows.length))} de ${fmtInt(rows.length)}</span>
            <div style="display:flex;gap:6px">
              <button type="button" data-page="prev" ${page === 0 ? "disabled" : ""}>Anterior</button>
              <button type="button" data-page="next" ${page >= totalPages - 1 ? "disabled" : ""}>Siguiente</button>
            </div>
          </div>`
        : "";

    container.innerHTML = `<div class="obs-table-wrap"><table class="obs-table"><thead><tr>${thead}</tr></thead><tbody>${tbody}</tbody></table></div>${pagerHtml}`;
    container.querySelector('[data-page="prev"]')?.addEventListener("click", () => {
      if (page > 0) {
        page--;
        draw();
      }
    });
    container.querySelector('[data-page="next"]')?.addEventListener("click", () => {
      if (page < totalPages - 1) {
        page++;
        draw();
      }
    });
  }

  draw();
  return container;
}
