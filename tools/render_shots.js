const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const slug = process.argv[2] || 'rsa-not-broken';
const src = path.join(__dirname, `shots_${slug.replace(/-/g,'_')}.html`);
const outDir = path.join(__dirname, '..', slug, 'img');
fs.mkdirSync(outDir, { recursive: true });
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 2 });
  await page.setViewportSize({ width: 1060, height: 1200 });
  await page.goto('file://' + src, { waitUntil: 'load' });
  const shots = await page.$$('.shot');
  let i = 1;
  for (const el of shots) {
    await el.screenshot({ path: path.join(outDir, `step${i}.png`) });
    console.log('rendered step' + i);
    i++;
  }
  await browser.close();
})();
