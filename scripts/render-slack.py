#!/usr/bin/env python3
"""Render the Slack workspace emoji :cofferdam: from the current tokens.

    node scripts/build.mjs && uv run --with pillow python scripts/render-slack.py

Reads dist/brand.resolved.json (colours) and the v5 mark's geometry
(assets/logos/v5/cofferdam-mark-v5-mono-on-dark.svg). Needs Pillow, not a browser: the art is the
tile's gradient and the mark's four polygons, drawn at 1024 and downsampled to 128 (8x supersampling).
Writes:

  assets/social/slack-emoji-light.png   :cofferdam:, 128x128, the light greyscale icon tile on a
                                        rounded square with transparent corners; the one to upload,
                                        since it matches the workspace icon and holds in both Slack themes
  assets/social/slack-emoji-dark.png    the dark tile, the same art; reads on Slack's light theme,
                                        close to the ground in its dark one (:cofferdam-dark: if wanted)

The tile and mark sit as on the GitHub avatars (the mark at translate 71.7, scale 0.86), with the
chain-tile edge as a hairline so the tile keeps its outline on a ground of its own tone. Slack asks
for a square image under 128 KB; each file is about 7 KB. Monochrome (decision 0104).
"""
import json, os, re

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
PIECES = ['a-stem', 'a-arm', 'b-stem', 'b-arm']
S, OUT_SIZE, RADIUS, EDGE = 1024, 128, 232, 16  # drawn at S, saved at OUT_SIZE; radius and edge in S units


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def geometry():
    svg = open(P('assets', 'logos', 'v5', 'cofferdam-mark-v5-mono-on-dark.svg')).read()
    return {p: [tuple(map(float, xy.split(','))) for xy in
                re.search(r'<polygon id="%s" points="([^"]+)"' % p, svg).group(1).split()] for p in PIECES}


def emoji(c, geo):
    a, b = rgb(c['tile-mono-from']), rgb(c['tile-mono-to'])
    # The tile's 135-degree sweep: top-left (tile-mono-from) to bottom-right (tile-mono-to).
    ramp = [tuple(round(a[i] + (b[i] - a[i]) * t / (2 * S - 2)) for i in range(3)) + (255,) for t in range(2 * S - 1)]
    grad = Image.new('RGBA', (S, S))
    grad.putdata([ramp[x + y] for y in range(S) for x in range(S)])
    mask = Image.new('L', (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1], radius=RADIUS, fill=255)
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    img.paste(grad, (0, 0), mask)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, S - 1, S - 1], radius=RADIUS, outline=rgb(c['chain-tile-edge']) + (255,), width=EDGE)
    for p in PIECES:
        d.polygon([(71.7 + 0.86 * x, 71.7 + 0.86 * y) for x, y in geo[p]], fill=rgb(c['mark-mono-' + p]) + (255,))
    return img.resize((OUT_SIZE, OUT_SIZE), Image.LANCZOS)


def main():
    colors = json.load(open(P('dist', 'brand.resolved.json')))['colors']
    geo = geometry()
    os.makedirs(P('assets', 'social'), exist_ok=True)
    for theme in ['light', 'dark']:
        out = P('assets', 'social', 'slack-emoji-%s.png' % theme)
        emoji(colors[theme], geo).save(out, optimize=True)
        print('wrote', os.path.relpath(out, ROOT), os.path.getsize(out), 'bytes')


if __name__ == '__main__':
    main()
