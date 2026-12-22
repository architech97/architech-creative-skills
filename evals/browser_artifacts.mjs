import assert from 'node:assert/strict';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { mkdir } from 'node:fs/promises';
import { join } from 'node:path';
import { chromium } from 'playwright-core';

const root = fileURLToPath(new URL('../', import.meta.url));
const out = process.argv[2];
if (out) await mkdir(out, { recursive: true });
const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH, args: ['--no-sandbox'] });
const diagram = 'architech-explainer-diagrams/examples/editorial-diagram.html';
const deck = 'architech-presentations/examples/browser-deck.html';
const external = [];
async function open(page, target) {
  page.on('request', request => {
    if (/^https?:/.test(request.url())) external.push(request.url());
  });
  await page.goto(pathToFileURL(join(root, 'skills', target)).href);
  assert(await page.locator('body').evaluate(b => b.scrollWidth <= b.clientWidth));
}
try {
  for (const width of [320, 1440]) {
    const context = await browser.newContext({ viewport: { width, height: 900 }, offline: true, reducedMotion: 'reduce' });
    const page = await context.newPage();
    await open(page, diagram);
    assert.equal(await page.locator('ol li').count(), 4);
    await page.keyboard.press('Tab');
    await page.keyboard.press('Space');
    assert(await page.locator('details').evaluate(d => d.open));
    if (out) await page.screenshot({ path: join(out, 'diagram-'+width+'.png'), fullPage: true });
    await open(page, deck);
    assert.equal(await page.locator('.slide:visible').count(), 1);
    assert.equal(await page.locator('#prev').getAttribute('aria-disabled'), 'true');
    await page.locator('#next').focus();
    await page.keyboard.press('ArrowRight');
    assert.equal(await page.locator(':focus').textContent(), 'The next test is the north entry.');
    assert.equal(await page.locator('.slide:visible').count(), 1);
    assert.equal(await page.locator('#next').getAttribute('aria-disabled'), 'true');
    await page.locator('#prev').click();
    assert.equal(await page.locator('#count').textContent(), '1 / 2');
    if (out) await page.screenshot({ path: join(out, 'deck-'+width+'.png'), fullPage: true });
    await page.emulateMedia({ media: 'print' });
    assert.equal(await page.locator('.slide:visible').count(), 2);
    assert.equal(await page.locator('nav:visible').count(), 0);
    assert.equal(await page.locator('.slide').nth(1).evaluate(el => getComputedStyle(el).breakBefore), 'page');
    if (out && width === 1440) await page.pdf({path: join(out, 'deck.pdf'), landscape: true, format:'A4'});
    await context.close();
  }
  const noJS = await browser.newContext({ javaScriptEnabled:false, offline:true });
  const page = await noJS.newPage();
  await open(page, deck);
  assert.equal(await page.locator('.slide:visible').count(), 2);
  assert.equal(await page.locator('nav:visible').count(), 0);
  await open(page, diagram);
  assert.equal(await page.locator('ol li:visible').count(), 4);
  assert.match(await page.locator('ol').textContent(), /returns requested revisions/);
  assert.deepEqual(external, []);
  console.log('PASS: offline diagram / deck at 320px and 1440px, keyboard, no JS, print');
} finally { await browser.close(); }
