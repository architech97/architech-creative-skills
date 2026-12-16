#!/usr/bin/env node
// Design QA linter: loads a page (or an HTML slide) in a headless browser at phone and desktop
// widths, takes screenshots, and checks contrast, touch targets, type scale, overflow and common
// generic "AI look" tells. Prints a pass/fail report and exits 1 on any failure.
//
//   npm i -D playwright && npx playwright install chromium
//   node design_qa.mjs https://localhost:4321/ [--out qa] [--viewports 375x812,1280x800] [--json]
//   node design_qa.mjs page.html --chrome /usr/bin/google-chrome     (use an installed Chrome)
//
// Failures: text contrast under WCAG AA, targets under 24x24 CSS px, horizontal page overflow,
// placeholder text. Warnings: targets under 44x44, body text under 16 px on phones, more than
// 8 font sizes, lines over 90 characters, and the generic-look tells listed in TELLS below.
import { mkdirSync, writeFileSync, existsSync } from "node:fs";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const argv = process.argv.slice(2);
const opt = (k, d) => { const i = argv.indexOf("--" + k); return i >= 0 ? argv[i + 1] : d; };
const target = argv.find((a, i) => !a.startsWith("--") && !(i > 0 && argv[i - 1].startsWith("--")));
if (!target) { console.error("usage: node design_qa.mjs URL|file.html [--out qa] [--viewports 375x812,1280x800] [--chrome PATH] [--json]"); process.exit(2); }
const url = /^https?:|^file:/.test(target) ? target : pathToFileURL(resolve(target)).href;
const out = opt("out", "qa");
const viewports = opt("viewports", "375x812,1280x800").split(",").map((v) => v.split("x").map(Number));
const asJson = argv.includes("--json");

let chromium;
try { ({ chromium } = await import("playwright")); }
catch { try { ({ chromium } = await import("playwright-core")); } catch { console.error("Install playwright first: npm i -D playwright && npx playwright install chromium"); process.exit(2); } }
const chrome = opt("chrome", process.env.CHROME_PATH);
const browser = await chromium.launch(chrome && existsSync(chrome) ? { executablePath: chrome } : {});

