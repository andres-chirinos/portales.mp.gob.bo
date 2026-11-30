import * as Inputs from "@observablehq/inputs";
import { DEPTO_LABELS, DEPTOS, fmtInt } from "./data";
import { escapeHtml, setInputValue, type OjsWorkspace } from "./runtime";

export interface FilterBinding {
  name: string;
  label: string;
  defaultValue: string;
  format?: (val: string) => string;
  resetToDefault: () => void;
  setValue: (val: string) => void;
}

export interface FilterController {
  bindings: Map<string, FilterBinding>;
  setFilter: (name: string, val: string) => void;
  resetAll: () => void;
  updateStateUI: (values: Record<string, string>, filteredCount: number, totalCount: number) => void;
}

export function getUrlParam(key: string, fallback: string): string {
  const params = new URLSearchParams(window.location.search);
  const v = params.get(key);
  return v !== null && v !== "" ? v : fallback;
}

export function syncUrlParams(values: Record<string, string>, bindings: Map<string, FilterBinding>): void {
  const params = new URLSearchParams();
  for (const [name, binding] of bindings) {
    const val = values[name];
    if (val !== undefined && val !== "" && val !== binding.defaultValue) {
      params.set(name, val);
    }
  }
  const qs = params.toString();
  const nextUrl = qs ? `${window.location.pathname}?${qs}` : window.location.pathname;
  if (nextUrl !== `${window.location.pathname}${window.location.search}`) {
    window.history.replaceState(null, "", nextUrl);
  }
}

export function createFilterController(_ws?: OjsWorkspace): FilterController {
  const bindings = new Map<string, FilterBinding>();
  const coreEl = document.getElementById("obs-filters-core");
  const moreEl = document.getElementById("obs-filters-more");
  const moreWrap = document.getElementById("obs-filters-more-wrap");
  const resetBtn = document.getElementById("obs-reset-filters");

  if (!coreEl || !moreEl) {
    throw new Error("Missing sidebar filter containers in layout.");
  }

  const controller: FilterController = {
    bindings,
    setFilter(name: string, val: string) {
      bindings.get(name)?.setValue(val);
    },
    resetAll() {
      const depto = bindings.get("depto");
      let deptoChanged = false;
      if (depto) {
        const selEl = document.querySelector<HTMLElement & { value?: unknown }>('[data-filter-host="depto"] form');
        if (selEl && selEl.value !== depto.defaultValue) deptoChanged = true;
        depto.resetToDefault();
      }
      for (const [name, binding] of bindings) {
        if (name === "depto") continue;
        if (name === "muni" && deptoChanged) continue;
        binding.resetToDefault();
      }
    },
    updateStateUI(values: Record<string, string>, filteredCount: number, totalCount: number) {
      const countEl = document.getElementById("obs-sidebar-count");
      if (countEl) {
        countEl.innerHTML = `Mostrando <strong>${fmtInt(filteredCount)}</strong> de ${fmtInt(totalCount)} registros`;
      }

      const active: { name: string; label: string; display: string }[] = [];
      for (const [name, binding] of bindings) {
        const val = values[name];
        if (val !== undefined && val !== "" && val !== binding.defaultValue) {
          active.push({
            name,
            label: binding.label,
            display: binding.format ? binding.format(val) : val,
          });
        }
      }

      const badge = document.getElementById("obs-filter-badge");
      if (badge) {
        badge.textContent = String(active.length);
        badge.hidden = active.length === 0;
      }

      const chipsBar = document.getElementById("obs-chips-bar");
      if (chipsBar) {
        if (active.length === 0) {
          chipsBar.hidden = true;
          chipsBar.innerHTML = "";
        } else {
          chipsBar.hidden = false;
          chipsBar.innerHTML =
            `<span class="obs-chips-label">Filtros activos</span>` +
            active
              .map(
                (c) =>
                  `<span class="obs-chip"><span>${escapeHtml(c.label)}: <strong>${escapeHtml(c.display)}</strong></span><button type="button" data-clear-filter="${escapeHtml(c.name)}" aria-label="Quitar filtro ${escapeHtml(c.label)}">×</button></span>`
              )
              .join("") +
            `<button type="button" class="obs-chips-clear" id="obs-chips-clear-all">Limpiar todo</button>`;

          chipsBar.querySelectorAll<HTMLButtonElement>("[data-clear-filter]").forEach((btn) => {
            btn.addEventListener("click", () => {
              const fname = btn.dataset.clearFilter;
              if (fname) bindings.get(fname)?.resetToDefault();
            });
          });
          document.getElementById("obs-chips-clear-all")?.addEventListener("click", () => controller.resetAll());
        }
      }

      if (moreWrap) {
        const hasMoreActive = active.some((a) => {
          const b = bindings.get(a.name);
          return b && moreEl.contains(document.querySelector(`[data-filter-host="${a.name}"]`));
        });
        if (hasMoreActive) (moreWrap as HTMLDetailsElement).open = true;
      }

      syncUrlParams(values, bindings);
    },
  };

  resetBtn?.addEventListener("click", () => controller.resetAll());
  return controller;
}

