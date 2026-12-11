export default function (cfg) {
  cfg.addPassthroughCopy("src/images");
  cfg.addPassthroughCopy("src/style.css");
  cfg.addCollection("artistes", c => c.getFilteredByGlob("src/artistes/*.md").sort((a, b) => a.data.ordre - b.data.ordre));
  cfg.addFilter("cap", s => s ? s[0].toUpperCase() + s.slice(1) : "");
  cfg.addFilter("slug2", s => (s || "").normalize("NFKD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-"));
  return { dir: { input: "src", output: "_site" }, pathPrefix: process.env.PATH_PREFIX || "/" };
}
