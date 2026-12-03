#!/usr/bin/env python3
"""Render the desktop wallpapers from the current tokens.

    node scripts/build.mjs && python3 scripts/render-desktop.py

Reads dist/brand.resolved.json (colours) and the v5 mark's geometry
(assets/logos/v5/cofferdam-mark-v5-mono-on-dark.svg). Needs Playwright (Chromium); with uv:
`uv run --with playwright python scripts/render-desktop.py`. Writes, for each size in SIZES:

  assets/desktop/cofferdam-tile-{dark,light}-<W>x<H>.png   the greyscale icon tile's sweep (tile-mono-*)
                                                          as the whole ground, the greyscale mark
                                                          (mark-mono-*) in the middle, 30% of the height
  assets/desktop/cofferdam-ink-{dark,light}-<W>x<H>.png    the plain ground (bg), the single-ink mark
                                                          (fg) small in the middle, 16% of the height

Monochrome (decision 0104): no colour beyond the tokens. Everything is vector, so a new size is one line in SIZES.
"""
import json, os, re

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
PIECES = ['a-stem', 'a-arm', 'b-stem', 'b-arm']
# 16:9 at 5K (scales down cleanly to 4K and 1440p) and the 16-inch MacBook Pro's panel.
SIZES = [(5120, 2880), (3456, 2234)]


def geometry():
    svg = open(P('assets', 'logos', 'v5', 'cofferdam-mark-v5-mono-on-dark.svg')).read()
    return {p: re.search(r'<polygon id="%s" points="([^"]+)"' % p, svg).group(1) for p in PIECES}


def mark(geo, fills, size, w, h):
    polys = ''.join('<polygon points="%s" fill="%s"/>' % (geo[p], fills[p]) for p in PIECES)
    return ('<svg viewBox="0 0 1024 1024" width="%d" height="%d" style="position:absolute;left:%dpx;top:%dpx">%s</svg>'
            % (size, size, (w - size) // 2, (h - size) // 2, polys))


def page(w, h, ground, body):
    return ('<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;width:%dpx;height:%dpx;overflow:hidden}'
            '.w{position:relative;width:%dpx;height:%dpx;overflow:hidden;background:%s}</style></head>'
            '<body><div class="w">%s</div></body></html>') % (w, h, w, h, ground, body)


def main():
    colors = json.load(open(P('dist', 'brand.resolved.json')))['colors']
    geo = geometry()
    out = P('assets', 'desktop')
    os.makedirs(out, exist_ok=True)
    jobs = []
    for w, h in SIZES:
        for theme in ('dark', 'light'):
            c = colors[theme]
            tones = {p: c['mark-mono-' + p] for p in PIECES}
            jobs.append(('cofferdam-tile-%s-%dx%d.png' % (theme, w, h), w, h,
                         page(w, h, 'linear-gradient(135deg,%s 0%%,%s 100%%)' % (c['tile-mono-from'], c['tile-mono-to']),
                              mark(geo, tones, int(h * 0.30), w, h))))
            jobs.append(('cofferdam-ink-%s-%dx%d.png' % (theme, w, h), w, h,
                         page(w, h, c['bg'], mark(geo, {p: c['fg'] for p in PIECES}, int(h * 0.16), w, h))))
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for name, w, h, html in jobs:
            tmp = os.path.join(out, '.render.html')
            open(tmp, 'w').write(html)
            pg = b.new_page(viewport={'width': w, 'height': h})
            pg.goto('file://' + tmp)
            pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(out, name))
            pg.close()
            os.remove(tmp)
        b.close()
    print('rendered %d desktop wallpapers into assets/desktop/' % len(jobs))


if __name__ == '__main__':
    main()
