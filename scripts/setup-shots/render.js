// Render the illustrated setup steps to docs/images/setup/*.png (2x device scale).
//   node scripts/setup-shots/render.js            # every scene, then the overview
//   node scripts/setup-shots/render.js step-4-paste-repo-sync
// Needs Playwright (npm i playwright). Set CHROME=<path to a Chromium binary> to use a
// specific browser; otherwise Playwright's own Chromium is used.
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..', '..');
const OUT = path.join(ROOT, 'docs', 'images', 'setup');
const PAGE = 'file://' + path.join(__dirname, 'shots.html');

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 2 });
  await page.goto(PAGE);
  let names = process.argv.slice(2);
  if (!names.length) names = (await page.evaluate(() => window.SCENE_NAMES)).concat(['setup-overview', 'setup-overview-chatgpt']);
  for (const name of names) {
    await page.goto(PAGE + '?s=' + name);
    await page.waitForSelector('body[data-ready="1"]');
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(150);
    const file = path.join(OUT, name + '.png');
    await page.locator('#frame').screenshot({ path: file });
    console.log(path.relative(ROOT, file), Math.round(fs.statSync(file).size / 1024) + ' KB');
  }
  await browser.close();
})();
