#!/usr/bin/env node
// Browser print route, one Chrome launch per run (as a user runs a CLI): see chrome-lib.mjs for the configs.
// Usage: node chrome-print.mjs <default|best-effort|best-effort-static-fonts> <in.md> <out.pdf>
import puppeteer from "puppeteer";
import { printPdf, LAUNCH, readMd } from "./chrome-lib.mjs";

const [config, input, output] = process.argv.slice(2);
if (!["default", "best-effort", "best-effort-static-fonts"].includes(config) || !input || !output) {
  console.error("usage: chrome-print.mjs <default|best-effort|best-effort-static-fonts> <in.md> <out.pdf>");
  process.exit(2);
}
const browser = await puppeteer.launch(LAUNCH);
try {
  await printPdf(browser, readMd(input), config !== "default", output, config === "best-effort-static-fonts");
} finally {
  await browser.close();
}
