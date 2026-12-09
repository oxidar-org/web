---
name: event-deck
description: Use when an Oxidar event (meetup, charla, workshop, hackathon) needs the slide deck that drives the session — welcome, agenda, partners, questions channel, quiz and closing QRs — or when an existing deck needs a new link, QR, partner logo or slide.
---

# Event Deck

## Overview

Every Oxidar event is run from one Slidev deck in its own folder under `slides/`.
The deck is the **session frame**, not the technical content: it welcomes
people, says how the day works, thanks the partners, hands over to whoever
teaches, runs the quiz and closes with the community QRs. Speakers bring their
own decks for the talk itself.

A new deck is **copied from the most recent one** (today: `slides/rust-embebido/`),
never started from scratch. That copy carries the theme, the offline tooling
and every fix made so far. Older decks (`snakear/`, `tandil-raytracing/`) have
known bugs, so don't copy from them.

The deck must run with **the network unplugged**. Venue wifi is not to be
trusted, so every font, logo, photo and QR is vendored in `public/`, and
`npm run build` produces one self-contained `dist/index.html`.

## When to Use

- A new event needs its deck
- A deck needs a new or changed link, QR, partner logo, photo or slide
- **Not** for the talk content itself, and **not** for flyers (that is the
  `event-flyer` skill)

## Quick Reference

```bash
cd slides
rsync -a --exclude node_modules --exclude dist --exclude .slidev \
  --exclude slides-export.pdf rust-embebido/ <slug>/
cd <slug>
sed -i '' 's/rust-embebido-slides/<slug>-slides/' package.json
npm install
$EDITOR gen-qr.mjs slides.md CLAUDE.md
node gen-qr.mjs && node verify-qr.mjs       # every QR must decode to its URL
npx slidev slides.md --port 3040            # show it locally first
node shot.mjs <out-dir> 1 2 3 ...           # screenshot slides and look at them
npm run build && node verify-offline.mjs <out-dir>   # "no network requests attempted"
```

Then remove the previous event's leftovers: its photos in `public/images/`,
logos in `public/images/logos/` and QRs in `public/qr/` that the new event
does not use. Rewrite the deck's `CLAUDE.md` (slide index, open placeholders,
event reference) and add a row to the table in `slides/README.md`.

## The Shape

Keep this order. Drop a slide only when the event has nothing for it.

| # | Slide | Layout | What goes in it |
|---|-------|--------|-----------------|
| 1 | Cover | `cover` | Logo, title in `.pixel-font`, date, venue(s) |
| 2 | Agenda | `default` | `NcSteps` with times, the first one `done: true` |
| 3 | Oxidar | `full` | Feature grid + QRs: oxidar.org, GitHub, Telegram, Discord |
| 4 | Venimos de … | `full` | Bridge from the **previous event**: photo, two cards (then → today), QR to its recording |
| 5 | Venue(s) | `full` | One card per sede, plus "Online" when streamed |
| 6 | Preguntas durante el evento | `full` | All questions go to the Discord channel; large Discord QR |
| 7 | Gracias | `default` | One card per partner, each with its logo in a `.logo-pill` |
| 8+ | Content block(s) | `section` + `full` | A section divider, then one intro slide per block; the speaker takes over after it |
| … | ¿Lo seguís online? | `full` | Stream, emulator or materials, and Discord QRs. Only for hybrid events |
| … | Quiz | `section` → `center` → `default` | Divider, quiz QR, prizes as `NcStatCard`s |
| … | Sumate a la comunidad | `full` | Calendar + Telegram QRs, talk-proposal callout |
| last | ¡Gracias! | `full` | QRs: oxidar.org, GitHub, Telegram, Discord, LinkedIn; `admin@oxidar.org` |

## Where the Facts Come From

Look each one up before writing a "pendiente" placeholder. A TODO in the repo
does not mean the link doesn't exist yet.

| Fact | Source |
|------|--------|
| Title, date, times, venues, kit, partners | The event post in `content/posts/<date>-<slug>/` (run `git pull` first) |
| Stream URL | The Oxidar YouTube channel `@oxidarorg`: the scheduled live shows as "upcoming" before it is linked anywhere |
| Previous event recording | The same channel; its photos are in `static/images/posts/<slug>-recap/` |
| Partner logos | `scripts/flyer/assets/partner-*.png` first, then the partner's own site |
| Quiz URL | Ask the user: it is created per event |
| Calendar events | The Oxidar Google Calendar, one event per venue |

When a link is added to the deck, check that the event post (ES and EN) and
the calendar events carry it too. After the event, export the deck to PDF
(`npm run export`), put it in `assets/slides/<slug>.pdf` and link it from the
recap post, as the Tandil recap does.

## Rules

- **Every QR carries the logo of its platform**, centred: Oxidar logo for
  oxidar.org links, brand marks from `simple-icons` for the rest, a vendored
  PNG in `assets/` when simple-icons lacks it (quiz.com, LinkedIn is drawn by
  hand). Add the target to `gen-qr.mjs`: it renders at error-correction level
  H so the code still scans with the logo. Never drop a plain QR into
  `public/qr/` by hand.
- **Run `node verify-qr.mjs` after every QR change.** It decodes each PNG and
  prints the URL; a QR that does not decode is worse than none.
- **Nothing remote, ever.** No Google Fonts, no QR API, no avatar or logo
  URLs in `slides.md`. The headmatter's `fonts: provider: none` and
  `routerMode: hash` stay; `bundle.mjs` inlines everything under `public/qr/`
  and `public/images/`.
- **Partner logos sit on a `.logo-pill`.** Most logos are dark artwork, so the
  plate is light; add `.on-dark` for a white-only logo (UNT's is one).
- **Questions go to Discord** during the event; Telegram stays as the general
  community channel. Link Discord with an invite (`discord.gg/<code>`), not a
  `discord.com/channels/...` link, which only works for existing members.
  The site's invite lives in `hugo.toml` (`DiscordInvite`, code only: the
  theme adds the `https://discord.gg/` prefix); check it is still valid
  (`curl https://discord.com/api/v10/invites/<code>`) before reusing it.
- **Dark theme only.** Use `var(--nc-text)`, `--nc-text-muted`,
  `--nc-text-dim` for text; never black. Deck-wide CSS goes in `style.css`,
  because a `<style>` in `slides.md` is scoped to one slide.
- **Show it locally before calling it done**: run the dev server, screenshot
  every slide you touched with `shot.mjs`, and look at each one for overflow.

## Common Mistakes

| Mistake | What happens |
|---------|--------------|
| Copying from `tandil-raytracing/` | `shot.mjs` goes to `/<n>` instead of `/#/<n>` and screenshots slide 1 every time; `bundle.mjs` has a fixed asset list that fails the build on any new or removed file |
| Leaving a placeholder without checking YouTube or the post | The user has to go and find a link that already existed |
| A QR without a platform logo | Doesn't match the rest of the deck |
| Four partner cards with the default padding | The last card runs off the bottom of the slide; use `padding: 0.9rem 2rem` and a `0.7rem` gap |
| A white logo on the light plate | The logo is invisible; use `.logo-pill.on-dark` |
| Changing a URL in `slides.md` only | The QR still points to the old target; QRs come from `gen-qr.mjs` |
