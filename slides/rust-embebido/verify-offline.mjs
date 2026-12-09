// Opens the bundled deck from file:// with every network request aborted, and
// screenshots each slide. Proves the deck needs nothing but the HTML file.
import { chromium } from 'playwright-chromium';
import { resolve } from 'node:path';

const out = process.argv[2];
const b = await chromium.launch();
const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, offline: true });
const blocked = [];
await ctx.route('**/*', route => {
  const u = route.request().url();
  if (u.startsWith('file://') || u.startsWith('data:') || u.startsWith('blob:')) return route.continue();
  blocked.push(u);
  return route.abort();
});
const p = await ctx.newPage();
p.on('pageerror', e => console.log('PAGE ERROR:', e.message));
await p.goto('file://' + resolve('dist/index.html'));
await p.waitForTimeout(4000);
for (let n = 1; n <= 11; n++) {
  await p.screenshot({ path: `${out}/off${n}.png` });
  await p.keyboard.press('ArrowRight');
  await p.waitForTimeout(900);
}
console.log(blocked.length ? 'BLOCKED REQUESTS:\n' + [...new Set(blocked)].join('\n') : 'no network requests attempted');
await b.close();