// Runs inside the page. Kept self-contained because it is serialised into the browser.
function audit(mobile) {
  const TELLS = [/unlock the (full )?power/i, /elevate your/i, /seamless(ly)?/i, /revolutioni[sz]e/i, /supercharge/i,
    /game[- ]chang/i, /cutting[- ]edge/i, /in today's (fast[- ]paced|digital)/i, /delve/i, /harness the/i, /next[- ]level/i];
  const parse = (c) => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
  const lum = ({ r, g, b }) => { const f = (v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const visible = (el) => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.visibility !== "hidden" && s.display !== "none" && Number(s.opacity) > 0.05; };
  const label = (el) => (el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") + (el.className && typeof el.className === "string" ? "." + el.className.trim().split(/\s+/).slice(0, 2).join(".") : "")).slice(0, 60);
  const bgOf = (el) => {
    let blend = null;
    for (let n = el; n; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.backgroundImage && s.backgroundImage !== "none") return { image: true };
      const c = parse(s.backgroundColor);
      if (c && c.a > 0) { if (c.a >= 0.99) return blend ? mix(blend, c) : c; blend = blend ? mix(blend, c) : c; }
    }
    const white = { r: 255, g: 255, b: 255, a: 1 };
    return blend ? mix(blend, white) : white;
  };
  function mix(top, under) { const a = top.a; return { r: top.r * a + under.r * (1 - a), g: top.g * a + under.g * (1 - a), b: top.b * a + under.b * (1 - a), a: 1 }; }

  const fails = [], warns = [];
  const doc = document.documentElement;
  if (doc.scrollWidth > window.innerWidth + 1) fails.push("page scrolls sideways: content is " + doc.scrollWidth + " px wide in a " + window.innerWidth + " px viewport");

  const texts = [...document.querySelectorAll("body *")].filter((el) => [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim().length > 1) && visible(el));
  const sizes = new Set();
  let checked = 0, centred = 0, blocks = 0;
  for (const el of texts) {
    const s = getComputedStyle(el);
    const size = parseFloat(s.fontSize), weight = Number(s.fontWeight) || 400;
    sizes.add(Math.round(size));
    const fg = parse(s.color), bg = bgOf(el);
    if (fg && !bg.image) {
      const r = ratio(mix(fg, bg), bg);
      const large = size >= 24 || (size >= 18.66 && weight >= 700);
      const need = large ? 3 : 4.5;
      checked++;
      if (r < need) fails.push("contrast " + r.toFixed(2) + ":1 under " + need + ":1 on " + label(el) + ' "' + el.textContent.trim().slice(0, 40) + '"');
    }
    const own = [...el.childNodes].filter((n) => n.nodeType === 3).map((n) => n.textContent).join(" ").trim();
    if (["P", "LI", "DD", "BLOCKQUOTE"].includes(el.tagName) && own.length > 40) {
      blocks++;
      if (s.textAlign === "center") centred++;
      if (mobile && size < 16) warns.push("body text " + size + " px on a phone (aim for 16+): " + label(el));
      const chars = el.getBoundingClientRect().width / (size * 0.5);
      if (chars > 90) warns.push("line length about " + Math.round(chars) + " characters (aim for 45-80): " + label(el));
    }
    if (/lorem ipsum|\[(placeholder|todo)\]|TODO:/i.test(own)) fails.push("placeholder text in " + label(el));
    if (/^H[1-3]$/.test(el.tagName) && /\p{Extended_Pictographic}/u.test(own)) warns.push("emoji in a heading (generic look): " + label(el));
  }
  if (sizes.size > 8) warns.push(sizes.size + " different font sizes (" + [...sizes].sort((a, b) => a - b).join(", ") + "); use a type scale of 5-7 steps");
  if (blocks >= 4 && centred / blocks > 0.6) warns.push("most paragraphs are centred (" + centred + " of " + blocks + "); centre only short lines");

  const targets = [...document.querySelectorAll("a, button, input, select, textarea, [role=button], [role=link], [tabindex]")].filter(visible);
  for (const el of targets) {
    const r = el.getBoundingClientRect();
    const inline = el.tagName === "A" && el.closest("p, li") && getComputedStyle(el).display === "inline";
    if (inline) continue;
    const m = Math.min(r.width, r.height);
    if (m < 24) fails.push("target " + Math.round(r.width) + "x" + Math.round(r.height) + " under 24x24: " + label(el));
    else if (m < 44) warns.push("target " + Math.round(r.width) + "x" + Math.round(r.height) + " under 44x44: " + label(el));
  }

  const all = [...document.querySelectorAll("body *")].filter(visible);
  let purple = 0, softCards = 0;
  for (const el of all) {
    const s = getComputedStyle(el);
    if (/gradient/.test(s.backgroundImage)) {
      const cols = [...s.backgroundImage.matchAll(/rgba?\(([^)]+)\)/g)].map((m) => m[1].split(/[ ,/]+/).map(Number));
      if (cols.some(([r, g, b]) => b > 150 && r > 80 && r < 200 && g < 120)) purple++;
    }
    if (parseFloat(s.borderRadius) >= 16 && s.boxShadow !== "none" && el.getBoundingClientRect().width < window.innerWidth * 0.6) softCards++;
  }
  if (purple) warns.push(purple + " purple or indigo gradient(s): the default generic look; use the brand palette");
  if (softCards >= 6) warns.push(softCards + " rounded shadowed cards: vary the layout instead of a wall of identical cards");
  const body = document.body.innerText;
  const hits = TELLS.filter((re) => re.test(body)).map((re) => body.match(re)[0]);
  if (hits.length) warns.push("generic phrasing: " + [...new Set(hits)].map((h) => '"' + h + '"').join(", "));
  const fams = new Set(all.map((el) => getComputedStyle(el).fontFamily.split(",")[0].replace(/["']/g, "").trim()));
  if (fams.size > 3) warns.push(fams.size + " font families (" + [...fams].join(", ") + "); two is usually enough");
  return { fails, warns, stats: { textElements: texts.length, contrastChecked: checked, targets: targets.length, fontSizes: sizes.size } };
}

const report = { url, viewports: [] };
mkdirSync(out, { recursive: true });
for (const [w, h] of viewports) {
  const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  await page.goto(url, { waitUntil: "networkidle" });
  await page.waitForTimeout(300);
  const shot = out + "/qa-" + w + "x" + h + ".png";
  await page.screenshot({ path: shot, fullPage: true });
  const r = await page.evaluate(audit, w < 600);
  report.viewports.push({ viewport: w + "x" + h, screenshot: shot, ...r });
  await page.close();
}
await browser.close();
const fails = report.viewports.reduce((n, v) => n + v.fails.length, 0);
report.pass = fails === 0;
writeFileSync(out + "/qa-report.json", JSON.stringify(report, null, 1));
if (asJson) console.log(JSON.stringify(report, null, 1));
else {
  for (const v of report.viewports) {
    console.log("== " + v.viewport + " (" + v.stats.contrastChecked + " text checks, " + v.stats.targets + " targets) -> " + v.screenshot);
    for (const f of v.fails) console.log("FAIL " + f);
    for (const x of v.warns) console.log("warn " + x);
  }
  console.log(report.pass ? "PASS (warnings are judgement calls; review them)" : "FAIL: " + fails + " failure(s)");
}
process.exit(report.pass ? 0 : 1);
