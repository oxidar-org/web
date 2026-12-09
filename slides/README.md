# Event slides

Slide decks that drive Oxidar events. Each folder is a self-contained [Slidev](https://sli.dev)
project. These folders sit outside `content/`, so Hugo does not build or publish them. A deck
reaches the site as a PDF export in `assets/slides/<slug>.pdf`, linked from the event's post.

| Deck | Event | Date |
|------|-------|------|
| [snakear](./snakear/) | Distributed Snake Challenge Hackathon | 2026-04-11 |
| [tandil-raytracing](./tandil-raytracing/) | De C++ a Rust: Reescribiendo un Ray Tracer — UNICEN Tandil | 2026-09-10 |
| [rust-embebido](./rust-embebido/) | Workshop de Rust Embebido — Bariloche, Santa Fe, Tucumán y online | 2026-12-12 |

## New decks

New event decks are copied from the most recent one. The steps and rules are in the
[`event-deck` skill](../.claude/skills/event-deck/SKILL.md).

## Running a deck

```bash
cd slides/<deck>
npm install
npm run dev
```

## License

The decks are under the [MIT License](./LICENSE) unless a deck says otherwise. They were moved here
from `oxidar-org/slides`, which kept them before December 2026.
