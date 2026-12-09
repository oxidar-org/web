# CLAUDE.md — tandil-raytracing-slides

Slidev deck for the Oxidar talk **"De C++ a Rust: Reescribiendo un Ray Tracer"** — UNICEN Tandil, 10 de septiembre de 2026.

This deck is the **Oxidar frame only**: welcome, agenda, community intro, speaker handoff, quiz and closing. The technical talk itself is Gonzalo's own deck, projected from his machine after slide 7.

## Project Structure

```
tandil-raytracing/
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
Press Start 2P for the cover title, QR codes from `api.qrserver.com`, logos from GitHub org avatars.
All images are remote URLs; no local assets.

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
node verify-qr.mjs                   # must print the six expected URLs
```

## Slide Index

| # | Title | Layout | Notes |
|---|-------|--------|-------|
| 1 | Cover | `cover` | Oxidar logo, talk title, date, venue |
| 2 | Agenda | `default` | NcSteps, 17:00–19:00 |
| 3 | Oxidar | `full` | Feature grid + 3 QRs |
| 4 | Sumate a la comunidad | `full` | Calendar + Telegram QRs, talk-proposal callout |
| 5 | Gracias | `default` | UNICEN, José M. Massa, FLISOL |
| 6 | La Charla | `section` | Section divider |
| 7 | Quiénes presentan | `full` | José opens → hands off to Gonzalo. **Hand over the projector here.** |
| 8 | Break + Quiz | `section` | Section divider |
| 9 | Hora del Quiz! | `center` | QR to the live quiz.com game |
| 10 | Premios del Quiz | `default` | Three NcStatCards — Oxidar t-shirt for each of the top 3 |
| 11 | ¡Gracias! | `full` | 4 QRs: oxidar.org, GitHub, Telegram, LinkedIn |

## Open Placeholders

None — the quiz URL and prizes are final. To change any URL: edit `gen-qr.mjs`, re-run it, then
`npm run build` and `npm run export`.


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
- **QR codes** live in `public/qr/`, generated by `gen-qr.mjs`. To change one, edit the URL in that
  script's `targets` map, re-run it, then `npm run build`. Always set explicit `width`/`height` on the
  `<img>` to avoid squashed ratios.

## Visual Checks

`npm run dev` on port 3040, then `node shot.mjs <out-dir> <slide numbers...>` writes a PNG per slide.
It hides the dev server's `.autocomplete-list` overlay, which otherwise covers the right side of the
frame. Needs the browser binary: `npx playwright install chromium`.

## Event Reference

- Event page: https://oxidar.org/raytracing-rust/
- Streaming: https://www.youtube.com/live/LK7T9MsoluA
- Venue: Auditorio de la Biblioteca, Facultad de Ciencias Exactas, UNICEN, Tandil
- Hybrid (in-person + streaming), free, organized with José M. Massa / UNICEN as an ALE, tied to FLISOL.
