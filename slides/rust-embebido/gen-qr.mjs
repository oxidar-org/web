// Regenerates the deck's QR codes as local PNGs, each with the logo of the
// platform it points to in the centre, so the slides make no network calls.
// Run after changing any of the URLs below: `node gen-qr.mjs`
//
// The logo covers the middle of the code, so every QR uses error-correction
// level H (30% recoverable). Run `node verify-qr.mjs` afterwards: it decodes
// every PNG and must print each URL back.
import QRCode from 'qrcode';
import { chromium } from 'playwright-chromium';
import { readFileSync } from 'node:fs';
import { siDiscord, siTelegram, siGithub, siYoutube, siGooglecalendar } from 'simple-icons';

// Brand mark from simple-icons (CC0), drawn in the brand colour.
const icon = (si) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path fill="#${si.hex}" d="${si.path}"/></svg>`;
// simple-icons dropped LinkedIn at the company's request; draw the "in" mark.
const linkedin = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="24" height="24" rx="4" fill="#0A66C2"/><text x="12" y="17.6" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-weight="700" font-size="15" fill="#fff">in</text></svg>`;
const oxidar = `data:image/png;base64,${readFileSync('public/logo.png').toString('base64')}`;
// quiz.com's own touch icon (not in simple-icons), vendored in assets/.
const quizLogo = `data:image/png;base64,${readFileSync('assets/quiz-logo.png').toString('base64')}`;
// Velxio's own favicon (the emulator), vendored in assets/.
const velxioLogo = `data:image/svg+xml;base64,${readFileSync('assets/velxio-logo.svg').toString('base64')}`;
const svgUri = (svg) => `data:image/svg+xml;base64,${Buffer.from(svg).toString('base64')}`;

const targets = {
  oxidar:   ['https://oxidar.org', oxidar],
  evento:   ['https://oxidar.org/rust-embebido/', oxidar],
  github:   ['https://github.com/oxidar-org', svgUri(icon(siGithub))],
  telegram: ['https://t.me/+7PgAQVPclxIzOGQ0', svgUri(icon(siTelegram))],
  discord:  ['https://discord.gg/MQ4auD4gGq', svgUri(icon(siDiscord))],
  tandil:   ['https://www.youtube.com/watch?v=4HSapIeFD6o', svgUri(icon(siYoutube))],
  stream:   ['https://www.youtube.com/live/ch8O7Lcj8zQ', svgUri(icon(siYoutube))],
  linkedin: ['https://linkedin.com/company/oxidar-org', svgUri(linkedin)],
  calendar: ['https://calendar.google.com/calendar/embed?src=c_ac1102f85b1a406dd0a442876323f149a9c72aa29381a26e2af2c82cabc28661%40group.calendar.google.com&ctz=America%2FArgentina%2FBuenos_Aires', svgUri(icon(siGooglecalendar))],
  // INVAP's kit page: no platform logo vendored yet, so a plain code.
  kit:      ['https://invap.github.io/mini-lab/pages/conoce-tu-kit/', null],
  quiz:     ['https://quiz.com/2a3c2aab-e884-4b71-b4e2-1a26f4ffe71c/', quizLogo],
  emulador: ['https://velxio.dev/', velxioLogo],
};

const SIZE = 600;
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: SIZE, height: SIZE } });

for (const [name, [url, logo]] of Object.entries(targets)) {
  const qr = await QRCode.toString(url, {
    type: 'svg',
    errorCorrectionLevel: 'H',
    margin: 1,
    color: { dark: '#141414', light: '#f5f5f5' },
  });
  const badge = logo
    ? `<div class="badge"><img src="${logo}"/></div>`
    : '';
  await page.setContent(`<!doctype html><html><head><style>
    html, body { margin: 0; }
    .frame { position: relative; width: ${SIZE}px; height: ${SIZE}px; }
    .frame > svg { width: 100%; height: 100%; display: block; shape-rendering: crispEdges; }
    .badge { position: absolute; left: 50%; top: 50%; width: 22%; height: 22%;
             transform: translate(-50%, -50%); background: #f5f5f5; border-radius: 18%;
             display: flex; align-items: center; justify-content: center; }
    .badge img { width: 76%; height: 76%; object-fit: contain; }
  </style></head><body><div class="frame">${qr}${badge}</div></body></html>`);
  await page.locator('.frame').screenshot({ path: `public/qr/${name}.png` });
  console.log(`${name}.png  ${url}`);
}

await browser.close();
