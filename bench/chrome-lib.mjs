// Shared browser-print route: markdown-it HTML -> headless Chrome (Puppeteer) -> PDF.
// Used by chrome-print.mjs (one browser launch per run) and chrome-print-server.mjs (one browser kept open).
//   default:     markdown-it (CommonMark + GFM tables/strikethrough), no plugins.
//   best-effort: + markdown-it-texmath with KaTeX for $...$ / $$...$$, + Mermaid run in the page
//                (mermaid.run(), awaited) for ```mermaid fences, + markdown-it-github-alerts for > [!NOTE] callouts.
//                Run 3 (the audit of run 2 findings 2 and 5): + the table rules of configs/page-best.css
//                (thead as table-header-group, tr { break-inside: avoid }), Noto Sans Math last in the font list,
//                and every Mermaid font option its docs list (MERMAID_CONFIG) set to Noto Sans.
//                Run 4 (the audit of run 3 finding 2): page.pdf({ outline: true, tagged: true }), Puppeteer's
//                documented PDFOptions (puppeteer-core/lib/types.d.ts: `tagged` "Generate tagged (accessible) PDF",
//                default true; `outline` "Generate document outline", default false).
//   best-effort-static-fonts (run 4, finding 6): best-effort plus @font-face rules that point Noto Serif,
//                Noto Naskh Arabic, Noto Sans Devanagari and Noto Sans Arabic at the static instances in
//                bench/fonts-static (file URLs), so that Chrome does not use the installed variable files.
//   Run 6 (the audit of run 4 finding 6, header_footer scope gap): best-effort adds markdown-it-footnote
//                (footnotes for [^…]); and when the front matter asks for a running header (`page:` / `header:`),
//                Puppeteer's documented displayHeaderFooter with a header template (that text) and a footer template
//                (<span class="pageNumber">), the same route as md-to-pdf best-effort.
// Both: YAML front matter removed before parsing; page setup of METHOD.md
// (A4, 20 mm margins, 11 pt, body margin 0, the Noto set installed system-wide in /Library/Fonts:
// Noto Serif body, Noto Naskh Arabic, Noto Sans CJK SC, Noto Sans Devanagari, Noto Sans Mono for code;
// Mermaid labels in Noto Sans).
import { readFileSync, writeFileSync, unlinkSync } from "node:fs";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
import os from "node:os";
import path from "node:path";
import MarkdownIt from "markdown-it";
import alerts from "markdown-it-github-alerts";

const require = createRequire(import.meta.url);
const FONTS = `"Noto Serif", "Noto Naskh Arabic", "Noto Sans CJK SC", "Noto Sans Devanagari"`;
const CSS = `
@page { size: A4; margin: 20mm; }
body { margin: 0; font-family: ${FONTS}; font-size: 11pt; line-height: 1.4; }
code, pre { font-family: "Noto Sans Mono", "Noto Sans CJK SC", monospace; font-size: 9pt; }
pre { white-space: pre-wrap; }
table { border-collapse: collapse; } th, td { border: 1px solid #999; padding: 2px 4px; vertical-align: top; }
pre.mermaid { white-space: pre; font-family: inherit; }
`;
// Same rules as configs/page-best.css (run 3).
const BEST_CSS = `
body { font-family: ${FONTS}, "Noto Sans Math"; }
code, pre { font-family: "Noto Sans Mono", "Noto Sans CJK SC", "Noto Sans Math", monospace; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
.contains-task-list { list-style: none; padding-left: 1.2em; }
`;
// Mermaid's documented font options (mermaid.js.org, Configuration > Theming and the per-diagram config schema):
// the top-level fontFamily, themeVariables.fontFamily, themeCSS, and the diagram-specific font families.
const NOTO_SANS = '"Noto Sans", sans-serif';
// Static Noto instances (bench/fonts-static, official notofonts releases): @font-face family names shadow the
// installed variable fonts of the same name (CSS Fonts: a family defined by @font-face is not matched to system fonts).
export const STATIC_FACES = [
  ["Noto Serif", "NotoSerif", [[400, "normal", "Regular"], [700, "normal", "Bold"], [400, "italic", "Italic"], [700, "italic", "BoldItalic"]]],
  ["Noto Naskh Arabic", "NotoNaskhArabic", [[400, "normal", "Regular"], [700, "normal", "Bold"]]],
  ["Noto Sans Devanagari", "NotoSansDevanagari", [[400, "normal", "Regular"], [700, "normal", "Bold"]]],
  ["Noto Sans Arabic", "NotoSansArabic", [[400, "normal", "Regular"], [700, "normal", "Bold"]]],
];
export function staticFontCss(urlOf) {
  return STATIC_FACES.flatMap(([fam, file, faces]) => faces.map(([w, st, sfx]) =>
    `@font-face { font-family: "${fam}"; src: url("${urlOf(`${file}-${sfx}.ttf`)}") format("truetype"); font-weight: ${w}; font-style: ${st}; }`)).join("\n");
}
const STATIC_DIR = path.join(path.dirname(new URL(import.meta.url).pathname), "fonts-static");

