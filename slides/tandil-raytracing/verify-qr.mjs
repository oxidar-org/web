// Decodes the generated QR PNGs and prints what each actually points at.
import jsQR from 'jsqr';
import { PNG } from 'pngjs';
import { readFileSync, readdirSync } from 'node:fs';

for (const f of readdirSync('public/qr').sort()) {
  const png = PNG.sync.read(readFileSync(`public/qr/${f}`));
  const res = jsQR(new Uint8ClampedArray(png.data), png.width, png.height);
  console.log(`${f.padEnd(14)} ${res ? res.data : 'DECODE FAILED'}`);
}
