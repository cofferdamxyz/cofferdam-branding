#!/usr/bin/env python3
"""Render the pictures of the X article "Our development pipeline, hop by hop" from the brand tokens.

    node scripts/build.mjs && uv run --with playwright python social/articles/development-pipeline/render.py

The cover is drawn in the XMTP article's shape (social/articles/xmtp-on-cloudflare/render.py: 1500x600, X's
5:2 article cover, at 2x) and the three diagrams with that file's cards, lines and footer, at 3200x2400.
The blog takes the cover, 01 and 03 as WebP (cofferdam-pages public/blog/development-pipeline/); it shows
02's rows as a table of its own.

rules: the article's (dark only, greyscale, Geist and Geist Mono, the single-ink Cofferdam lockup, no logo of
       anyone else's). A heavy white line or a lighter card marks one thing: a hybrid key exchange that was
       checked on that very session. An offer, a server test or a vendor's page is not enough, so a change to a
       row in d_coverage() is a change to article.md and the post too. No host, address or port in any picture.
"""
import importlib.util, os, re, sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ARTICLE = os.path.join(os.path.dirname(HERE), 'xmtp-on-cloudflare')
sys.path.insert(0, ARTICLE)

spec = importlib.util.spec_from_file_location('article_render', os.path.join(ARTICLE, 'render.py'))
ar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ar)

LEGEND = 'hybrid key exchange, checked'
text, box, line, label = ar.text, ar.box, ar.line, ar.label


def page(body):
    """The article's page without dist/tokens.css's own @font-face lines: their url("fonts/…") is relative to
    dist/, so it fails from this folder, and as the later declaration it can win over the page's embedded fonts."""
    return re.sub(r'@font-face \{[^}]*url\("fonts/[^}]*\}', '', ar.page(body))


def d_cover():
    w, h = 1500, 600
    tex = 'file://' + ar.P('assets', 'textures', 'obsidian.webp')
    return ('''<div style="position:relative;width:%dpx;height:%dpx;overflow:hidden;background:var(--bg);color:var(--fg);font-family:var(--font-sans)">
<div style="position:absolute;inset:0;background:url('%s') center/cover;opacity:var(--opacity-texture-dark);-webkit-mask-image:linear-gradient(90deg,rgba(0,0,0,.2) 0%%,rgba(0,0,0,.55) 45%%,#000 85%%)"></div>
<img src="%s" style="position:absolute;left:74px;top:56px;height:44px">
<div style="position:absolute;left:96px;top:190px">
<p style="margin:0;font-size:112px;line-height:1;font-weight:700;letter-spacing:-0.03em">Hop by hop.</p>
<p style="margin:34px 0 0;font-size:28px;line-height:38px;font-weight:500;color:var(--fg-muted);max-width:900px">A private tailnet, a Cloudflare Tunnel that refuses classical<br>key exchange, and Expo development builds.</p>
</div>
<div style="position:absolute;right:96px;top:212px;text-align:right;font-family:var(--font-mono)">
<p style="margin:0;font-size:38px;line-height:46px;font-weight:600">X25519MLKEM768</p>
<p style="margin:8px 0 0;font-size:20px;line-height:28px;color:var(--fg-muted)">server to Cloudflare,<br>no classical fallback</p>
</div>
<p style="position:absolute;left:96px;bottom:44px;margin:0;font-family:var(--font-mono);font-size:20px;letter-spacing:.02em;color:var(--fg-muted)">cofferdam.xyz</p>
</div>''' % (w, h, tex, ar.LOCKUP))


# 1. The connections -------------------------------------------------------------------------------
def d_connections():
    b = []
    b.append(box(48, 190, 290, 150, 'Laptop', ['its own key,', 'its own place on the tailnet']))
    b.append(box(48, 580, 290, 150, 'Phone', ['its own key, tied to its', 'address on the tailnet']))
    b.append(box(470, 190, 290, 150, 'Development server', ['public SSH is blocked']))
    b.append(box(892, 190, 260, 150, 'Cloudflare', ['Require Access', 'before publishing']))
    b.append(box(892, 580, 260, 150, "Cofferdam's hosts", ['four tested, with a', 'separate test client']))
    b.append(line([(340, 265), (465, 265)], accent=True))
    b.append(label(402, 244, 'Tailscale'))
    b.append(line([(762, 265), (886, 265)], accent=True))
    b.append(label(824, 244, 'tunnel'))
    b.append(line([(300, 578), (300, 462), (615, 462), (615, 344)], accent=True))
    b.append(label(457, 448, 'Tailscale'))
    b.append(line([(130, 344), (130, 576)], head=False))
    b.append(label(146, 466, 'USB', anchor='start'))
    b.append(line([(340, 655), (886, 655)]))
    b.append(label(613, 634, 'test iPhone, one endpoint: hybrid offered'))
    b.append(label(613, 684, 'selected group not recorded'))
    b.append(label(613, 712, 'Android app: not measured'))
    return ar.frame('Every connection has two ends', 'Our access procedure uses Tailscale. The tunnel is reserved for internal web services.',
                    ''.join(b), legend=LEGEND)


