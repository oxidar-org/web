# CLAUDE.md — rust-embebido-slides

Slidev deck that drives the **Workshop de Rust Embebido** — sábado 12 de diciembre de 2026, in three
sedes at once (Bariloche, Santa Fe, Tucumán) plus online.

It is the session frame: welcome, agenda, sedes, thanks, the intro to the learning block, the kit,
online instructions, quiz and closing. Built from `../tandil-raytracing`.

## Project Structure

```
rust-embebido/
  slides.md          — Full presentation (edit this)
  style.css          — Global brand tokens + self-hosted @font-face rules
  vite.config.ts     — Single-file bundling
  gen-qr.mjs         — Regenerates public/qr/*.png from the URLs it lists
  bundle.mjs         — Post-build: inlines local assets as data URIs
  verify-offline.mjs — Opens the bundle from file:// with network cut, screenshots it
  verify-qr.mjs      — Decodes the QR PNGs and prints their targets
  shot.mjs           — Screenshots a running dev server, for visual checks
  public/            — logo, fonts, QR codes (all vendored, nothing remote)
  package.json       — Slidev dependencies
  CLAUDE.md          — This file
```

## Running Locally

```bash
npm install
npm run dev      # Dev server at http://localhost:3030
npm run build    # Build + bundle to a single self-contained dist/index.html
npm run export   # Export to slides-export.pdf
```

## Tech Stack

Slidev + `neocarbon`, running in its **native dark mode**, brand accent `#CE422B` via `--nc-accent`,
Press Start 2P for the cover title. Logo, fonts and QR codes are all vendored in `public/`.

Unlike `../snakear`, this deck does **not** try to force the theme into light mode. That override sets
`--nc-text` to a dark value but cannot repaint the layouts' own dark backgrounds, so it renders dark
text on a dark background. Keep the deck dark and use the theme's text variables.

## Offline: No Network, Ever

The venue's wifi is not to be trusted, so the deck must run with the network unplugged. Everything is
vendored in `public/`: the Oxidar logo, both fonts (Inter and Press Start 2P), and every QR code.
Nothing is fetched from GitHub avatars, Google Fonts or a QR API — **do not reintroduce a remote URL.**

Three things keep it that way, and all three matter:

- `fonts: provider: none` in the headmatter, or Slidev injects a Google Fonts `<link>`.
- `routerMode: hash`, or the SPA reads the `file://` path as a route and shows its own 404 page.
- `bundle.mjs`, which runs after `slidev build` and inlines `public/` as data URIs. Vite copies the
  public dir verbatim and never inlines it, so without this step the HTML still needs those files
  sitting beside it.

`npm run build` produces one ~1 MB `dist/index.html` that can be copied anywhere and opened directly.

**Verify after any change to assets, fonts or routing:**

```bash
npm run build
node verify-offline.mjs /tmp/shots   # must print "no network requests attempted"
node verify-qr.mjs                   # must print the eleven expected URLs
```

## Slide Index

| # | Title | Layout | Notes |
|---|-------|--------|-------|
| 1 | Cover | `cover` | Title, date, the three sedes + online |
| 2 | Agenda | `default` | NcSteps, 11:00–18:00 |
| 3 | Oxidar | `full` | Feature grid + 4 QRs: oxidar.org, GitHub, Telegram, Discord |
| 4 | Venimos de Tandil | `full` | Bridge from the Tandil ray tracing talk (medical devices) to today; photo + YouTube QR |
| 5 | Tres sedes, un mismo día | `full` | Bariloche, Santa Fe, Tucumán, Online |
| 6 | Preguntas durante el evento | `full` | All questions go to the Oxidar Discord channel; big Discord QR |
| 7 | Gracias | `default` | INVAP/Fundación INVAP, UNRN, UTN, UNL, UNT (five cards, compact padding), each with its logo on a `.logo-pill` (UNT on `.on-dark`: its logo is white only, from unt.edu.ar) |
| 8 | Sesión de aprendizaje | `section` | Section divider |
| 9 | Rust sin sistema operativo | `full` | Intro to the learning block; whoever teaches takes over after this |
| 10 | Manos a la obra | `section` | Section divider |
| 11 | El kit: Mini Lab | `full` | Components + "Conocé tu kit" QR |
| 12 | ¿Lo seguís online? | `full` | Stream + emulator (pending) + Discord QRs |
| 13 | Quiz | `section` | Section divider |
| 14 | Hora del Quiz! | `center` | QR to the live quiz.com game |
| 15 | Premios del Quiz | `default` | Three NcStatCards |
| 16 | Sumate a la comunidad | `full` | Calendar + Telegram QRs, talk-proposal callout |
| 17 | ¡Gracias! | `full` | 5 QRs: oxidar.org, GitHub, Telegram, Discord, LinkedIn |

