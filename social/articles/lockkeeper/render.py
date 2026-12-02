#!/usr/bin/env python3
"""Render the pictures of the X article "Lockkeeper" from the brand tokens.

    node scripts/build.mjs && uv run --with playwright python social/articles/lockkeeper/render.py

The cover is drawn here in the XMTP article's shape (social/articles/xmtp-on-cloudflare/render.py:
1500x600, X's 5:2 article cover, at 2x). The four diagrams are Lockkeeper's README diagrams
(social/diagrams/lockkeeper/render.py), drawn again at the article's 3200x2400 instead of the README's
2400x1800, so a change to a diagram is made there and both sets are rendered again.

rules: the article's (dark only, greyscale, Geist and Geist Mono, the single-ink Cofferdam lockup top
       left, cofferdam.xyz bottom left). The cover shows Lockkeeper's own mark in white, never recoloured.
"""
import importlib.util, os, sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SOCIAL = os.path.dirname(os.path.dirname(HERE))
ROOT = os.path.dirname(SOCIAL)
P = lambda *a: os.path.join(ROOT, *a)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# The README's renderer puts the XMTP article's folder on sys.path and loads its render.py as `ar`.
lk = load('lockkeeper_diagrams', os.path.join(SOCIAL, 'diagrams', 'lockkeeper', 'render.py'))
ar, stack = lk.ar, lk.stack
LOCKUP = 'file://' + P('assets', 'logos', 'lockups', 'cofferdam-lockup-horizontal-white.svg')
MARK = 'file://' + P('assets', 'logos', 'lockkeeper', 'lockkeeper-mark-white.svg')


def d_cover():
    w, h = 1500, 600
    tex = 'file://' + P('assets', 'textures', 'obsidian.webp')
    return ('''<div style="position:relative;width:%dpx;height:%dpx;overflow:hidden;background:var(--bg);color:var(--fg);font-family:var(--font-sans)">
<div style="position:absolute;inset:0;background:url('%s') center/cover;opacity:var(--opacity-texture-dark);-webkit-mask-image:linear-gradient(90deg,rgba(0,0,0,.2) 0%%,rgba(0,0,0,.55) 45%%,#000 85%%)"></div>
<img src="%s" style="position:absolute;left:74px;top:56px;height:44px">
<img src="%s" style="position:absolute;right:120px;top:170px;height:260px;opacity:.9">
<div style="position:absolute;left:96px;top:176px">
<p style="margin:0;font-size:92px;line-height:1;font-weight:700;letter-spacing:-0.03em">Awareness,<br>not a lock.</p>
<p style="margin:34px 0 0;font-size:28px;line-height:38px;font-weight:500;color:var(--fg-muted);max-width:900px">Lockkeeper tells coding agents what else is in flight<br>before they collide, on one Cloudflare Worker.</p>
</div>
<p style="position:absolute;left:96px;bottom:44px;margin:0;font-family:var(--font-mono);font-size:20px;letter-spacing:.02em;color:var(--fg-muted)">cofferdam.xyz</p>
</div>''' % (w, h, tex, LOCKUP, MARK))


def main():
    s = 3200 / ar.W
    jobs = [('00-cover', ar.page(d_cover()), (1500, 600), 2),
            ('01-at-a-glance', ar.page(lk.d_architecture(), stack.CSS), (stack.W, stack.H), 3200 / stack.W),
            ('02-one-session', ar.page(lk.d_session()), (ar.W, ar.H), s),
            ('03-in-flight', ar.page(lk.d_inflight()), (ar.W, ar.H), s),
            ('04-advice', ar.page(lk.d_advice()), (ar.W, ar.H), s)]
    tmp = os.path.join(HERE, '.render.html')
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome')  # the installed Chrome: no browser download
        for name, doc, size, scale in jobs:
            open(tmp, 'w').write(doc)
            pg = br.new_page(viewport={'width': size[0], 'height': size[1]}, device_scale_factor=scale)
            pg.goto('file://' + tmp)
            pg.wait_for_timeout(500)
            pg.screenshot(path=os.path.join(HERE, name + '.png'))
            pg.close()
        br.close()
    os.remove(tmp)
    print('rendered', ', '.join(j[0] for j in jobs))


if __name__ == '__main__':
    main()