# 2. The coverage ----------------------------------------------------------------------------------
def d_coverage():
    rows = [('Development server to Cloudflare', 'Checked on 23 December 2026, no fallback', True),
            ('One laptop to the server, the Tailscale session', 'Checked on 23 December 2026', True),
            ('One Android phone to the server, the Tailscale session', 'Checked on 23 December 2026', True),
            ('One iPhone to the server, the Tailscale session', 'Checked on 23 December 2026', True),
            ("SSH's own key exchange, inside Tailscale", 'Not measured', False),
            ('Test iPhone to one Cofferdam endpoint', 'Offered first, result not recorded', False),
            ("Android app's own requests to our endpoints", 'Not measured on a phone', False),
            ('A library in our app with its own TLS', 'Classical groups only', False),
            ("A device to Tailscale's coordination server", 'Classical, by its documentation', False),
            ('Browser to Cloudflare, for an internal page', 'Not measured', False),
            ("Maintainer's Mac to Expo's build service", 'Not measured', False),
            ('Phone to laptop, over USB', 'Local transport for forwarded traffic', False)]
    b = []
    for i, (hop, state, ok) in enumerate(rows):
        y = 146 + i * 56
        b.append('<rect x="48" y="%d" width="1104" height="48" rx="14" fill="%s" stroke="%s" stroke-width="1.5"/>' % (
            y, 'var(--border)' if ok else 'var(--card)', 'var(--fg-muted)' if ok else 'var(--border)'))
        b.append(text(72, y + 32, hop, 22, 600, 'var(--fg)'))
        b.append(text(1128, y + 32, state, 21, 600 if ok else 500, 'var(--fg)' if ok else 'var(--fg-muted)', anchor='end'))
    return ar.frame('What we checked, and what we did not', 'Was a post-quantum hybrid key exchange seen on this connection?', ''.join(b), legend=False)


# 3. A development build ---------------------------------------------------------------------------
def d_build():
    b = []
    lanes = [('The native app', 'an EAS development build', [
                ('A commit', ['the full hash is', 'the input']),
                ('An export', ['Git exports and a', 'verified archive']),
                ('A review', ['a maintainer checks', 'the staged inputs']),
                ('EAS', ['a build with the', 'development profile'])]),
             ('The JavaScript', 'one pattern for an Android phone', [
                ('Metro', ['listens only on a', 'loopback address']),
                ('SSH', ['forwards the port', 'to a laptop']),
                ('USB', ['carries it to an', 'Android phone']),
                ('The phone', ['the development', 'build loads it'])])]
    for i, (t, sub, chips) in enumerate(lanes):
        y = 190 + i * 300
        b.append(text(48, y + 28, t, 30, 700, 'var(--fg)', spacing='-0.4px'))
        b.append(text(1152, y + 28, sub, 21, 500, anchor='end'))
        for k, (ct, cl) in enumerate(chips):
            x = 48 + k * 282
            b.append(box(x, y + 56, 258, 140, ct, cl, pad=20, tsize=25, lsize=21))
            if k < len(chips) - 1:
                b.append(line([(x + 258, y + 126), (x + 280, y + 126)]))
    return ar.frame('How a development build is made', 'The native app starts from a commit. The JavaScript can come over a cable.', ''.join(b), legend=False)


def main():
    s = 3200 / ar.W
    jobs = [('00-cover', page(d_cover()), (1500, 600), 2),
            ('01-connections', page(d_connections()), (ar.W, ar.H), s),
            ('02-coverage', page(d_coverage()), (ar.W, ar.H), s),
            ('03-development-build', page(d_build()), (ar.W, ar.H), s)]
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
