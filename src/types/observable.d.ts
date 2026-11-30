declare module "@observablehq/runtime" {
  export class RuntimeError extends Error {
    input?: string;
  }

  export interface Observer {
    pending?: () => void;
    fulfilled?: (value: unknown, name?: string) => void;
    rejected?: (error: Error, name?: string) => void;
  }

  export class Variable {
    define(name: string | null, inputs: string[], definition: (...args: any[]) => any): this;
    define(name: string | null, definition: (...args: any[]) => any): this;
    define(inputs: string[], definition: (...args: any[]) => any): this;
    define(definition: (...args: any[]) => any): this;
    import(remote: string, module: Module): this;
    import(remote: string, name: string, module: Module): this;
    delete(): void;
  }

  export class Module {
    define(name: string, inputs: string[], definition: (...args: any[]) => any): Variable;
    define(name: string, definition: (...args: any[]) => any): Variable;
    redefine(name: string, inputs: string[], definition: (...args: any[]) => any): Variable;
    redefine(name: string, definition: (...args: any[]) => any): Variable;
    variable(observer?: Observer | boolean): Variable;
    value(name: string): Promise<unknown>;
  }

  export class Runtime {
    constructor(builtins?: Record<string, () => unknown>);
    module(define?: (runtime: Runtime, observer: (name?: string) => Observer) => void, observer?: (name?: string) => Observer): Module;
    dispose(): void;
  }
}

declare module "@observablehq/inputs" {
  export interface BaseOptions<T = unknown> {
    label?: string | Node;
    value?: T;
    disabled?: boolean;
    width?: number | string;
  }

  export interface SelectOptions<T = unknown> extends BaseOptions<T> {
    format?: (value: T) => string;
    multiple?: boolean;
    sort?: boolean;
    unique?: boolean;
  }

  export interface RadioOptions<T = unknown> extends BaseOptions<T> {
    format?: (value: T) => string;
  }

  export interface TextOptions extends BaseOptions<string> {
    placeholder?: string;
    type?: string;
    datalist?: string[];
    submit?: boolean | string;
  }

  export interface SearchOptions<T = unknown> extends BaseOptions<T[]> {
    placeholder?: string;
    columns?: string[];
    query?: string;
  }

  export interface ToggleOptions extends BaseOptions<boolean> {
    values?: [unknown, unknown];
  }

  export interface InputElement<T = unknown> extends HTMLElement {
    value: T;
  }

  export function select<T>(data: Iterable<T>, options?: SelectOptions<T>): InputElement<T>;
  export function radio<T>(data: Iterable<T>, options?: RadioOptions<T>): InputElement<T>;
  export function text(options?: TextOptions): InputElement<string>;
  export function toggle(options?: ToggleOptions): InputElement<boolean>;
  export function checkbox<T>(data: Iterable<T>, options?: RadioOptions<T[]>): InputElement<T[]>;
}
