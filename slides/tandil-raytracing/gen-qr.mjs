// Regenerates the deck's QR codes as local PNGs, so the slides make no network
// calls. Run after changing any of the URLs below: `node gen-qr.mjs`
import QRCode from 'qrcode';

const targets = {
  oxidar:   'https://oxidar.org',
  github:   'https://github.com/oxidar-org',
  telegram: 'https://t.me/+7PgAQVPclxIzOGQ0',
  linkedin: 'https://linkedin.com/company/oxidar-org',
  calendar: 'https://calendar.google.com/calendar/embed?src=c_ac1102f85b1a406dd0a442876323f149a9c72aa29381a26e2af2c82cabc28661%40group.calendar.google.com&ctz=America%2FArgentina%2FBuenos_Aires',
  quiz:     'https://quiz.com/241f0440-205e-425b-8966-738bebab364d/',
};

for (const [name, url] of Object.entries(targets)) {
  await QRCode.toFile(`public/qr/${name}.png`, url, {
    width: 600,
    margin: 1,
    color: { dark: '#141414', light: '#f5f5f5' },
  });
  console.log(`${name}.png  ${url}`);
}
