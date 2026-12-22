#!/usr/bin/env node
// Browser print route as a service: one Chrome stays open across runs, so the timing leaves out the browser launch.
// Same HTML, CSS and plugins as chrome-print.mjs (chrome-lib.mjs).
// Usage: node chrome-print-server.mjs <default|best-effort> <port> [warm-page|concurrent]
//   POST http://127.0.0.1:<port>/render with the Markdown as the body -> application/pdf. Listens on 127.0.0.1 only.
//   Without warm-page ("warm browser, fresh page"): each request opens a new tab, loads the whole HTML document from a
//   temporary file (with best-effort: KaTeX CSS and mermaid.min.js are loaded and Mermaid initialised again), prints
//   and closes the tab. Reused across requests: the browser process only.
//   With warm-page ("warm browser, warm page", run 3): one tab is opened at start with the styles and the Mermaid
//   script loaded and initialised; each request swaps the body content, runs Mermaid on the new fences and prints.
//   Reused: the browser process, the tab, the styles, the Mermaid script. Requests are served one at a time.
//   With concurrent (run 8, load test only): as without warm-page, but requests are not queued; each opens its own
//   tab at once, so 4 or 8 requests at a time measure Chrome, not this server's queue. Warm-page has one tab and
//   stays serial; the load table labels it so. The timed sequential batches never pass this flag.
import http from "node:http";
import puppeteer from "puppeteer";
import { printPdf, openWarmPage, printWarmPage, LAUNCH } from "./chrome-lib.mjs";

const [config, port, mode] = process.argv.slice(2);
if (!["default", "best-effort"].includes(config) || !port || (mode && !["warm-page", "concurrent"].includes(mode))) {
  console.error("usage: chrome-print-server.mjs <default|best-effort> <port> [warm-page|concurrent]");
  process.exit(2);
}
const best = config === "best-effort";
const browser = await puppeteer.launch(LAUNCH);
const warm = mode === "warm-page" ? await openWarmPage(browser, best) : null;
let queue = Promise.resolve();
const server = http.createServer((req, res) => {
  if (req.method !== "POST" || req.url !== "/render") { res.writeHead(404).end(); return; }
  const chunks = [];
  req.on("data", (c) => chunks.push(c));
  req.on("end", () => {
    const job = async () => {
      try {
        const md = Buffer.concat(chunks).toString("utf8");
        const pdf = warm ? await printWarmPage(warm, md, best) : await printPdf(browser, md, best);
        res.writeHead(200, { "Content-Type": "application/pdf", "Content-Length": pdf.length }).end(pdf);
      } catch (e) {
        res.writeHead(500).end(String(e));
      }
    };
    if (mode === "concurrent") job(); else queue = queue.then(job);
  });
});
server.listen(Number(port), "127.0.0.1", () => console.log(`ready ${port}`));
const stop = async () => { server.close(); await browser.close(); process.exit(0); };
process.on("SIGTERM", stop);
process.on("SIGINT", stop);
