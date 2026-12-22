#!/usr/bin/env node
// Pandoc JSON filter (run 7, the audit of run 6): every formula rendered ahead of time with KaTeX
// (bench/node_modules/katex, the same KaTeX and call as the md-to-pdf best-effort route), as HTML, so that WeasyPrint,
// which runs no JavaScript and lays out no MathML, prints typeset formulas. Harness-written (about 15 lines on the
// documented pandoc-filter and katex APIs); no network. The page also needs KaTeX's stylesheet (convert.sh adds it).
const pandoc = require("pandoc-filter");
const katex = require("katex");
pandoc.toJSONFilter((type, value) => {
  if (type !== "Math") return;
  const [mathType, tex] = value;
  const displayMode = mathType.t === "DisplayMath";
  return pandoc.RawInline("html", katex.renderToString(tex, { displayMode, throwOnError: false, output: "html" }));
});
