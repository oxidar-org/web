// Post-build: inline every remaining local asset into dist/index.html as a data
// URI, producing a single file that runs from file:// with no network at all.
// Run via `npm run bundle` (npm run build already chains into it).
import { readFileSync, writeFileSync, existsSync, readdirSync } from 'node:fs';

const html = 'dist/index.html';
let s = readFileSync(html, 'utf8');

// Every image under public/ is inlined; fonts are referenced relative to the CSS.
const mime = { png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', svg: 'image/svg+xml' };
const images = ['logo.png',
  ...['qr', 'images'].flatMap(dir =>
    readdirSync(`public/${dir}`, { recursive: true, withFileTypes: true })
      .filter(e => e.isFile())
      .map(e => `${e.parentPath.slice('public/'.length)}/${e.name}`))];
const assets = [
  ...images.map(f => [f, `public/${f}`, mime[f.split('.').pop()]]),
  ['./fonts/press-start-2p.woff2', 'public/fonts/press-start-2p.woff2', 'font/woff2'],
  ['./fonts/inter.woff2', 'public/fonts/inter.woff2', 'font/woff2'],
];

for (const [ref, file, mime] of assets) {
  if (!existsSync(file)) throw new Error(`missing asset: ${file}`);
  const uri = `data:${mime};base64,${readFileSync(file).toString('base64')}`;
  const before = s;
  s = s.split(ref).join(uri);
  if (s === before) console.log(`not referenced by any slide: ${ref}`);
}

// The favicon <link> points at the logo path, which the loop above has already
// turned into a data URI; nothing else should reach the network.
writeFileSync(html, s);

const leftover = [...s.matchAll(/https?:\/\/[^"'()\s]+/g)]
  .map(m => m[0])
  .filter(u => !u.startsWith('http://localhost'))
  .filter(u => !/^https?:\/\/(oxidar\.org|github\.com|t\.me|linkedin\.com|calendar\.google\.com|quiz\.com|discord\.com|youtube\.com|invap\.github\.io|www\.w3\.org)/.test(u));

console.log(`bundled ${assets.length} assets into ${html} (${(s.length / 1e6).toFixed(1)} MB)`);
if (leftover.length) {
  console.log('\nremaining external URLs (should be none that are fetched):');
  for (const u of [...new Set(leftover)]) console.log('  ' + u);
}
