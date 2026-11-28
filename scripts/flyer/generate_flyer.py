#!/usr/bin/env python3
"""Generate an Oxidar.org event flyer in the house style.

Reads a JSON description of the event and renders a 1728x1728 square poster -
the 1:1 aspect Luma uses for event covers, so the same image serves the post
and the registration page. House style as on the earlier portrait flyers
(raytracing, DebConf 26, criptografia-webapps): paper-white canvas, Rust
orange accents, rounded cards, QR to registration.

    python scripts/flyer/generate_flyer.py events/my-event.json

Everything is drawn at 2x and downsampled, so shapes and icons stay smooth.
See .claude/skills/event-flyer/SKILL.md for the authoring guide.
"""

from __future__ import annotations

import argparse
import io
import json
import sys
import urllib.request
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
    import segno
except ImportError:  # pragma: no cover - guidance beats a traceback
    sys.exit('Missing deps. Run: pip install -r scripts/flyer/requirements.txt')

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
FONT_DIR = HERE / '.fonts'

# --- canvas -----------------------------------------------------------------
SS = 2                      # supersampling factor
W, H = 1728, 1728            # square: matches Luma event covers
M = 104                     # page margin
CW = W - 2 * M

# --- palette (sampled from the existing flyers; do not eyeball these) -------
PAPER = (254, 254, 254)
INK = (38, 38, 38)
INK2 = (61, 62, 61)
MUTED = (126, 128, 126)
LIGHT = (172, 174, 172)
ORANGE = (243, 114, 51)
LINE = (227, 227, 224)
TINT = (253, 239, 231)
WHITE = (255, 255, 255)
TELEGRAM_BLUE = (41, 169, 234)

# --- type -------------------------------------------------------------------
# Inter Tight 800 matches the display face used on the existing flyers.
GOOGLE_FONTS = {
    'display': ('Inter+Tight', 800),
    'display7': ('Inter+Tight', 700),
    'bold': ('Inter', 700),
    'semi': ('Inter', 600),
    'body': ('Inter', 400),
}

# --- vertical rhythm --------------------------------------------------------
STRIPE_H = 34
CREDIT_H = 118
FOOT_H = 236
CONTACT_LINE_H = 56         # one-line contacts strip, used when there are two QRs
DIVIDER_Y = 500
COL_GAP = 30                # between talk cards, which sit side by side
INFO_TEXT_X = 116           # info cell: text offset from the cell's left edge

# Tried in order; the first that fits the page wins. The first entry is the
# reference density - do not reorder it.
DENSITIES = [
    {'pad': 36, 'tile': 72, 'title': 46, 'lead': 54, 'speaker': 32, 'topic': 28,
     'strong': 38, 'weak': 31, 'gap': 40},
    {'pad': 32, 'tile': 66, 'title': 43, 'lead': 50, 'speaker': 31, 'topic': 27,
     'strong': 36, 'weak': 30, 'gap': 34},
    {'pad': 28, 'tile': 60, 'title': 40, 'lead': 47, 'speaker': 30, 'topic': 26,
     'strong': 34, 'weak': 29, 'gap': 30},
    {'pad': 26, 'tile': 56, 'title': 37, 'lead': 44, 'speaker': 29, 'topic': 25,
     'strong': 33, 'weak': 28, 'gap': 26},
]


def fetch_fonts() -> dict[str, Path]:
    """Download the Inter / Inter Tight weights once into scripts/flyer/.fonts."""
    FONT_DIR.mkdir(exist_ok=True)
    paths = {}
    for key, (family, weight) in GOOGLE_FONTS.items():
        dest = FONT_DIR / f'{family.replace("+", "")}-{weight}.ttf'
        if not dest.exists():
            css_url = (f'https://fonts.googleapis.com/css2?family={family}'
                       f':wght@{weight}&display=swap')
            req = urllib.request.Request(css_url, headers={'User-Agent': 'Mozilla/5.0'})
            css = urllib.request.urlopen(req).read().decode()
            start = css.index('https://fonts.gstatic.com')
            url = css[start:css.index('.ttf', start) + 4]
            dest.write_bytes(urllib.request.urlopen(url).read())
            print(f'  fetched {dest.name}')
        paths[key] = dest
    return paths