export const MERMAID_CONFIG = {
  startOnLoad: false, securityLevel: "loose", fontFamily: NOTO_SANS,
  themeVariables: { fontFamily: NOTO_SANS },
  themeCSS: `* { font-family: ${NOTO_SANS} !important; }`,
  sequence: { actorFontFamily: NOTO_SANS, noteFontFamily: NOTO_SANS, messageFontFamily: NOTO_SANS },
  c4: { personFontFamily: NOTO_SANS, boundaryFontFamily: NOTO_SANS, messageFontFamily: NOTO_SANS },
};

// The running-header text a document asks for in its front matter (`page:` / `  header: …`), or "".
export function headerOf(markdown) {
  const fm = markdown.match(/^---\n[\s\S]*?\n---\n/);
  const m = fm && fm[0].match(/^  header: (.+)$/m);
  return m ? m[1] : "";
}

// Run 7: the document title a document gives in its front matter (`title: …`, Pandoc's documented
// metadata key), or "". Best-effort writes it into the HTML <title>, which Chrome takes as the PDF title, as a user's
// own HTML template would.
export function titleOf(markdown) {
  const fm = markdown.match(/^---\n[\s\S]*?\n---\n/);
  const m = fm && fm[0].match(/^title: (.+)$/m);
  return m ? m[1].trim().replace(/^"(.*)"$/, "$1").replace(/\\"/g, '"') : "";
}

export function buildHtml(markdown, best, staticFonts = false) {
  const { head, body } = buildParts(markdown, best, staticFonts);
  return shell(head, body);
}

const shell = (head, body) => `<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><style>${CSS}</style>${head}</head><body>${body}</body></html>`;

// The <head> (styles, scripts) and the rendered <body> of one document, apart, so that a warm page can keep the head.
export function buildParts(markdown, best, staticFonts = false) {
  const src = markdown.replace(/^---\n[\s\S]*?\n---\n/, "");
  const md = new MarkdownIt({ html: true, linkify: true });
  let head = staticFonts ? `<style>${staticFontCss((f) => pathToFileURL(path.join(STATIC_DIR, f)).href)}</style>` : "";
  if (best) {
    const title = titleOf(markdown);
    if (title) head += `<title>${MarkdownIt().utils.escapeHtml(title)}</title>`;
    head += `<style>${BEST_CSS}</style>`;
    const katex = require("katex");
    md.use(require("markdown-it-texmath"), { engine: katex, delimiters: "dollars" });
    head += `<link rel="stylesheet" href="${pathToFileURL(require.resolve("katex/dist/katex.min.css")).href}">`;
    md.use(alerts);
    md.use(require("markdown-it-footnote"));
    // Run 7 (the audit of run 6): GitHub task lists drawn as check boxes, not as literal "[ ]".
    md.use(require("markdown-it-task-lists"), { enabled: false });
    const alertsDir = path.join(path.dirname(require.resolve("markdown-it-github-alerts")), "..", "styles");
    for (const f of ["github-base.css", "github-colors-light.css"]) head += `<link rel="stylesheet" href="${pathToFileURL(path.join(alertsDir, f)).href}">`;
    const fence = md.renderer.rules.fence;
    md.renderer.rules.fence = (tokens, i, opts, env, self) => {
      const t = tokens[i];
      if (t.info.trim() === "mermaid") return `<pre class="mermaid">${md.utils.escapeHtml(t.content)}</pre>\n`;
      return fence(tokens, i, opts, env, self);
    };
    const mermaidJs = pathToFileURL(path.join(path.dirname(require.resolve("mermaid/package.json")), "dist/mermaid.min.js")).href;
    // initialize() right after the script, as Mermaid's docs show: without it, Mermaid's own start-on-load render
    // raced the later initialize() and drew the first diagram with its default theme fonts (found in the run 3).
    head += `<script src="${mermaidJs}"></script><script>mermaid.initialize(${JSON.stringify(MERMAID_CONFIG)});</script>`;
  }
  return { head, body: md.render(src) };
}

// Prints one document in a new tab of an open browser; returns the PDF bytes (and writes them when outPath is set).
// Run 4: best-effort sets Puppeteer's documented outline and tagged options; default keeps Puppeteer's defaults.
const HF_STYLE = "font: 9pt 'Noto Sans'; width: 100%; text-align: center";
export const pdfOptions = (best, hf = "") => ({
  preferCSSPageSize: true, printBackground: true, ...(best ? { outline: true, tagged: true } : {}),
  ...(best && hf ? { displayHeaderFooter: true, headerTemplate: `<div style="${HF_STYLE}">${MarkdownIt().utils.escapeHtml(hf)}</div>`,
                     footerTemplate: `<div style="${HF_STYLE}"><span class="pageNumber"></span></div>` } : {}),
});

export async function printPdf(browser, markdown, best, outPath, staticFonts = false) {
  const tmp = path.join(os.tmpdir(), `md-chrome-${process.pid}-${Date.now()}-${Math.random().toString(36).slice(2)}.html`);
  writeFileSync(tmp, buildHtml(markdown, best, staticFonts));
  const page = await browser.newPage();
  try {
    await page.goto(pathToFileURL(tmp).href, { waitUntil: "load" });
    if (best) {
      await page.evaluate(async (cfg) => {
        // eslint-disable-next-line no-undef
        mermaid.initialize(cfg);
        // eslint-disable-next-line no-undef
        await mermaid.run({ querySelector: "pre.mermaid", suppressErrors: true });
      }, MERMAID_CONFIG);
    }
    await page.evaluate(() => document.fonts.ready);
    const pdf = await page.pdf({ path: outPath, ...pdfOptions(best, headerOf(markdown)) });
    return pdf;
  } finally {
    await page.close();
    unlinkSync(tmp);
  }
}

// Warm page (run 3, finding 7): one tab is opened once with the head of a best-effort document (styles, KaTeX
// CSS, mermaid.min.js loaded and initialised); each request only swaps the <body> content, runs Mermaid on the new
// fences and prints. Same HTML, CSS and plugins as printPdf; what is not reloaded per request: the tab, the styles,
// the Mermaid script and its initialisation.
export async function openWarmPage(browser, best) {
  const { head } = buildParts("", best);
  const tmp = path.join(os.tmpdir(), `md-chrome-warm-${process.pid}.html`);
  writeFileSync(tmp, shell(head, ""));
  const page = await browser.newPage();
  await page.goto(pathToFileURL(tmp).href, { waitUntil: "load" });
  unlinkSync(tmp);
  if (best) {
    // eslint-disable-next-line no-undef
    await page.evaluate((cfg) => mermaid.initialize(cfg), MERMAID_CONFIG);
  }
  return page;
}

export async function printWarmPage(page, markdown, best) {
  const { body } = buildParts(markdown, best);
  await page.evaluate(async (html, best, title) => {
    if (title) document.title = title;
    document.body.innerHTML = html;
    // eslint-disable-next-line no-undef
    if (best) await mermaid.run({ querySelector: "pre.mermaid", suppressErrors: true });
    await document.fonts.ready;
  }, body, best, best ? titleOf(markdown) : "");
  return page.pdf(pdfOptions(best, headerOf(markdown)));
}

export const LAUNCH = { headless: true, args: ["--allow-file-access-from-files"] };
export const readMd = (p) => readFileSync(p, "utf8");
