/* Standing QA for accessibility: axe-core WCAG 2.1 A/AA over every route, in both themes.
 *
 * Run:  node tools/axe_check.mjs [--url <target>] [--routes a,b,c] [--themes light,dark] [--json out.json]
 *
 * With no --url it audits the built file from file://, which is the offline artifact readers
 * actually download. Pass --url to audit the hosted copy instead:
 *
 *   node tools/axe_check.mjs
 *   node tools/axe_check.mjs --url https://yazarmyint.github.io/compliance-atlas/compliance-atlas.html
 *
 * Setup (once):  cd tools && npm install
 *
 * This harness was rebuilt from scratch twice (AUDIT-FINDINGS 21.1, 22) before being committed
 * here. It drives the Chrome already installed on the machine via puppeteer-core rather than
 * downloading a browser, so `npm install` stays small; set CHROME_PATH if yours is somewhere
 * unusual. Exit code is 0 only when every route/theme combination reports zero violation nodes.
 *
 * Automated checks cover roughly a third of WCAG success criteria. A clean run here is a floor,
 * not a certification, and does not substitute for a pass with a real screen reader.
 */
import puppeteer from "puppeteer-core";
import { existsSync, readFileSync, writeFileSync } from "fs";
import { createRequire } from "module";
import { dirname, resolve } from "path";
import { fileURLToPath, pathToFileURL } from "url";

const require = createRequire(import.meta.url);
const ROOT = dirname(dirname(fileURLToPath(import.meta.url)));
const axeSource = readFileSync(require.resolve("axe-core/axe.min.js"), "utf8");

// One route per view type the router in build/template.html can render, plus the two newest
// industry lenses. Note there is no #/industries route: the industries index is the landing page.
// The row-listing views (#/framework/..., #/product/.../solution/..., #/cell/..., #/search/...)
// are where nearly all violation nodes have historically lived, because that is where the row
// disclosures and the coverage chips are, so each is represented. iso-27001-2022 is the largest
// framework at 57 rows, which makes it the heaviest single page in the atlas.
const ALL_ROUTES = [
  "#/",                                              // landing + industries index
  "#/about",
  "#/glossary",                                      // PR-011 reader glossary (static prose + <dl>)
  "#/frameworks",
  "#/framework/iso-27001-2022",                      // framework rows (largest, 57)
  "#/products",
  "#/product/purview",
  "#/product/purview/solution/Data%20Loss%20Prevention",
  "#/matrix",
  "#/matrix/purview",
  "#/cell/purview/iso-27001-2022/Data%20Loss%20Prevention",
  "#/search/retention",
  "#/search/AI",                                     // C-01: a short term, matched as a whole word, with the note it shows
  "#/industry/legal",
  "#/industry/insurance",
  "#/row/iso-a-5-10",                                 // PR-004 row deep link, valid id (single-row view)
  "#/row/iso-a-5-34",                                 // PR-031: a row with a Related-products block, rendered open, so the point-of-use note is audited in both themes
  "#/row/dpr-k57-mdc",                                // 3.6.0: a Section K row naming the Agent 365 and Foundry reference-only products
  "#/framework/sspa-dpr",                            // 3.6.0: the framework that gained the AI Systems section
  "#/framework/iso-42001",                           // 3.7.0: the ISO/IEC 42001 framework, three boundary rows included
  "#/row/42001-a-4-2-entra",                         // 3.7.0: an e3-partial Entra row with an Agent 365 reference
  "#/framework/nist-ai-rmf",                         // 3.8.0: the NIST AI RMF framework, four boundary rows included
  "#/row/airmf-mg-2-4-entra",                        // 3.8.0: an addon-band Entra row with an Agent 365 reference
  "#/lens/ai",                                       // 3.9.0 E-02: the AI lens, 55 rows from six frameworks, CSV button
  "#/framework/iso-42001?cov=Partial%20Support",     // 3.9.0 C-03: the coverage filter read from the URL
  "#/row/no-such-row",                               // PR-004 row deep link, invalid id (not-found state)
];

const WCAG_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"];

// Known findings that are measured and reported on every run but do not fail the gate. An entry
// here is a debt with a named fix, never a way to make a rule go quiet: the rule still runs, its
// node count is printed on every route, and the total is printed at the end. Remove the entry in
// the same commit that fixes the finding. (REVIEW-2026-11 D-05, owner decision 2026-11-26.)
// Entry shape: "rule-id": { since: "YYYY-MM-DD", why: "...", fix: "..." }.
// Empty since 3.5.0: label-content-name-mismatch on the cards was fixed (AUDIT-FINDINGS 39).
const KNOWN_FINDINGS = {};