class Flyer:
    def __init__(self, cfg: dict, base: Path):
        self.cfg = cfg
        self.base = base
        self.fonts = fetch_fonts()
        self._cache: dict = {}
        self.qr_checks: list = []   # (box, url) per QR drawn, for read-back
        self.img = Image.new('RGB', (W * SS, H * SS), PAPER)
        self.dr = ImageDraw.Draw(self.img)

    # --- primitives ---------------------------------------------------------
    def font(self, name: str, size: int):
        key = (name, size)
        if key not in self._cache:
            self._cache[key] = ImageFont.truetype(str(self.fonts[name]), size * SS)
        return self._cache[key]

    def sc(self, box):
        return [v * SS for v in box]

    def rrect(self, box, r, fill=None, outline=None, width=1):
        self.dr.rounded_rectangle(self.sc(box), radius=r * SS, fill=fill,
                                  outline=outline, width=width * SS)

    def ellipse(self, box, fill=None, outline=None, width=1):
        self.dr.ellipse(self.sc(box), fill=fill, outline=outline, width=width * SS)

    def line(self, pts, fill, width=1):
        self.dr.line([v * SS for v in pts], fill=fill, width=width * SS, joint='curve')

    def text(self, xy, s, fnt, fill, anchor='la'):
        self.dr.text((xy[0] * SS, xy[1] * SS), s, font=fnt, fill=fill, anchor=anchor)

    def measure(self, s, fnt):
        return self.dr.textlength(s, font=fnt) / SS

    def tracked(self, xy, s, fnt, fill, track, anchor='l'):
        """Letterspaced text; PIL has no tracking, so glyphs are placed by hand."""
        total = sum(self.measure(c, fnt) + track for c in s) - track
        x = xy[0] - total / 2 if anchor == 'm' else xy[0]
        for ch in s:
            self.text((x, xy[1]), ch, fnt, fill)
            x += self.measure(ch, fnt) + track
        return total

    def fit(self, name, s, max_size, max_width):
        size = max_size
        while size > 8 and self.measure(s, self.font(name, size)) > max_width:
            size -= 1
        return self.font(name, size)

    def wrap(self, s, fnt, max_width):
        lines, cur = [], ''
        for word in s.split():
            trial = f'{cur} {word}'.strip()
            if self.measure(trial, fnt) <= max_width or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines

    def wrap_balanced(self, s, fnt, max_width):
        """Same line count, but as even as possible - avoids orphan words."""
        lines = self.wrap(s, fnt, max_width)
        if len(lines) < 2:
            return lines
        best, w = lines, max_width
        while w > 120:
            w -= 8
            cand = self.wrap(s, fnt, w)
            if len(cand) > len(lines):
                break
            best = cand
        return best

    def paste(self, im, box_w, xy, anchor='lt'):
        w = int(box_w * SS)
        h = int(im.size[1] * w / im.size[0])
        im = im.resize((w, h), Image.LANCZOS)
        x, y = int(xy[0] * SS), int(xy[1] * SS)
        if anchor[0] == 'm':
            x -= w // 2
        elif anchor[0] == 'r':
            x -= w
        if anchor[1] == 'm':
            y -= h // 2
        elif anchor[1] == 'b':
            y -= h
        self.img.paste(im, (x, y), im)
        return h / SS

    # --- icons --------------------------------------------------------------
    def icon(self, name, cx, cy, s, col=ORANGE):
        getattr(self, f'_icon_{name}')(cx, cy, s, col)

    def _icon_key(self, cx, cy, s, col):
        r, w = s * 0.26, max(1, int(s * 0.11))
        self.ellipse([cx - s * 0.46, cy - r, cx - s * 0.46 + 2 * r, cy + r],
                     outline=col, width=w)
        self.line([cx - s * 0.46 + r + w, cy, cx + s * 0.5, cy], col, w)
        self.line([cx + s * 0.5, cy, cx + s * 0.5, cy + s * 0.26], col, w)
        self.line([cx + s * 0.18, cy, cx + s * 0.18, cy + s * 0.22], col, w)

    def _icon_nodes(self, cx, cy, s, col):
        w = max(1, int(s * 0.09))
        bw, bh = s * 0.30, s * 0.20
        lx = cx - s * 0.46
        self.rrect([lx, cy - bh, lx + bw, cy + bh], s * 0.05, outline=col, width=w)
        for dy in (-s * 0.32, 0, s * 0.32):
            rx, ry = cx + s * 0.16, cy + dy
            self.rrect([rx, ry - bh * 0.62, rx + bw, ry + bh * 0.62], s * 0.05,
                       outline=col, width=w)
            self.line([lx + bw, cy, rx - s * 0.06, ry], col, w)

    def _icon_calendar(self, cx, cy, s, col):
        w = max(1, int(s * 0.09))
        self.rrect([cx - s * 0.4, cy - s * 0.34, cx + s * 0.4, cy + s * 0.42],
                   s * 0.10, outline=col, width=w)
        self.line([cx - s * 0.4, cy - s * 0.10, cx + s * 0.4, cy - s * 0.10], col, w)
        for dx in (-s * 0.20, s * 0.20):
            self.line([cx + dx, cy - s * 0.48, cx + dx, cy - s * 0.26], col, w)

    def _icon_clock(self, cx, cy, s, col):
        w, r = max(1, int(s * 0.09)), s * 0.40
        self.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=w)
        self.line([cx, cy - s * 0.22, cx, cy], col, w)
        self.line([cx, cy, cx + s * 0.20, cy + s * 0.10], col, w)

    def _icon_pin(self, cx, cy, s, col):
        w, r = max(1, int(s * 0.09)), s * 0.31
        top = cy - s * 0.12
        self.dr.arc(self.sc([cx - r, top - r, cx + r, top + r]), 145, 395,
                    fill=col, width=w * SS)
        self.line([cx - r * 0.82, top + r * 0.56, cx, cy + s * 0.46], col, w)
        self.line([cx + r * 0.82, top + r * 0.56, cx, cy + s * 0.46], col, w)
        self.ellipse([cx - r * 0.34, top - r * 0.34, cx + r * 0.34, top + r * 0.34],
                     outline=col, width=w)

    def _icon_screen(self, cx, cy, s, col):
        w = max(1, int(s * 0.09))
        self.rrect([cx - s * 0.44, cy - s * 0.36, cx + s * 0.44, cy + s * 0.18],
                   s * 0.08, outline=col, width=w)
        self.line([cx, cy + s * 0.18, cx, cy + s * 0.36], col, w)
        self.line([cx - s * 0.24, cy + s * 0.38, cx + s * 0.24, cy + s * 0.38], col, w)

    def _icon_chip(self, cx, cy, s, col):
        w, b = max(1, int(s * 0.09)), s * 0.27
        self.rrect([cx - b, cy - b, cx + b, cy + b], s * 0.06, outline=col, width=w)
        self.rrect([cx - b * 0.42, cy - b * 0.42, cx + b * 0.42, cy + b * 0.42],
                   s * 0.03, fill=col)
        for t in (-0.5, 0, 0.5):
            p = t * b
            self.line([cx + p, cy - b, cx + p, cy - s * 0.46], col, w)
            self.line([cx + p, cy + b, cx + p, cy + s * 0.46], col, w)
            self.line([cx - b, cy + p, cx - s * 0.46, cy + p], col, w)
            self.line([cx + b, cy + p, cx + s * 0.46, cy + p], col, w)

    def _icon_globe(self, cx, cy, s, col):
        w, r = max(1, int(s * 0.085)), s * 0.40
        self.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=w)
        self.ellipse([cx - r * 0.46, cy - r, cx + r * 0.46, cy + r], outline=col, width=w)
        self.line([cx - r, cy, cx + r, cy], col, w)

    def _icon_mail(self, cx, cy, s, col):
        w = max(1, int(s * 0.085))
        self.rrect([cx - s * 0.42, cy - s * 0.30, cx + s * 0.42, cy + s * 0.30],
                   s * 0.07, outline=col, width=w)
        self.line([cx - s * 0.36, cy - s * 0.22, cx, cy + s * 0.06], col, w)
        self.line([cx + s * 0.36, cy - s * 0.22, cx, cy + s * 0.06], col, w)

    def _icon_telegram(self, cx, cy, s, col):
        """Telegram's own mark in brand colour, as on the other Oxidar flyers."""
        plane = [(54, 118), (182, 70), (152, 174), (112, 146), (96, 168), (96, 134)]
        fold = [(96, 134), (182, 70), (112, 146)]
        r, f = s / 2, s / 240.0
        self.ellipse([cx - r, cy - r, cx + r, cy + r], fill=TELEGRAM_BLUE)

        def pts(poly):
            return [v for px, py in poly
                    for v in ((cx + (px - 120) * f) * SS, (cy + (py - 120) * f) * SS)]

        self.dr.polygon(pts(plane), fill=WHITE)
        self.dr.polygon(pts(fold), fill=(206, 227, 241))

    # --- sections -----------------------------------------------------------
    def asset(self, rel: str) -> Image.Image:
        for root in (self.base, REPO, HERE):
            p = (root / rel)
            if p.exists():
                return Image.open(p)
        raise FileNotFoundError(f'asset not found: {rel}')

    def draw_header(self):
        for row in range(4):
            for col in range(5):
                x, y = M + col * 26, 84 + row * 26
                t = (row + col) / 7.0
                fade = tuple(int(c + (p - c) * t * 0.72) for c, p in zip(ORANGE, PAPER))
                self.ellipse([x, y, x + 13, y + 13], fill=fade)
        self.paste(self.asset('scripts/flyer/assets/rust-mark.png'), 96, (W - M, 80),
                   anchor='rt')
        self.paste(self.asset('assets/images/logo-text.png'), 400, (W / 2, 84),
                   anchor='mt')

        self.tracked((W / 2, 226), self.cfg['eyebrow'], self.font('bold', 32),
                     ORANGE, 12, anchor='m')
        title = self.cfg['title']
        self.text((W / 2, 274), title, self.fit('display', title, 108, CW), INK,
                  anchor='ma')
        sub = self.cfg.get('subtitle')
        if sub:
            self.text((W / 2, 396), sub, self.fit('display7', sub, 62, CW), ORANGE,
                      anchor='ma')

        mark = 40
        self.line([M, DIVIDER_Y, W / 2 - mark - 26, DIVIDER_Y], LINE, 2)
        self.line([W / 2 + mark + 26, DIVIDER_Y, W - M, DIVIDER_Y], LINE, 2)
        self.paste(self.asset('scripts/flyer/assets/rust-mark.png'), mark,
                   (W / 2 - mark / 2 - 1, DIVIDER_Y), anchor='lm')

    @staticmethod
    def _topic(s):
        # topics were written to trail the speaker ("· foo"); on their own line
        # under it, the leading dot is noise
        return s.lstrip('·• ').strip()

    def layout(self):
        """Anchor the stack from the bottom edge so cards can't silently overflow.

        Talks sit side by side as columns; the info rows share one card as
        cells. Steps down through DENSITIES until the content fits; raises
        rather than letting a card run under the header or the footer.
        """
        talks = self.cfg['talks']
        info = self.cfg['info']
        best = None
        for d in DENSITIES:
            self.d = d
            n = len(talks)
            self.col_w = (CW - COL_GAP * (n - 1)) / n
            text_w = self.col_w - 2 * d['pad']
            f_title = self.font('display7', d['title'])
            f_topic = self.font('body', d['topic'])
            self.wrapped = [self.wrap_balanced(t['title'], f_title, text_w) for t in talks]
            self.topics = [self.wrap(self._topic(t.get('topic', '')), f_topic, text_w)
                           for t in talks]
            self.card_h = max(
                d['pad'] * 2 + d['tile'] + 24 + len(ls) * d['lead'] + 14
                + d['speaker'] * 1.35 + len(tp) * d['topic'] * 1.35
                for ls, tp in zip(self.wrapped, self.topics))

            self.cell_w = CW / len(info)
            f_weak = self.font('body', d['weak'])
            self.weak = [self.wrap(r.get('weak', ''), f_weak, self.cell_w - INFO_TEXT_X - 40)
                         for r in info]
            self.info_h = 2 * 30 + d['strong'] * 1.3 + max(
                len(w) for w in self.weak) * d['weak'] * 1.35

            self.credit_top = H - STRIPE_H - 30 - CREDIT_H
            strip = CONTACT_LINE_H + d['gap'] // 2 if 'qrs' in self.cfg else 0
            self.foot_top = self.credit_top - d['gap'] - strip - FOOT_H
            self.info_top = self.foot_top - d['gap'] - self.info_h
            self.cards_top = self.info_top - d['gap'] - self.card_h
            best = self.cards_top
            if self.cards_top > DIVIDER_Y + 40 and max(map(len, self.weak)) <= 2:
                return
        raise SystemExit(
            f'Content overflows the page even at the tightest density (cards would '
            f'start at {best:.0f}, need > {DIVIDER_Y + 40}). Shorten the talk titles '
            f'or topics, shorten the info text, or drop an info row.')

    def draw_talks(self):
        d = self.d
        tile = d['tile']
        f_title = self.font('display7', d['title'])
        f_speaker, f_topic = self.font('bold', d['speaker']), self.font('body', d['topic'])
        y = self.cards_top
        for i, (talk, lines, topic) in enumerate(zip(self.cfg['talks'], self.wrapped,
                                                     self.topics)):
            x = M + i * (self.col_w + COL_GAP)
            text_w = self.col_w - 2 * d['pad']
            self.rrect([x, y, x + self.col_w, y + self.card_h], 34, fill=WHITE,
                       outline=LINE, width=3)
            tx, ty = x + d['pad'], y + d['pad']
            self.rrect([tx, ty, tx + tile, ty + tile], 22, fill=TINT)
            self.icon(talk['icon'], tx + tile / 2, ty + tile / 2, tile * 0.60)
            self.tracked((tx + tile + 24, ty + tile / 2 - 13), talk['label'],
                         self.font('bold', 26), ORANGE, 6)
            ty += tile + 24
            for ln in lines:
                self.text((tx, ty), ln, f_title, INK)
                ty += d['lead']
            ty += 14
            self.text((tx, ty), talk['speaker'],
                      self.fit('bold', talk['speaker'], d['speaker'], text_w), INK2)
            ty += d['speaker'] * 1.35
            for ln in topic:
                self.text((tx, ty), ln, f_topic, MUTED)
                ty += d['topic'] * 1.35

    def draw_info(self):
        d, top = self.d, self.info_top
        self.rrect([M, top, W - M, top + self.info_h], 34, fill=WHITE,
                   outline=LINE, width=3)
        for i, (row, weak) in enumerate(zip(self.cfg['info'], self.weak)):
            x = M + i * self.cell_w
            if i:
                self.line([x, top + 26, x, top + self.info_h - 26], LINE, 2)
            block = d['strong'] * 1.3 + len(weak) * d['weak'] * 1.35
            ty = top + (self.info_h - block) / 2
            self.icon(row['icon'], x + 66, top + self.info_h / 2, 52)
            tx = x + INFO_TEXT_X
            self.text((tx, ty), row['strong'],
                      self.fit('bold', row['strong'], d['strong'],
                               self.cell_w - INFO_TEXT_X - 40),
                      INK)
            ty += d['strong'] * 1.3
            for ln in weak:
                self.text((tx, ty), ln, self.font('body', d['weak']), MUTED)
                ty += d['weak'] * 1.35

    def qr_block(self, x, w, url):
        """Orange block with the QR on a white card; returns where text starts."""
        top = self.foot_top
        self.rrect([x, top, x + w, top + FOOT_H], 30, fill=ORANGE)
        buf = io.BytesIO()
        segno.make(url, error='h').save(
            buf, kind='png', scale=20, border=2, dark='#262626', light='#ffffff')
        qr = Image.open(io.BytesIO(buf.getvalue())).convert('RGBA')
        card = FOOT_H - 56
        self.rrect([x + 28, top + 28, x + 28 + card, top + 28 + card], 16, fill=WHITE)
        self.paste(qr, card - 20, (x + 38, top + 38))
        self.qr_checks.append(([x, top, x + w, top + FOOT_H], url))
        return x + 28 + card + 30

    def draw_footer(self):
        if 'qrs' in self.cfg:
            return self.draw_qr_pair()
        top, qr_w = self.foot_top, 560
        tx = self.qr_block(M, qr_w, self.cfg['qr_url'])
        for i, ln in enumerate(self.cfg['qr_caption']):
            self.text((tx, top + FOOT_H / 2 + (i - 0.5) * 52), ln,
                      self.font('bold', 38), WHITE, anchor='lm')

        cx0 = M + qr_w + 30
        self.rrect([cx0, top, W - M, top + FOOT_H], 30, fill=WHITE,
                   outline=LINE, width=3)
        contacts = self.cfg['contacts']
        for i, c in enumerate(contacts):
            cy = top + FOOT_H / 2 + (i - (len(contacts) - 1) / 2) * 68
            self.icon(c['icon'], cx0 + 62, cy, 50)
            self.text((cx0 + 110, cy + 1), c['label'], self.font('bold', 34), INK,
                      anchor='lm')

    def draw_qr_pair(self):
        """Two or three registration QRs side by side (e.g. one per venue),
        contacts below. The QR card keeps its size so it still scans at 1080px;
        with three blocks the text column narrows, so the caption may wrap."""
        top, gap = self.foot_top, 30
        qrs = self.cfg['qrs']
        if len(qrs) not in (2, 3):
            raise SystemExit(f'qrs[] takes 2 or 3 entries, got {len(qrs)}')
        w = (CW - gap * (len(qrs) - 1)) / len(qrs)
        # text column beside the QR card (same maths as qr_block's return value)
        text_w = w - 28 - (FOOT_H - 56) - 30 - 28
        if len(qrs) == 3:
            # one caption size for the whole row, so the blocks read as a set
            cap_size = min(self._caption_size(q.get('caption', ''), text_w) for q in qrs)
        for i, q in enumerate(qrs):
            x = M + i * (w + gap)
            tx = self.qr_block(x, w, q['url'])
            max_w = x + w - 28 - tx
            if len(qrs) == 3:
                self._qr_text_narrow(tx, max_w, q, cap_size)
                continue
            self.text((tx, top + FOOT_H / 2 - 30), q['title'],
                      self.fit('display', q['title'], 54, max_w), WHITE, anchor='lm')
            if q.get('caption'):
                self.text((tx, top + FOOT_H / 2 + 34), q['caption'],
                          self.fit('semi', q['caption'], 30, max_w), WHITE, anchor='lm')

        # contacts collapse to one centred line under the QR blocks
        cy = top + FOOT_H + self.d['gap'] // 2 + CONTACT_LINE_H / 2
        f, sep = self.font('bold', 32), 56
        items = self.cfg['contacts']
        total = sum(46 + self.measure(c['label'], f) for c in items) + sep * (len(items) - 1)
        x = W / 2 - total / 2
        for c in items:
            self.icon(c['icon'], x + 17, cy, 36)
            x += 46
            self.text((x, cy + 1), c['label'], f, INK, anchor='lm')
            x += self.measure(c['label'], f) + sep

    def _caption_lines(self, caption, size, max_w):
        f = self.font('semi', size)
        lines = self.wrap_balanced(caption, f, max_w) if caption else []
        fits = len(lines) <= 2 and all(self.measure(l, f) <= max_w for l in lines)
        return lines, fits

    def _caption_size(self, caption, max_w):
        """Largest caption size (27 down to 22) that wraps to two lines."""
        for size in range(27, 21, -1):
            if self._caption_lines(caption, size, max_w)[1]:
                return size
        raise SystemExit(f'QR caption too long for three blocks: {caption!r}. '
                         f'Shorten it.')

    def _qr_text_narrow(self, tx, max_w, q, size):
        """Title + caption beside a QR in a narrow (one-of-three) block: the
        caption wraps to at most two balanced lines, the stack is centred."""
        top = self.foot_top
        f_title = self.fit('display', q['title'], 50, max_w)
        title_h = f_title.size / SS
        lines, _ = self._caption_lines(q.get('caption', ''), size, max_w)
        lead = size * 1.3
        block = title_h + (14 + len(lines) * lead if lines else 0)
        y = top + (FOOT_H - block) / 2
        self.text((tx, y + title_h / 2), q['title'], f_title, WHITE, anchor='lm')
        y += title_h + 14
        for ln in lines:
            self.text((tx, y + lead / 2), ln, self.font('semi', size), WHITE, anchor='lm')
            y += lead

    def draw_credit(self):
        cy = self.credit_top + 26
        host = self.cfg.get('host')
        right = self.cfg.get('footer_right', [])
        if host:
            self.tracked((M, cy - 26), host['label'], self.font('bold', 26), MUTED, 7)
            logos = [self.asset(rel) for rel in host.get('logos', [host.get('logo')])]
            # shrink the whole logo row (never grow it) so it clears footer_right
            right_w = max((self.measure(ln, self.font('semi', 32)) for ln in right), default=0)
            avail = W - 2 * M - right_w - (64 if right else 0) - 48 * (len(logos) - 1)
            natural = sum(l.size[0] * 96 / l.size[1] for l in logos)
            h = 96 * min(1, avail / natural)
            x = M
            for logo in logos:
                w = logo.size[0] * h / logo.size[1]
                self.paste(logo, w, (x, cy + 4 + (96 - h) / 2))
                x += w + 48
        for i, ln in enumerate(right):
            style = ('semi', 32, MUTED) if i == 0 else ('body', 30, LIGHT)
            self.text((W - M, cy + 26 + i * 48), ln,
                      self.font(style[0], style[1]), style[2], anchor='rm')

        for a, b, col in [(0, .16, ORANGE), (.16, .44, INK), (.44, .60, ORANGE),
                          (.60, .74, (246, 197, 168)), (.74, .88, INK), (.88, 1, ORANGE)]:
            self.dr.rectangle(self.sc([W * a, H - STRIPE_H, W * b, H]), fill=col)

    def render(self, out: Path):
        self.draw_header()
        self.layout()
        self.draw_talks()
        self.draw_info()
        self.draw_footer()
        self.draw_credit()
        out.parent.mkdir(parents=True, exist_ok=True)
        self.img.resize((W, H), Image.LANCZOS).save(
            out, quality=94, dpi=(300, 300), subsampling=0, progressive=True)
        return out


