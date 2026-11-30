export interface ViewConfig {
  id: string;
  slug: string;
  group: "casos" | "registros";
  navLabel: string;
  eyebrow: string;
  title: string;
  subtitle: string;
  dataFile: string;
  sourceLabel: string;
  sourcePath: string;
  hasGeo?: boolean;
}

export const VIEWS: ViewConfig[] = [
  {
    id: "abiertos-cerrados",
    slug: "",
    group: "casos",
    navLabel: "Abiertos y Cerrados",
    eyebrow: "Casos Penales 2025 · Panorama General",
    title: "Casos Abiertos y Cerrados 2025",
    subtitle:
      "Seguimiento de denuncias ingresadas en 2025 y casos cerrados ese año, en relación con los cuatro registros temáticos especializados.",
    dataFile: "abiertos-cerrados.json",
    sourceLabel: "Ministerio Público — Casos 2025",
    sourcePath: "data/casos-registrados-2025/datapackage.json",
    hasGeo: true,
  },
  {
    id: "violencia-domestica",
    slug: "violencia-domestica",
    group: "casos",
    navLabel: "Violencia Doméstica",
    eyebrow: "Casos Penales 2025 · Violencia Familiar",
    title: "Violencia Familiar o Doméstica",
    subtitle:
      "Denuncias por violencia familiar o doméstica en 2025 con su estado de resolución, tiempos de cierre y perfil de las personas involucradas.",
    dataFile: "violencia-domestica.json",
    sourceLabel: "Ministerio Público — Violencia Doméstica",
    sourcePath: "data/violencia-domestica-2025/datapackage.json",
    hasGeo: true,
  },
  {
    id: "genero-violencia",
    slug: "genero-violencia",
    group: "casos",
    navLabel: "Género y Violencia",
    eyebrow: "Casos Penales 2025 · Población Vulnerable",
    title: "Delitos de Género y Violencia",
    subtitle:
      "Denuncias por delitos de género y violencia en 2025 con su estado abierto o cerrado en el Ministerio Público.",
    dataFile: "genero-violencia.json",
    sourceLabel: "Ministerio Público — Género y Violencia",
    sourcePath: "data/delitos-de-genero-y-violencia-2025/datapackage.json",
    hasGeo: true,
  },
  {
    id: "delitos-por-robo",
    slug: "delitos-por-robo",
    group: "casos",
    navLabel: "Delitos por Robo",
    eyebrow: "Casos Penales 2025 · Con ubicación",
    title: "Delitos de Robo y Hurto",
    subtitle:
      "Mapa de lugares reportados, horarios frecuentes y proporción de casos cerrados por tipo de delito.",
    dataFile: "robo.json",
    sourceLabel: "Ministerio Público — Delitos por Robo",
    sourcePath: "data/delitos-por-robo-2025/datapackage.json",
    hasGeo: true,
  },
  {
    id: "ambientes-digitales",
    slug: "ambientes-digitales",
    group: "casos",
    navLabel: "Ambientes Digitales",
    eyebrow: "Casos Penales 2025 · Niñez y Adolescencia",
    title: "Delitos en Ambientes Digitales",
    subtitle:
      "Denuncias contra niñas, niños y adolescentes en medios digitales junto con su estado actual y distribución por departamento.",
    dataFile: "ambientes-digitales.json",
    sourceLabel: "Ministerio Público — Ambientes Digitales",
    sourcePath: "data/delitos-en-ambientes-digitales/datapackage.json",
    hasGeo: true,
  },
  {
    id: "personas-rebeldia",
    slug: "personas-rebeldia",
    group: "registros",
    navLabel: "Rebeldía",
    eyebrow: "Registros Públicos · Justicia Libre",
    title: "Personas Declaradas en Rebeldía",
    subtitle:
      "Evolución histórica de declaratorias de rebeldía, edades al inicio del proceso y distribución departamental estimada por código de caso.",
    dataFile: "rebeldia.json",
    sourceLabel: "Ministerio Público — Personas en Rebeldía",
    sourcePath: "data/endpoint_personas-rebeldia/datapackage.json",
    hasGeo: true,
  },
  {
    id: "personas-desaparecidas",
    slug: "personas-desaparecidas",
    group: "registros",
    navLabel: "Desaparecidas",
    eyebrow: "Registros Públicos · Justicia Libre",
    title: "Personas Desaparecidas",
    subtitle:
      "Registro público de reportes de desaparición por año, sexo y grupos de población vulnerable.",
    dataFile: "desaparecidas.json",
    sourceLabel: "Ministerio Público — Personas Desaparecidas",
    sourcePath: "data/endpoint_personas-desaparecidas/datapackage.json",
    hasGeo: false,
  },
  {
    id: "perdida-dominio",
    slug: "perdida-dominio",
    group: "registros",
    navLabel: "Pérdida de Dominio",
    eyebrow: "Registros Públicos · Bienes Incautados",
    title: "Pérdida de Dominio de Bienes",
    subtitle:
      "Inventario público de bienes sujetos a pérdida de dominio según tipo de bien, año de registro y referencia departamental.",
    dataFile: "perdida-dominio.json",
    sourceLabel: "Ministerio Público — Pérdida de Dominio",
    sourcePath: "data/endpoint_perdida-dominio-bienes/datapackage.json",
    hasGeo: true,
  },
  {
    id: "edictos",
    slug: "edictos",
    group: "registros",
    navLabel: "Edictos",
    eyebrow: "Registros Públicos · Notificaciones Penales",
    title: "Edictos Judiciales",
    subtitle:
      "Notificaciones por edicto publicadas por fiscalías departamentales y asientos fiscales, según actuación.",
    dataFile: "edictos.json",
    sourceLabel: "Ministerio Público — Edictos Judiciales",
    sourcePath: "data/endpoint_edictos/datapackage.json",
    hasGeo: true,
  },
];

export function withBase(path: string, base: string = import.meta.env.BASE_URL): string {
  const cleanBase = base.endsWith("/") ? base : `${base}/`;
  const cleanPath = path.replace(/^\/+/, "");
  return `${cleanBase}${cleanPath}`;
}