const CHROME_CANDIDATES = [
  process.env.CHROME_PATH,
  "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
  "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  "/usr/bin/google-chrome",
  "/usr/bin/chromium",
].filter(Boolean);

function arg(name, fallback) {
  const i = process.argv.indexOf(`--${name}`);
  return i !== -1 && process.argv[i + 1] ? process.argv[i + 1] : fallback;
}

const chrome = CHROME_CANDIDATES.find(existsSync);
if (!chrome) {
  console.error(`No Chrome found. Tried:\n  ${CHROME_CANDIDATES.join("\n  ")}\nSet CHROME_PATH.`);
  process.exit(2);
}

const target = arg("url") || pathToFileURL(resolve(ROOT, "compliance-atlas.html")).href;
const routes = arg("routes", ALL_ROUTES.join(",")).split(",");
const themes = arg("themes", "light,dark").split(",");
const jsonOut = arg("json");

console.log(`target: ${target}`);
console.log(`chrome: ${chrome}`);
console.log(`${routes.length} routes x ${themes.length} themes = ${routes.length * themes.length} combinations\n`);

const browser = await puppeteer.launch({
  executablePath: chrome,
  headless: "new",
  args: ["--allow-file-access-from-files"],
});

const report = [];
let total = 0;
let knownTotal = 0;

for (const theme of themes) {
  for (const route of routes) {
    const page = await browser.newPage();
    await page.setViewport({ width: 1280, height: 900 });
    // The theme goes in the query string and the route in the hash, then the hash is set again
    // after load: a hash present in the initial URL does not always fire the router's
    // hashchange, and setting it explicitly makes the navigation deterministic.
    await page.goto(`${target}?theme=${theme}${route}`, { waitUntil: "load", timeout: 60000 });
    await page.evaluate(r => { location.hash = r; }, route);
    await new Promise(r => setTimeout(r, 350));

    const gotTheme = await page.evaluate(() => document.documentElement.dataset.theme);
    const h1 = await page.evaluate(() => document.querySelector("#app h1")?.textContent?.trim() || "(none)");

    await page.evaluate(axeSource);
    const res = await page.evaluate(async tags =>
      await axe.run(document, { runOnly: { type: "tag", values: tags } }), WCAG_TAGS);

    const gating = res.violations.filter(v => !KNOWN_FINDINGS[v.id]);
    const known = res.violations.filter(v => KNOWN_FINDINGS[v.id]);
    const nodes = gating.reduce((n, v) => n + v.nodes.length, 0);
    const knownNodes = known.reduce((n, v) => n + v.nodes.length, 0);
    total += nodes;
    knownTotal += knownNodes;
    report.push({ theme, route, appliedTheme: gotTheme, h1, nodes, knownNodes,
      violations: res.violations.map(v => ({ id: v.id, impact: v.impact, help: v.help, nodes: v.nodes.length,
                                               known: Boolean(KNOWN_FINDINGS[v.id]) })) });

    console.log(`${nodes ? "FAIL" : "ok  "} ${theme.padEnd(5)} ${route.padEnd(22)} theme=${gotTheme} h1="${h1.slice(0, 42)}" violations=${nodes}`
                + (knownNodes ? ` known=${knownNodes}` : ""));
    for (const v of gating) {
      console.log(`      [${v.impact}] ${v.id}: ${v.help} (${v.nodes.length})`);
      for (const n of v.nodes.slice(0, 3)) console.log(`         ${n.html.slice(0, 150)}`);
    }
    // A theme that did not apply means the audit ran against the wrong palette, so the
    // contrast results are meaningless rather than passing. Treat it as a failure.
    if (gotTheme !== theme) {
      console.log(`      ATTENTION: requested theme ${theme} but document reports ${gotTheme}`);
      total += 1;
    }
    await page.close();
  }
}

await browser.close();
if (jsonOut) {
  writeFileSync(jsonOut, JSON.stringify({ target, generated: new Date().toISOString(), total, knownTotal, report }, null, 2));
  console.log(`\nWrote ${jsonOut}`);
}
console.log(`\nTOTAL VIOLATION NODES: ${total}`);
for (const [id, k] of Object.entries(KNOWN_FINDINGS)) {
  console.log(`KNOWN, NOT GATING (since ${k.since}): ${id}, ${knownTotal} node(s) across all runs.`);
  console.log(`  Why: ${k.why}`);
  console.log(`  Fix: ${k.fix}`);
}
process.exit(total ? 1 : 0);
