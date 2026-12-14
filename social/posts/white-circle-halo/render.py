#!/usr/bin/env python3
"""Render the picture that shows off the White Circle Halo entry on Discord and X: the two models and COBRA.

    node scripts/build.mjs && uv run --with playwright python social/posts/white-circle-halo/render.py

layout: the X cover's (`.claude/skills/cofferdam-design`, section 4; `social/x-thread-end.html`): 1600x900 at
        2x, dark only, the Obsidian stone fading toward the left, the white lockup top left with the file's
        own clear space, a Geist 700 headline at -0.03em, the Geist Mono foot line with cofferdam.xyz and
        @cofferdamxyz.
blocks: the headline and its line; three columns of words, one per piece of the entry (the retriever,
        System One, COBRA), each a Geist Mono eyebrow, a Geist name, one plain line and one figure; the foot.
rules:  words on the stone, nothing drawn: the columns are text with a hairline between them, no diagram,
        no arrow, no screen. COBRA's emblem stands beside its name in its own colours, the one coloured
        thing in the picture (workspace decision 0132 ruling 9), from social/articles/cobra/cobra-emblem.svg,
        never redrawn. Every word and number is the write-up's or the posts' (cofferdam-pages
        content/blog/system-one.mdx and cobra.mdx).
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


# The XMTP article's renderer builds the page (tokens, fonts) and imports its folder's stack.py.
sys.path.insert(0, os.path.join(SOCIAL, 'articles', 'xmtp-on-cloudflare'))
ar = load('xmtp_article', os.path.join(SOCIAL, 'articles', 'xmtp-on-cloudflare', 'render.py'))
LOCKUP = 'file://' + P('assets', 'logos', 'lockups', 'cofferdam-lockup-horizontal-white.svg')
EMBLEM = 'file://' + os.path.join(SOCIAL, 'articles', 'cobra', 'cobra-emblem.svg')
TEXTURE = 'file://' + P('assets', 'textures', 'obsidian.webp')

COLUMNS = [
    ('The retriever', 'EmbeddingGemma 2', None,
     "Finds the closest of ESCO's 3,039 occupations and 13,939 skills.",
     '0.892 → 0.941', 'recall@1 on unseen skills'),
    ('System One', 'Gemma 4 E2B', None,
     'Picks one, or none of these, with a probability. Small enough for a phone.',
     '0.558 → 0.739', '37,145 held-out questions'),
    ('Also released', 'COBRA', EMBLEM,
     "ESCO's occupations and skills with Brazilian Portuguese names, under CC BY 4.0.",
     '45,057', 'Brazilian labels'),
]


def column(i, eyebrow, name, emblem, line, figure, caption):
    border = '' if i == 0 else 'border-left:1px solid var(--border);padding-left:44px;'
    mark = ('<img src="%s" alt="" style="height:44px;margin-right:14px">' % emblem) if emblem else ''
    return ('''<div style="flex:1;min-width:0;%s">
<p style="margin:0;font-family:var(--font-mono);font-size:20px;letter-spacing:.14em;text-transform:uppercase;color:var(--fg-muted)">%s</p>
<p style="margin:16px 0 0;height:44px;display:flex;align-items:center;font-size:40px;line-height:1;font-weight:700;letter-spacing:-0.02em">%s%s</p>
<p style="margin:16px 0 0;min-height:96px;font-size:23px;line-height:32px;font-weight:500;color:var(--fg-muted)">%s</p>
<p style="margin:30px 0 0;font-family:var(--font-mono);font-size:44px;line-height:1;font-weight:500;letter-spacing:-0.01em">%s</p>
<p style="margin:12px 0 0;font-family:var(--font-mono);font-size:19px;letter-spacing:.02em;color:var(--fg-muted)">%s</p>
</div>''' % (border, eyebrow, mark, name, line, figure, caption))


def d_picture():
    cols = ''.join(column(i, *c) for i, c in enumerate(COLUMNS))
    return ('''<div style="position:relative;width:1600px;height:900px;overflow:hidden;background:var(--bg);color:var(--fg);font-family:var(--font-sans)">
<div style="position:absolute;inset:0;background:url('%s') center/cover;opacity:var(--opacity-texture-dark);-webkit-mask-image:linear-gradient(90deg,rgba(0,0,0,.2) 0%%,rgba(0,0,0,.55) 45%%,#000 85%%)"></div>
<img src="%s" style="position:absolute;left:109px;top:76px;height:52px">
<div style="position:absolute;left:120px;right:120px;top:196px">
<p style="margin:0 0 0 -3px;font-size:76px;line-height:1.02;font-weight:700;letter-spacing:-0.03em">Jobs and skills, in people's own words.</p>
<p style="margin:22px 0 0;font-size:27px;line-height:36px;font-weight:500;color:var(--fg-muted)">Two Gemma models post-trained with Halo, and an open dataset. White Circle Halo competition.</p>
<div style="display:flex;gap:44px;margin-top:64px">%s</div>
</div>
<p style="position:absolute;left:120px;right:120px;bottom:68px;display:flex;justify-content:space-between;margin:0;font-family:var(--font-mono);font-size:28px;letter-spacing:.02em;color:var(--fg-muted)"><span>cofferdam.xyz</span><span>@cofferdamxyz</span></p>
</div>''' % (TEXTURE, LOCKUP, cols))


def main():
    tmp = os.path.join(HERE, '.render.html')
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome')  # the installed Chrome: no browser download
        open(tmp, 'w').write(ar.page(d_picture()))
        pg = br.new_page(viewport={'width': 1600, 'height': 900}, device_scale_factor=2)
        pg.goto('file://' + tmp)
        pg.wait_for_timeout(500)
        pg.screenshot(path=os.path.join(HERE, 'models-and-cobra.png'))
        pg.close()
        br.close()
    os.remove(tmp)
    print('rendered models-and-cobra')


if __name__ == '__main__':
    main()