## Open Placeholders

- **Emulator** (slide 12): dashed `.qr-pending` box.
  Add each URL to `gen-qr.mjs`, re-run it, and swap the box for an `<img src="/qr/<name>.png">`.
- **Agenda times** (slide 2) are a draft inside the published 11:00–18:00 window.
- **Prizes** (slide 15) copied from Tandil (Oxidar t-shirts); confirm per sede.
- **Kit QR** has no logo: there is no INVAP logo vendored.
- **Santa Fe building** is still "a confirmar" in the event post.

To change any URL: edit `gen-qr.mjs`, re-run it, then `npm run build` and `npm run export`.

## Design Notes

- **Never hardcode `rgba(0,0,0,...)` for text.** Use `var(--nc-text)`, `var(--nc-text-muted)` or
  `var(--nc-text-dim)` — the theme is dark, so black text is invisible.
- **A `<style>` block inside `slides.md` is scoped to its own slide.** Anything deck-wide (brand
  tokens, `@font-face`/`@import`, utility classes) belongs in `style.css`, which Slidev auto-loads.
  A `@import` must be the first statement in the file or Vite drops it.
- **The theme sets heading fonts with `!important`**, so an inline `font-family` on a heading span is
  ignored. Use the `.pixel-font` class defined in `style.css`.
- **No Mermaid** — renders poorly in this theme. Use HTML/CSS with `nc-card` and flex layouts.
- **Vertical distribution**: top-heavy slides use `layout: full` wrapped in
  `<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">`.
- **`.autocomplete-list` is hidden** in `style.css` — that is Slidev's "go to slide" widget, which
  otherwise floats over the top-right corner of every slide during the talk.
- **QR codes** live in `public/qr/`, generated by `gen-qr.mjs`. **Every QR carries the logo of the
  platform it points to** in the centre (Oxidar logo for oxidar.org links; brand marks from the
  `simple-icons` package, with LinkedIn's "in" drawn by hand since simple-icons dropped it). The logo
  needs error-correction level H, and `gen-qr.mjs` renders through Playwright. To change one, edit its
  `targets` entry, re-run `node gen-qr.mjs`, then `node verify-qr.mjs` (every code must decode), then
  `npm run build`. Always set explicit `width`/`height` on the `<img>` to avoid squashed ratios.
- **`bundle.mjs` inlines everything** in `public/qr/` and `public/images/`, so a new image needs no
  change there.

## Visual Checks

`npm run dev` on port 3040, then `node shot.mjs <out-dir> <slide numbers...>` writes a PNG per slide.
It hides the dev server's `.autocomplete-list` overlay, which otherwise covers the right side of the
frame. Needs the browser binary: `npx playwright install chromium`.

## Event Reference

- Event page: https://oxidar.org/rust-embebido/
- Quiz: https://quiz.com/2a3c2aab-e884-4b71-b4e2-1a26f4ffe71c/
- Stream: https://www.youtube.com/live/ch8O7Lcj8zQ (Oxidar channel, @oxidarorg)
- Kit: https://invap.github.io/mini-lab/pages/conoce-tu-kit/
- Sedes: UNRN Sede Ingeniería, Anasagasti 1463, Bariloche (with INVAP and UTN) · UNL, Santa Fe ·
  UNT Facultad de Medicina, Lamadrid 875, Tucumán
- 11:00–18:00, free, registration per sede on Luma. Online: YouTube + self-guided emulator.
