import { defineConfig } from "astro/config";

export default defineConfig({
  site: "https://www.andreschirinos.com",
  base: "/portales.mp.gob.bo",
  output: "static",
  trailingSlash: "ignore",
  build: {
    assets: "_astro",
  },
  server: {
    allowedHosts: [".trycloudflare.com"],
  },
});
