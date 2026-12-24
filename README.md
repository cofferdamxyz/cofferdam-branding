# cofferdam-branding

The single source of truth for the Cofferdam brand: tokens, guidelines, assets, fonts, and the agent skills that design with them and keep **cofferdam-app**, **cofferdam-pages** and the Claude Design System artifact in sync.

```
tokens/tokens.json        colours (dark + light), type, spacing, radii, shadows, opacity — Design System format
tokens/brand.json         wallpapers, motion, defaults, website focus ring/texture, the retired accent options (Ink only)
themes/seasonal/*.json    dated overlays (Christmas example included, disabled)
brand/                    the brand book (README.md + sections/)
assets/                   logos and lockups, GitHub avatars and bots' faces, social art, desktop and app wallpapers, website textures, partner and coin marks
                          start at assets/README.md, "Find it fast": what to take for each need
motion/splash/            the launch splash (Expo + Reanimated) and its preview renders
fonts/                    Geist + Geist Mono
components/               web reference renditions of the app's UI kit (for the design-system artifact)
scripts/build.mjs         validate + generate dist/
scripts/sync.mjs          copy dist/ into the consumer repos
scripts/make-logos.py     black + mono marks and the lockups, from tokens + Geist
scripts/make-lockkeeper-logo.py  Lockkeeper's mark and lockup (assets/logos/lockkeeper/), single ink
scripts/render-previews.py icon previews, splash videos and keyframes in current tones
scripts/render-github.py  GitHub avatars and the org-profile banners
scripts/render-social.py  the X profile header and picture, and the picture that closes a thread (assets/social/), from social/x-header.html and social/x-thread-end.html
scripts/render-desktop.py desktop wallpapers (assets/desktop/): the greyscale tile and the ink mark, dark and light
scripts/render-slack.py   the Slack emoji :cofferdam: (assets/social/slack-emoji-*.png), with Pillow
github/profile/          the cofferdamxyz organisation profile README (synced to the .github repo)
dist/                     generated — committed so consumers can diff it
.claude/skills/           cofferdam-design · cofferdam-brand-update · cofferdam-seasonal-theme · cofferdam-brand-sync
.github/workflows/        brand-sync: on push + daily → PRs on app and pages
```

## How a change flows

```
edit tokens / brand / assets  ──►  node scripts/build.mjs  ──►  dist/
                                         │  (validates names, aliases, files, WCAG contrast,
                                         │   picks the live seasonal overlay by date)
                                         ▼
          push to main ──► brand-sync workflow ──► PR on cofferdam-app   (src/lib/brand.generated.ts, wallpapers, fonts)
          daily cron   ──►                    └─► PR on cofferdam-pages (src/app/brand.generated.css, textures, marks)
                                              └─► republish the Design System artifact from dist/design-system/project
```

A seasonal theme is just an overlay file with a date window: the daily run switches it on and off and opens the PRs, so agents (and people) see it arrive as a reviewable diff.

The build records the committed brand input trees and their source revision in `dist/source.json`. Keep this file with the generated output. Rebuilding the same inputs preserves the source stamp across output, documentation and tooling commits, including shallow checkouts. Local input edits show as `uncommitted`. After committing input changes, rebuild from the clean revision. The build date and seasonal selection still follow the requested day.

## Commands

```bash
node scripts/build.mjs                      # build for today
node scripts/build.mjs --check --verbose    # validate only, print contrast tables
node scripts/build.mjs --date=2026-12-10    # preview what a date ships
node scripts/build.mjs --season=christmas   # force a season (or --season=none)
node scripts/sync.mjs                       # dry run against ../cofferdam-app and ../cofferdam-pages
node scripts/sync.mjs --write               # copy generated files into them
python3 scripts/make-logos.py               # after a mark-* / mark-mono-* change (needs fontTools + brotli)
python3 scripts/render-previews.py          # after a mark or splash change (needs Playwright, Pillow + ffmpeg)
python3 scripts/render-github.py            # the GitHub avatars and profile banners, after a tile or mark change (needs Playwright)
python3 scripts/render-social.py            # the X header and picture, after a texture, type or icon-tile change (needs Playwright)
python3 scripts/render-desktop.py           # the desktop wallpapers, after a tile, mark or ground change (needs Playwright)
uv run --with pillow python scripts/render-slack.py  # the Slack emoji, after an icon-tile or mark change
sh scripts/render-bots/render.sh ops idle   # a bot's face, after a tile change (needs ../coworkers installed and Chrome)
```

None of the Python tools need installing: `uv` fetches them for one run.

```bash
uv run --with fonttools --with brotli python scripts/make-logos.py
uv run --with playwright playwright install chromium            # once
uv run --with playwright python scripts/render-github.py        # likewise render-desktop.py, render-social.py
uv run --with playwright --with pillow python scripts/render-previews.py   # ffmpeg on PATH
```

Node 20+, no dependencies.

## Decisions recorded here (2026-10-10)

- Neutral ladder: the app's — pure black / paper white. The website keeps `web-bg` #0a0a0a in dark as a documented exception (sticky-nav separation).
- Dark default accent: **Cerulean** on app and website (the site moves off Lime). Light: **Base Blue**. Superseded on 2026-11-28 by decision 0104: the brand is monochrome, with no accent.
- Typeface: **Geist + Geist Mono** everywhere (the app moves off the system font and drops the stale Self faces).
- Logo: the v5 interlocking-brackets mark (added the same day); the coffer-and-seal mark is retired.

## Design System artifact

https://claude.ai/code/artifact/adcfadc5-b427-4d8d-aa1a-4d2d8fc10fc5 — generated from `dist/design-system/project/`. See `AGENTS.md`.

## Licences

Geist and Geist Mono: SIL Open Font License 1.1 (Vercel). Base marks: Base brand guidelines (`assets/partners/base/`). Self marks belong to Self.xyz. Wallpapers and the Cofferdam mark: © Cofferdam Inc.