def verify_qr(path: Path, checks: list) -> bool:
    """Read each QR back out of the finished JPEG. Never ship an unscannable QR.

    Each QR is decoded from its own block, so two QRs can't be confused.
    """
    try:
        import cv2
        import numpy as np
    except ImportError:
        print('  ! opencv not installed - QR NOT verified')
        return False
    img = Image.open(path).convert('RGB')
    ok = True
    for box, expected in checks:
        a = np.array(img.crop([int(v) for v in box]))[:, :, ::-1].copy()
        got = cv2.QRCodeDetector().detectAndDecode(a)[0]
        ok &= got == expected
        print(f'  QR decodes to {got!r} - {"ok" if got == expected else "MISMATCH"}')
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('config', type=Path, help='JSON event description')
    ap.add_argument('-o', '--output', type=Path, help='override output path')
    args = ap.parse_args()

    cfg = json.loads(args.config.read_text())
    out = args.output or (REPO / cfg['output'])
    print(f'rendering {out.relative_to(REPO) if out.is_relative_to(REPO) else out}')
    flyer = Flyer(cfg, args.config.resolve().parent)
    flyer.render(out)
    verify_qr(out, flyer.qr_checks)
    print(f'  wrote {out} ({out.stat().st_size // 1024} KB)')


if __name__ == '__main__':
    main()
