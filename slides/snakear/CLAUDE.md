# CLAUDE.md — snakear-slides

This is the Slidev presentation deck for the **Oxidar Distributed Snake Challenge** hackathon.

## Project Structure

```
snakear-slides/
  slides.md       — Full presentation (edit this)
  package.json    — Slidev dependencies
  CLAUDE.md       — This file
```

## Running Locally

```bash
npm install
npm run dev      # Dev server at http://localhost:3030
npm run build    # Build to dist/
npm run export   # Export to PDF
```

## Tech Stack

- **Slidev** with the `neocarbon` dark theme
- **Brand accent**: `#CE422B` (Rust copper), set via `--nc-accent` CSS variable
- **Pixel font**: Press Start 2P (Google Fonts) — used on title and energizer slides only
- **QR codes**: Generated via `api.qrserver.com` — all remote URLs, no local assets
- **Logos**: GitHub org avatars (`https://github.com/{org}.png`)

## Slide Index

| # | Title | Layout | Notes |
|---|-------|--------|-------|
| 1 | Cover | `cover` | Oxidar logo, date, both cities |
| 2 | Oxidar | `default` | Feature grid + 3 QR codes |
| 3 | Sponsors | `default` | TxPipe + IOG logos |
| 4 | Rust Foundation | `full` | Logo + QR + RustConf callout |
| 5 | Agenda | `default` | NcSteps with times |
| 6 | El Desafío | `section` | Section divider |
| 7 | Concepto | `full` | Feature grid + callout |
| 8 | Reglas del Juego | `default` | 6-card grid |
| 9 | Protocolo | `default` | Tables + badges |
| 10 | State Message | `code` | JSON payload |
| 11 | Arquitectura | `full` | CSS diagram (no Mermaid) |
| 12 | Cómo Empezar | `default` | NcSteps |
| 13 | Código Ejemplo | `code` | Rust client snippet |
| 14 | ¿Preguntas? | `center` | NcTypewriter |
| 15 | Break + Quiz | `section` | Section divider |
| 16 | Hora del Quiz! | `center` | QR to quiz.com |
| 17 | Premios del Quiz | `default` | 1st/2nd place |
| 18 | ¡A Hackear! | `spotlight` | Energizer, server URL |
| 19 | Leaderboard | `default` | Placeholder for live results |
| 20 | Premios | `default` | NcStatCard 1ro/2do/3ro |
| 21 | ¡Gracias! | `full` | 3 large QR codes |

## Common Changes

### Update the server URL
Search for `snakes.oxidar.org` and replace all occurrences.

### Update event date or locations
Edit slide 1 (cover) — the `**11 de abril de 2026**` line and the cities line below it.

### Update agenda times
Edit slide 5 — the `NcSteps` titles contain the times.

### Add/remove sponsors
Edit slide 3 — add/remove `nc-card` blocks with logo `<img>` and name `<p>`.

### Update quiz QR
Edit slide 16 — replace the `data=https://quiz.com` value in the QR URL with the actual quiz link.

### Leaderboard slide (slide 19)
This is intentionally left as a placeholder. Fill it in live during the event or add a screenshot before the closing section.

### Prize amounts
Edit slides 17 and 20 — currently blank (`🥇 **1er lugar**`), add prize descriptions as needed.

## Design Notes

- **Do not use Mermaid** for diagrams — it renders poorly in this theme. Use HTML/CSS with `nc-card` and flex layouts instead (see slide 11 for the pattern).
- **Vertical distribution**: For slides that feel top-heavy, switch to `layout: full` and wrap content in `<div style="display: flex; flex-direction: column; justify-content: space-evenly; height: 100%; padding: 2.5rem;">`.
- **Images must be remote URLs** — no local file paths work in the Slidev MCP renderer.
- **QR code API**: `https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=URL&color=f0f0f0&bgcolor=141414` — always set explicit `width` and `height` on the `<img>` tag to avoid squashed ratios.

## NeoCarbon Theme Components Used

- `NcFeatureGrid` — icon/title/description cards in a grid
- `NcSteps` — numbered vertical steps with done/active states
- `NcCallout` — alert boxes (types: accent, info, success, warning, danger)
- `NcBadge` — inline pill badges
- `NcStatCard` — KPI card with value, label, icon
- `NcTypewriter` — animated typewriter text

Full component reference: https://github.com/slidevjs/slidev-theme-neocarbon
