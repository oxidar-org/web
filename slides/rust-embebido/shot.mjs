import { chromium } from 'playwright-chromium';
const out = process.argv[2];
const slides = process.argv.slice(3);
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
for (const n of slides) {
  await p.goto(`http://localhost:3040/#/${n}`, { waitUntil: 'networkidle' });
  await p.addStyleTag({ content: '.autocomplete-list, .slidev-nav-controls { display: none !important; }' });
  await p.waitForTimeout(2500);
  await p.screenshot({ path: `${out}/slide${n}.png` });
}
await b.close();
