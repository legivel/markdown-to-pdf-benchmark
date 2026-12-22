// md-to-pdf best-effort config (run 4), passed with --config-file. Only md-to-pdf's documented options
// (dist/lib/config.d.ts; README "Use your own or remote stylesheets/scripts", "config file can be a Javascript file"):
// - pdf_options: A4, 20 mm, and Puppeteer's documented `outline: true` and `tagged: true` (the audit of run 3 finding 2).
// - page_media_type: print (run 3: with md-to-pdf's default "screen", Chrome does not repeat the table header).
// - stylesheet: page.css + page-best.css (table rules, Noto Sans Math), as in the run 3.
// - basedir: bench/, served by md-to-pdf's own local file server, so that the KaTeX stylesheet and its fonts load by
//   root-relative URL (/node_modules/katex/dist/...).
// - script (the audit of run 3 finding 5): the same mermaid.min.js and KaTeX (katex.min.js + contrib/auto-render.min.js) that
//   Chrome best-effort uses, from bench/node_modules, then one inline script that
//     1. adds the KaTeX stylesheet, 2. runs KaTeX auto-render with $$…$$ (display) and $…$ (inline) delimiters on the
//     HTML that marked made (marked has no math syntax: what it does to the TeX before auto-render sees it is part of
//     this route), 3. turns each ```mermaid code block (marked: <pre><code class="hljs mermaid">) into
//     <pre class="mermaid"> with its text, initialises Mermaid with the same font options as Chrome best-effort
//     (chrome-lib.mjs MERMAID_CONFIG) and runs it.
//   md-to-pdf then waits for network idle (500 ms) and prints; it has no documented option to wait for a script.
// Run 6 (the audit of run 4 findings 3 and 6): maths and footnotes at parser level through md-to-pdf's
// documented `marked_extensions` («Custom Extensions to be passed to marked», config.d.ts; marked 4.3 extension API),
// the same level Chrome best-effort gets from markdown-it-texmath and markdown-it-footnote:
// - math: $$…$$ (display) and $…$ (inline) are read by the parser before emphasis, and rendered by KaTeX in Node
//   (katex.renderToString, the KaTeX of bench/node_modules; run 7 replaces it, see below). KaTeX auto-render in the
//   page is no longer used.
// - footnotes: [^id] references become numbered superscript links; [^id]: definitions are rendered as numbered notes,
//   and the page script moves them to the end of the document (markdown-it-footnote's layout).
// - callouts: a blockquote that starts with [!NOTE], [!TIP], [!IMPORTANT], [!WARNING] or [!CAUTION] becomes a titled
//   alert box with the class names and the stylesheets that markdown-it-github-alerts gives Chrome best-effort.
// Run 7 (the audit of run 6):
// - math: the PUBLISHED marked-katex-extension 5.1.13 (`$`/`$$`, throwOnError false, nonStandard true), with KaTeX
//   0.18.10 from bench/md-to-pdf-katex (its peer range stops below 0.19; the other routes use KaTeX 0.19.1). Its
//   stylesheet is that KaTeX's own. Same gates and the same page by eye as the harness-written extension it replaces
//   (checked on 10 Nov 2026).
// - footnotes and callouts: HARNESS-WRITTEN (about 50 lines below), not a published plugin. Checked 9 Nov (npm
//   peerDependencies): marked-footnote 1.4.0 and marked-alert 2.1.2 need marked 7 or later, and md-to-pdf 5.2.5 pins
//   marked 4.3.0. They give md-to-pdf more than its default user gets; every table that shows md-to-pdf best-effort
//   says so, and the code is published with the harness for its maintainers to review. Known limits: a
//   footnote definition needs a space after the colon; alerts take the five upper-case kinds only.
const path = require("path");
const bench = path.resolve(__dirname, "..");
const nm = path.join(bench, "node_modules");
const NOTO_SANS = '"Noto Sans", sans-serif';
const MERMAID_CONFIG = {
  startOnLoad: false, securityLevel: "loose", fontFamily: NOTO_SANS,
  themeVariables: { fontFamily: NOTO_SANS },
  themeCSS: `* { font-family: ${NOTO_SANS} !important; }`,
  sequence: { actorFontFamily: NOTO_SANS, noteFontFamily: NOTO_SANS, messageFontFamily: NOTO_SANS },
  c4: { personFontFamily: NOTO_SANS, boundaryFontFamily: NOTO_SANS, messageFontFamily: NOTO_SANS },
};
const markedKatex = require(path.join(bench, "md-to-pdf-katex/node_modules/marked-katex-extension"));
const footnoteNumber = new Map();
const fnNo = (id) => { if (!footnoteNumber.has(id)) footnoteNumber.set(id, footnoteNumber.size + 1); return footnoteNumber.get(id); };
const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const FOOTNOTE_REF = {
  name: "footnoteRef", level: "inline",
  start(src) { const i = src.indexOf("[^"); return i < 0 ? undefined : i; },
  tokenizer(src) {
    const m = /^\[\^([^\]\s]+)\](?!:)/.exec(src);
    if (m) return { type: "footnoteRef", raw: m[0], id: m[1] };
  },
  renderer(t) { const n = fnNo(t.id); return `<sup class="footnote-ref"><a href="#fn-${esc(t.id)}">${n}</a></sup>`; },
};
const FOOTNOTE_DEF = {
  name: "footnoteDef", level: "block",
  start(src) { const m = /^\[\^[^\]\s]+\]:/m.exec(src); return m ? m.index : undefined; },
  tokenizer(src) {
    const m = /^\[\^([^\]\s]+)\]:[ \t]+([^\n]*(?:\n(?![ \t]*\n|\[\^)[^\n]*)*)(?:\n+|$)/.exec(src);
    if (!m) return;
    const t = { type: "footnoteDef", raw: m[0], id: m[1], tokens: [] };
    this.lexer.inline(m[2], t.tokens);
    return t;
  },
  renderer(t) {
    const n = fnNo(t.id);
    return `<div class="footnote-def" id="fn-${esc(t.id)}"><sup>${n}</sup> ${this.parser.parseInline(t.tokens)}</div>\n`;
  },
};
const ALERT = {
  name: "alert", level: "block",
  start(src) { const m = /^ {0,3}> ?\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]/m.exec(src); return m ? m.index : undefined; },
  tokenizer(src) {
    const m = /^ {0,3}> ?\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\][ \t]*\n((?: {0,3}>[^\n]*(?:\n|$))*)\n*/.exec(src);
    if (!m) return;
    const inner = m[2].replace(/^ {0,3}> ?/gm, "");
    const t = { type: "alert", raw: m[0], kind: m[1].toLowerCase(), tokens: [] };
    this.lexer.blockTokens(inner, t.tokens);
    return t;
  },
  renderer(t) {
    const title = t.kind[0].toUpperCase() + t.kind.slice(1);
    return `<div class="markdown-alert markdown-alert-${t.kind}"><p class="markdown-alert-title">${title}</p>${this.parser.parse(t.tokens)}</div>\n`;
  },
};
const ALERT_CSS = ["github-base.css", "github-colors-light.css"].map((f) => path.join(nm, "markdown-it-github-alerts/styles", f));
const RUN = `
(function () {
  var l = document.createElement("link"); l.rel = "stylesheet"; l.href = "/md-to-pdf-katex/node_modules/katex/dist/katex.min.css";
  document.head.appendChild(l);
  var defs = document.querySelectorAll("div.footnote-def");
  if (defs.length) {
    var sec = document.createElement("section"); sec.className = "footnotes"; sec.appendChild(document.createElement("hr"));
    defs.forEach(function (d) { sec.appendChild(d); });
    document.body.appendChild(sec);
  }
  document.querySelectorAll("pre > code.mermaid, pre > code.language-mermaid").forEach(function (c) {
    var p = document.createElement("pre"); p.className = "mermaid"; p.textContent = c.textContent;
    c.parentElement.replaceWith(p);
  });
  mermaid.initialize(${JSON.stringify(MERMAID_CONFIG)});
  window.__mermaidDone = mermaid.run({ querySelector: "pre.mermaid", suppressErrors: true });
})();`;
module.exports = {
  basedir: bench,
  pdf_options: { format: "A4", margin: "20mm", outline: true, tagged: true },
  page_media_type: "print",
  marked_extensions: [markedKatex({ throwOnError: false, nonStandard: true }), { extensions: [FOOTNOTE_REF, FOOTNOTE_DEF, ALERT] }],
  stylesheet: [path.join(bench, "configs/page.css"), path.join(bench, "configs/page-best.css"), ...ALERT_CSS],
  script: [
    { path: path.join(nm, "mermaid/dist/mermaid.min.js") },
    { content: RUN },
  ],
};
