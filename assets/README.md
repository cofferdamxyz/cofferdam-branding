# Assets

## Find it fast

| I need | Take |
|---|---|
| The mark, one ink | `logos/v5/cofferdam-mark-v5-white.svg` on dark, `cofferdam-mark-v5-black.svg` on light |
| The mark, greyscale tones | `logos/v5/cofferdam-mark-v5-mono-on-dark.svg` on dark, `cofferdam-mark-v5-mono.svg` on light |
| The logo with the name, wide | `logos/lockups/cofferdam-lockup-horizontal-on-dark.svg`, `-on-light.svg`, `-white.svg`, `-black.svg` |
| The logo with the name, square | `logos/lockups/cofferdam-lockup-stacked-on-dark.svg`, `-on-light.svg`, `-white.svg`, `-black.svg` |
| A picture of the app icon | `logos/v5/preview-light-dark-mono.png` (light, dark, mono) and `preview-sizes.png` |
| The app icon's source | Not here: `cofferdam-app/assets/expo.icon` (Icon Composer), built from `logos/v5/layer-*.svg` on the tile tokens |
| The mark's four pieces, for animation | `logos/v5/layer-1-bracket-a-stem.svg` to `layer-4-bracket-b-arm.svg` |
| The launch splash | `../motion/splash/` (source, preview videos, keyframes) |
| A GitHub avatar | `github/avatar-enterprise-dark.png` (or `-light`), `avatar-cofferdamdev-dark.png`; SVGs beside them |
| The GitHub profile header | `../github/profile/assets/banner-dark.png`, `banner-light.png` |
| A bot's face | `github/bot-<bot>-<state>.png`, for engineering, security, ops and marketing |
| The X picture and header | `social/x-avatar.png`, `social/x-header.png`, `social/x-thread-end.png` |
| The Slack emoji | `social/slack-emoji-light.png` (the one to upload), `slack-emoji-dark.png` |
| A desktop wallpaper | `desktop/cofferdam-tile-*.png`, `desktop/cofferdam-ink-*.png` |
| An app wallpaper or a website texture | `wallpapers/*.png`, `textures/*.webp` |
| Lockkeeper's mark | `logos/lockkeeper/` |
| A partner's or a coin's mark | `partners/<owner>/`, `coins/` (terms in each `SOURCES.md`) |
| A colour or a type style | `../tokens/tokens.json`, or `../dist/tokens.css` for the resolved values |
| A font file | `../fonts/` |

Which variant: `on-dark` and `on-light` carry the greyscale mark for that ground, `white` and `black` are one ink. Use the one-ink mark by default; the greyscale tones are for the icon tile, the splash and print. `logos/legacy/` is retired.

## Folders

| Folder | What | Ink / use |
|---|---|---|
| `logos/v5/` | The v5 interlocking-brackets mark: `cofferdam-mark-v5-white.svg` / `-black.svg` (single ink), `-mono.svg` / `-mono-on-dark.svg` (greyscale tones), `cofferdam-mark-v5.svg` / `-on-dark.svg` (the icon and splash names, the same greys), four piece layers, icon previews | Greyscale only (decision 0104) |
| `logos/lockups/` | The mark with the Cofferdam wordmark, horizontal and stacked, each `on-dark`, `on-light`, `white` and `black`; `wordmark.json` holds the outlined wordmark. Written by `scripts/make-logos.py` | Clear space is built in; minimum 34px tall horizontal, 84px stacked |
| `logos/lockkeeper/` | Lockkeeper's mark and lockup, single ink, SVG and PNG, written by `scripts/make-lockkeeper-logo.py` | White on dark, black on light |
| `logos/legacy/` | The retired coffer-and-seal mark | Don't use |
| `github/` | Account avatars (`avatar-enterprise-*`, `avatar-cofferdamdev-*`, PNG and SVG, dark and light) from `scripts/render-github.py`, and the bots' faces (`bot-<bot>-<state>.png`) from `scripts/render-bots/render.sh` | Upload as is; see `../brand/asset-groups/GitHub.md` |
| `wallpapers/` | 1440×1440 PNG app wallpapers: obsidian, carbon, graphite (dark); marble, sand, ice (light) | Centre-cropped, cover |
| `textures/` | 1080px WebP re-encodes of obsidian and marble for the website texture layer | Opacity 0.5 dark / 0.4 light |
| `partners/base/` | Official Base Square, Basemark and lockup (blue, white, black, 2-colour) | White on dark, black on light; blue only in Base's own lockups, never on dark |
| `partners/self/` | Self.xyz logo (on black / on white) | Never restyle; off the website since 2026-11-23 |
| `partners/zkpassport/`, `planetscale/`, `xmtp/`, `expo/`, `nextjs/` | The website's "Built with" marks, each owner's own file for each theme (`-on-black`, `-on-white`); synced to `cofferdam-pages/public/partners/` | Sources and each owner's terms in `partners/SOURCES.md`; never recolour |
| `partners/claude/`, `openai/`, `grok/` | Each owner's own mark for each theme (`-on-black`, `-on-white`) | Sources and each owner's terms in `partners/SOURCES.md`; never recolour |
| `partners/x/` | X's own mark, white (`x-logo-on-black.svg`) and black (`x-logo-on-white.png`), from X's brand toolkit; synced to `cofferdam-pages/public/partners/x/` | Only as the link to the company's account on X (the website's nav and footer). Never recolour; source and terms in `partners/SOURCES.md` |
| `coins/` | The coins the app's money is in: `usdc.svg` and `brs.svg`, one file each for both themes (USDC from Circle's brand kit, BRS from nora.finance); synced to `cofferdam-pages/public/coins/` | Sources and how `brs.svg` was put together in `coins/SOURCES.md`; never recolour |
| `social/` | The X profile header (1500×500) and picture (400×400), and the picture that closes a thread (`x-thread-end.png`, 16:9), rendered by `scripts/render-social.py` from `social/x-header.html` and `social/x-thread-end.html`; the Slack emoji `:cofferdam:` (`slack-emoji-light.png`, 128×128, and its dark tile), rendered by `scripts/render-slack.py` | Upload as is; X art dark only |
| `desktop/` | Desktop wallpapers, the greyscale tile and the ink mark, dark and light, at 5120×2880 and 3456×2234, rendered by `scripts/render-desktop.py` | Fill screen; monochrome |

The full Base Brand Guidelines PDF stays in `cofferdam-app/assets/base/`.

`../motion/splash/` holds the launch splash (Expo source, timings, preview video and keyframes). The v5 SVGs keep the designer's geometry byte for byte; their fills are retoned to the `mark-*` tokens (greyscale since decision 0104), so their original C2PA manifests were removed. `preview-*.png`, the splash videos and keyframes are re-rendered in the current tones by `scripts/render-previews.py`; the designer's renders are kept in `original-renders/`. `lockups/` and the black and mono marks are generated by `scripts/make-logos.py`.
