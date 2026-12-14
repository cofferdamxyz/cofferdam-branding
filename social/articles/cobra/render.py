#!/usr/bin/env python3
"""Render the covers of the X article and blog post "COBRA" from the brand tokens.

    node scripts/build.mjs && uv run --with playwright python social/articles/cobra/render.py

Two covers in the XMTP article's shape (social/articles/xmtp-on-cloudflare/render.py: 1500x600, X's 5:2
article cover, at 2x): 00-cover.png for the English post and the X Article, and 00-cover-pt-br.png for the
post's Brazilian Portuguese translation (cofferdam-pages content/blog/pt-br/cobra.mdx).

rules: the article's (dark only, greyscale, Geist and Geist Mono, the single-ink Cofferdam lockup top
       left, cofferdam.xyz bottom left). The right side shows COBRA's own emblem in its own colours, the
       one coloured thing on the cover: COBRA's identity sits outside the monochrome rule (workspace
       decision 0132 ruling 9). cobra-emblem.svg is copied verbatim from cofferdamxyz/cobra
       assets/svg/cobra-emblem.svg at 07277c0 (v0.3.0); never redraw or recolour it. Every word and
       number is the post's.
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


# The XMTP article's renderer imports its folder's stack.py, so its folder goes on the path first.
sys.path.insert(0, os.path.join(SOCIAL, 'articles', 'xmtp-on-cloudflare'))
ar = load('xmtp_article', os.path.join(SOCIAL, 'articles', 'xmtp-on-cloudflare', 'render.py'))
LOCKUP = 'file://' + P('assets', 'logos', 'lockups', 'cofferdam-lockup-horizontal-white.svg')
EMBLEM = 'file://' + os.path.join(HERE, 'cobra-emblem.svg')

COPY = {
    '00-cover': ("Brazil's jobs,<br>in Brazil's words.",
                 "COBRA gives ESCO's 3,039 occupations and 13,939 skills<br>Brazilian Portuguese names, open under CC BY 4.0."),
    '00-cover-pt-br': ("As ocupações do Brasil,<br>nas palavras do Brasil.",
                       "O COBRA dá às 3.039 ocupações e 13.939 competências do ESCO<br>nomes em português do Brasil, abertos sob CC BY 4.0."),
}


def d_cover(head, sub):
    w, h = 1500, 600
    tex = 'file://' + P('assets', 'textures', 'obsidian.webp')
    return ('''<div style="position:relative;width:%dpx;height:%dpx;overflow:hidden;background:var(--bg);color:var(--fg);font-family:var(--font-sans)">
<div style="position:absolute;inset:0;background:url('%s') center/cover;opacity:var(--opacity-texture-dark);-webkit-mask-image:linear-gradient(90deg,rgba(0,0,0,.2) 0%%,rgba(0,0,0,.55) 45%%,#000 85%%)"></div>
<img src="%s" style="position:absolute;left:74px;top:56px;height:44px">
<img src="%s" style="position:absolute;right:120px;top:150px;height:300px">
<div style="position:absolute;left:96px;top:176px">
<p style="margin:0;font-size:84px;line-height:1.02;font-weight:700;letter-spacing:-0.03em">%s</p>
<p style="margin:34px 0 0;font-size:28px;line-height:38px;font-weight:500;color:var(--fg-muted);max-width:980px">%s</p>
</div>
<p style="position:absolute;left:96px;bottom:44px;margin:0;font-family:var(--font-mono);font-size:20px;letter-spacing:.02em;color:var(--fg-muted)">cofferdam.xyz</p>
</div>''' % (w, h, tex, LOCKUP, EMBLEM, head, sub))


def main():
    tmp = os.path.join(HERE, '.render.html')
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome')  # the installed Chrome: no browser download
        for name, (head, sub) in COPY.items():
            open(tmp, 'w').write(ar.page(d_cover(head, sub)))
            pg = br.new_page(viewport={'width': 1500, 'height': 600}, device_scale_factor=2)
            pg.goto('file://' + tmp)
            pg.wait_for_timeout(500)
            pg.screenshot(path=os.path.join(HERE, name + '.png'))
            pg.close()
        br.close()
    os.remove(tmp)
    print('rendered', ', '.join(COPY))


if __name__ == '__main__':
    main()
