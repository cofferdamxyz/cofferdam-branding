#!/usr/bin/env python3
"""Render the cover of the X article and blog post "System One" from the brand tokens.

    node scripts/build.mjs && uv run --with playwright python social/articles/system-one/render.py

The cover is drawn in the XMTP article's shape (social/articles/xmtp-on-cloudflare/render.py: 1500x600,
X's 5:2 article cover, at 2x). System One has no mark of its own, so the right side carries the post's
headline result in Geist Mono instead: the untuned model's accuracy and System One's on the held-out test.

rules: the article's (dark only, greyscale, Geist and Geist Mono, the single-ink Cofferdam lockup top
       left, cofferdam.xyz bottom left). Every word and number is the post's (cofferdam-pages
       content/blog/system-one.mdx).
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


def d_cover():
    w, h = 1500, 600
    tex = 'file://' + P('assets', 'textures', 'obsidian.webp')
    return ('''<div style="position:relative;width:%dpx;height:%dpx;overflow:hidden;background:var(--bg);color:var(--fg);font-family:var(--font-sans)">
<div style="position:absolute;inset:0;background:url('%s') center/cover;opacity:var(--opacity-texture-dark);-webkit-mask-image:linear-gradient(90deg,rgba(0,0,0,.2) 0%%,rgba(0,0,0,.55) 45%%,#000 85%%)"></div>
<img src="%s" style="position:absolute;left:74px;top:56px;height:44px">
<div style="position:absolute;left:96px;top:176px">
<p style="margin:0;font-size:92px;line-height:1;font-weight:700;letter-spacing:-0.03em">In people's<br>own words.</p>
<p style="margin:34px 0 0;font-size:28px;line-height:38px;font-weight:500;color:var(--fg-muted);max-width:820px">System One, Gemma 4 E2B post-trained with Halo,<br>names the job or skill a phrase means, on a phone.</p>
</div>
<div style="position:absolute;right:110px;top:210px;text-align:right;font-family:var(--font-mono)">
<p style="margin:0;font-size:26px;letter-spacing:.02em;color:var(--fg-muted-2)">untuned &rarr; System One</p>
<p style="margin:14px 0 0;font-size:84px;line-height:1;font-weight:500;letter-spacing:-0.02em"><span style="color:var(--fg-muted-2)">0.558</span> &rarr; 0.739</p>
<p style="margin:18px 0 0;font-size:22px;letter-spacing:.02em;color:var(--fg-muted)">37,145 held-out questions</p>
</div>
<p style="position:absolute;left:96px;bottom:44px;margin:0;font-family:var(--font-mono);font-size:20px;letter-spacing:.02em;color:var(--fg-muted)">cofferdam.xyz</p>
</div>''' % (w, h, tex, LOCKUP))


def main():
    tmp = os.path.join(HERE, '.render.html')
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome')  # the installed Chrome: no browser download
        open(tmp, 'w').write(ar.page(d_cover()))
        pg = br.new_page(viewport={'width': 1500, 'height': 600}, device_scale_factor=2)
        pg.goto('file://' + tmp)
        pg.wait_for_timeout(500)
        pg.screenshot(path=os.path.join(HERE, '00-cover.png'))
        pg.close()
        br.close()
    os.remove(tmp)
    print('rendered 00-cover')


if __name__ == '__main__':
    main()