function makeHost(parent: HTMLElement, name: string): HTMLElement {
  const host = document.createElement("div");
  host.dataset.filterHost = name;
  parent.appendChild(host);
  return host;
}

export function addSectionHeading(section: "core" | "more", title: string): void {
  const parent = document.getElementById(section === "core" ? "obs-filters-core" : "obs-filters-more");
  if (!parent) return;
  const el = document.createElement("div");
  el.className = "obs-filter-section-label";
  el.textContent = title;
  parent.appendChild(el);
}

export function addSelectFilter(
  ws: OjsWorkspace,
  ctrl: FilterController,
  opts: {
    name: string;
    label: string;
    section: "core" | "more";
    options: string[];
    defaultValue?: string;
    format?: (val: string) => string;
  }
): void {
  const parent = document.getElementById(opts.section === "core" ? "obs-filters-core" : "obs-filters-more")!;
  const host = makeHost(parent, opts.name);
  const def = opts.defaultValue ?? "Todos";
  const initial = getUrlParam(opts.name, def);
  const validInitial = opts.options.includes(initial) ? initial : def;

  let currentEl: HTMLElement | null = null;
  ws.viewof(opts.name, host, [], () => {
    currentEl = Inputs.select(opts.options, {
      label: opts.label,
      value: validInitial,
      format: opts.format,
    });
    return currentEl;
  });

  ctrl.bindings.set(opts.name, {
    name: opts.name,
    label: opts.label,
    defaultValue: def,
    format: opts.format,
    resetToDefault: () => currentEl && setInputValue(currentEl, def),
    setValue: (v: string) => currentEl && setInputValue(currentEl, v),
  });
}

export function addRadioFilter(
  ws: OjsWorkspace,
  ctrl: FilterController,
  opts: {
    name: string;
    label: string;
    section: "core" | "more";
    options: string[];
    defaultValue?: string;
    format?: (val: string) => string;
  }
): void {
  const parent = document.getElementById(opts.section === "core" ? "obs-filters-core" : "obs-filters-more")!;
  const host = makeHost(parent, opts.name);
  const def = opts.defaultValue ?? "Todos";
  const initial = getUrlParam(opts.name, def);
  const validInitial = opts.options.includes(initial) ? initial : def;

  let currentEl: HTMLElement | null = null;
  ws.viewof(opts.name, host, [], () => {
    currentEl = Inputs.radio(opts.options, {
      label: opts.label,
      value: validInitial,
      format: opts.format,
    });
    return currentEl;
  });

  ctrl.bindings.set(opts.name, {
    name: opts.name,
    label: opts.label,
    defaultValue: def,
    format: opts.format,
    resetToDefault: () => currentEl && setInputValue(currentEl, def),
    setValue: (v: string) => currentEl && setInputValue(currentEl, v),
  });
}

