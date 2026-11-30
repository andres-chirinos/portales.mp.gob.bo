import { Runtime, type Module, type Observer } from "@observablehq/runtime";

export type CleanupFn = () => void;

export interface ObservableGenerator<T> {
  next(): Promise<IteratorResult<T, void>>;
  return(): Promise<IteratorResult<T, void>>;
  throw(err?: unknown): Promise<IteratorResult<T, void>>;
  [Symbol.asyncIterator](): ObservableGenerator<T>;
}

/**
 * Minimal Observable-compatible Generators implementation (`observe` and `input`)
 * for driving reactive Observable Runtime DAGs without external stdlib overhead.
 */
export const Generators = {
  observe<T>(initialize: (change: (value: T) => void) => CleanupFn | void): ObservableGenerator<T> {
    let resolveNext: ((result: IteratorResult<T, void>) => void) | null = null;
    let hasPending = false;
    let pendingValue: T;
    let done = false;

    const dispose = initialize((value: T) => {
      if (done) return;
      if (resolveNext) {
        const res = resolveNext;
        resolveNext = null;
        res({ value, done: false });
      } else {
        pendingValue = value;
        hasPending = true;
      }
    });

    return {
      async next(): Promise<IteratorResult<T, void>> {
        if (done) return { value: undefined, done: true };
        if (hasPending) {
          hasPending = false;
          return { value: pendingValue, done: false };
        }
        return new Promise<IteratorResult<T, void>>((resolve) => {
          resolveNext = resolve;
        });
      },
      async return(): Promise<IteratorResult<T, void>> {
        if (!done) {
          done = true;
          if (typeof dispose === "function") dispose();
          if (resolveNext) {
            const res = resolveNext;
            resolveNext = null;
            res({ value: undefined, done: true });
          }
        }
        return { value: undefined, done: true };
      },
      async throw(err?: unknown): Promise<IteratorResult<T, void>> {
        done = true;
        if (typeof dispose === "function") dispose();
        throw err;
      },
      [Symbol.asyncIterator]() {
        return this;
      },
    };
  },

  input<T>(element: HTMLElement & { value?: T }): ObservableGenerator<T> {
    return Generators.observe<T>((change) => {
      const eventName = element.tagName === "SELECT" ? "change" : "input";
      const onEvent = () => change(element.value as T);
      element.addEventListener("input", onEvent);
      if (eventName !== "input") element.addEventListener(eventName, onEvent);
      change(element.value as T);
      return () => {
        element.removeEventListener("input", onEvent);
        if (eventName !== "input") element.removeEventListener(eventName, onEvent);
      };
    });
  },
};

/**
 * Create an Observable Observer that mounts returned DOM nodes or text into a container.
 */
export function domObserver(container: HTMLElement | null): Observer {
  if (!container) return {};
  return {
    pending() {
      if (!container.hasChildNodes()) {
        container.innerHTML = `<div class="obs-loading">Calculando…</div>`;
      }
    },
    fulfilled(value: unknown) {
      if (value === undefined || value === null) return;
      if (value instanceof Node) {
        if (container.childNodes.length === 1 && container.firstChild === value) return;
        container.replaceChildren(value);
      } else if (typeof value === "string") {
        container.innerHTML = value;
      } else {
        container.textContent = String(value);
      }
    },
    rejected(error: Error) {
      const msg = error?.message || "Error al renderizar visualización";
      container.innerHTML = `<div class="obs-error">${escapeHtml(msg)}</div>`;
      console.error("[OJS]", error);
    },
  };
}

export function escapeHtml(str: string): string {
  return str
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

/**
 * Programmatically update an @observablehq/inputs element and notify the Runtime DAG.
 */
export function setInputValue(el: HTMLElement & { value?: unknown }, value: unknown): void {
  el.value = value;
  el.dispatchEvent(new Event("input", { bubbles: true }));
}

export interface OjsWorkspace {
  runtime: Runtime;
  module: Module;
  cell: (cellId: string, inputs: string[], fn: (...args: any[]) => any) => void;
  calc: (name: string, inputs: string[], fn: (...args: any[]) => any) => void;
  effect: (name: string, inputs: string[], fn: (...args: any[]) => any) => void;
  viewof: (name: string, container: HTMLElement | null, inputs: string[], fn: (...args: any[]) => any) => void;
}

/**
 * Initialize an Observable Runtime module with responsive `width` cell and cleanup on unload.
 */
export function createOjsWorkspace(measureSelector = ".obs-main"): OjsWorkspace {
  const runtime = new Runtime({ Generators: () => Generators });
  const module = runtime.module();

  const measureEl = document.querySelector<HTMLElement>(measureSelector) ?? document.body;
  module.define("mainWidth", [], () =>
    Generators.observe<number>((change) => {
      let rafId = 0;
      const emit = () => {
        const w = Math.max(320, Math.floor(measureEl.clientWidth - 40));
        change(w);
      };
      emit();
      const ro = new ResizeObserver(() => {
        if (rafId) cancelAnimationFrame(rafId);
        rafId = requestAnimationFrame(emit);
      });
      ro.observe(measureEl);
      return () => {
        if (rafId) cancelAnimationFrame(rafId);
        ro.disconnect();
      };
    })
  );

  window.addEventListener("pagehide", () => runtime.dispose(), { once: true });

  return {
    runtime,
    module,
    cell(cellId: string, inputs: string[], fn: (...args: any[]) => any) {
      const container = document.getElementById(cellId);
      module.variable(domObserver(container)).define(cellId, inputs, fn);
    },
    calc(name: string, inputs: string[], fn: (...args: any[]) => any) {
      module.define(name, inputs, fn);
    },
    effect(name: string, inputs: string[], fn: (...args: any[]) => any) {
      module.variable(true).define(name, inputs, fn);
    },
    viewof(name: string, container: HTMLElement | null, inputs: string[], fn: (...args: any[]) => any) {
      const viewName = `viewof ${name}`;
      module.variable(domObserver(container)).define(viewName, inputs, fn);
      module.define(name, ["Generators", viewName], (G: typeof Generators, el: HTMLElement) => G.input(el));
    },
  };
}