export function addTextFilter(
  ws: OjsWorkspace,
  ctrl: FilterController,
  opts: {
    name: string;
    label: string;
    section: "core" | "more";
    placeholder?: string;
  }
): void {
  const parent = document.getElementById(opts.section === "core" ? "obs-filters-core" : "obs-filters-more")!;
  const host = makeHost(parent, opts.name);
  const def = "";
  const initial = getUrlParam(opts.name, def);

  let currentEl: HTMLElement | null = null;
  ws.viewof(opts.name, host, [], () => {
    currentEl = Inputs.text({
      label: opts.label,
      value: initial,
      placeholder: opts.placeholder ?? "Escribir para buscar…",
    });
    return currentEl;
  });

  ctrl.bindings.set(opts.name, {
    name: opts.name,
    label: opts.label,
    defaultValue: def,
    resetToDefault: () => currentEl && setInputValue(currentEl, def),
    setValue: (v: string) => currentEl && setInputValue(currentEl, v),
  });
}

/**
 * Add Department select + cascading Municipality select driven reactively by Observable Runtime.
 */
export function addGeoCascadeFilters(
  ws: OjsWorkspace,
  ctrl: FilterController,
  opts: {
    deptoCol: number[];
    muniCol?: number[];
    muniDict?: string[];
  }
): void {
  addSectionHeading("core", "Ubicación");

  const deptoOptions = ["Todos", ...DEPTOS];
  const deptoFormat = (v: string) => {
    if (v === "Todos") return "Todo el país";
    const idx = DEPTOS.indexOf(v as (typeof DEPTOS)[number]);
    return idx >= 0 ? DEPTO_LABELS[idx] : v;
  };

  addSelectFilter(ws, ctrl, {
    name: "depto",
    label: "Departamento",
    section: "core",
    options: deptoOptions,
    defaultValue: "Todos",
    format: deptoFormat,
  });

  if (!opts.muniCol || !opts.muniDict) return;

  // Precompute valid municipalities per department index
  const munisByDepto = new Map<number, string[]>();
  const allMunisSet = new Set<string>();
  for (let i = 0; i < opts.muniCol.length; i++) {
    const mName = opts.muniDict[opts.muniCol[i]];
    if (!mName || mName === "Sin dato") continue;
    allMunisSet.add(mName);
    const d = opts.deptoCol[i];
    if (d >= 0) {
      let arr = munisByDepto.get(d);
      if (!arr) {
        arr = [];
        munisByDepto.set(d, arr);
      }
      if (!arr.includes(mName)) arr.push(mName);
    }
  }
  const sortedAllMunis = Array.from(allMunisSet).sort((a, b) => a.localeCompare(b, "es"));
  for (const [k, arr] of munisByDepto) {
    arr.sort((a, b) => a.localeCompare(b, "es"));
    munisByDepto.set(k, arr);
  }

  const muniParent = document.getElementById("obs-filters-core")!;
  const muniHost = makeHost(muniParent, "muni");
  let pendingInitialMuni: string | null = getUrlParam("muni", "Todos");
  let currentMuniEl: HTMLElement | null = null;

  ws.viewof("muni", muniHost, ["depto"], (depto: string) => {
    const dIdx = DEPTOS.indexOf(depto as (typeof DEPTOS)[number]);
    const list = dIdx >= 0 ? munisByDepto.get(dIdx) ?? [] : sortedAllMunis;
    const options = ["Todos", ...list];
    let val = "Todos";
    if (pendingInitialMuni && options.includes(pendingInitialMuni)) {
      val = pendingInitialMuni;
    }
    pendingInitialMuni = null;
    currentMuniEl = Inputs.select(options, {
      label: "Municipio",
      value: val,
    });
    return currentMuniEl;
  });

  ctrl.bindings.set("muni", {
    name: "muni",
    label: "Municipio",
    defaultValue: "Todos",
    resetToDefault: () => currentMuniEl && setInputValue(currentMuniEl, "Todos"),
    setValue: (v: string) => currentMuniEl && setInputValue(currentMuniEl, v),
  });
}
