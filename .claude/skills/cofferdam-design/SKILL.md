---
name: cofferdam-design
description: Design anything for Cofferdam — app screens, website sections, slides, social posts, emails, mockups — following the Cofferdam brand. Use whenever a design, layout, palette, typography, copy tone or asset choice for Cofferdam is being made.
---

# Designing for Cofferdam

Cofferdam's brand lives in the `cofferdam-branding` repository. Never copy values from memory or from the app/site source — read them here.

## 1. Load the brand (every time)

1. Read `brand/README.md` — principles, colour, type, shape, logo, imagery, icons, voice, accessibility.
2. Read the section that matches the job in `brand/sections/` (wallpapers, motion, seasonal themes, footage).
3. Take values from `dist/brand.resolved.json` (every token resolved per theme, the active season already applied). If `dist/` is stale or missing, run `node scripts/build.mjs` first.
4. Assets come from `assets/` and `fonts/` only. Never redraw, recolour or approximate a logo.

## 2. The rules that decide most designs

- **Monochrome, light and dark.** Black `bg` (website: `web-bg`), white `fg`, greys for structure; light mirrors it. Design dark first. No accent colour, no hue of our own (decision 0104).
- **Proof reads in ink.** Selected: an ink fill with the ground's colour for the label. Focus: an ink border or outline. Verified: an ink disc with a check in the ground's colour. Spinners, slider fills, chosen dots, cursors and text selections: ink. Never use `accent`, `accent-dim`, `accent-border` or `identity` in new work: they are ink, kept as names only until the app's last reader goes.
- **Status colours are rare.** `danger`, `warning` and `success` only for a real error, caution or completion, always with a word or icon; never decoration. `info` is `fg-muted`.
- **Primary CTA = ink on the ground:** white-on-black (dark) / near-black (light).
- **Partners keep their colours, nothing else does.** Base's marks, Self's, ZKPassport's, the coins and X's mark stay as their owners made them. The Base Square in product UI is `chain-mark`: white on dark, black on light.
- **Geist / Geist Mono**; Geist Serif only where the brand README's Typography names it. Hierarchy through size and weight from the type roles (`display`, `title`, `h1`, `h2`, `body`, `body-muted`, `label`, `caption`, `eyebrow`). Tabular figures for money.
- **Rounded, Square-family shapes.** Radii from `radius-*`; pills for buttons and chips. Hairline borders over shadows.
- **Glass is app chrome only.** The AI bar, its chips and its popover; never a content card, never on the website. Glass never fades as a whole, and pressed controls on it dim instead of filling.
- **Textures, not illustrations.** Obsidian/Carbon/Graphite (dark), Marble/Sand/Ice (light). No mascots, emoji decoration or glows; the only gradient is the icon/splash ground's grey sweep (`splash-gradient-*`). Brand artwork is greyscale.
- **Voice:** brief, human, active. The brand statement is *Work that proves itself.* Zero crypto jargon on every surface (no crypto, wallet, token, blockchain, gas, address, deploy) — "Built on Base." as a partner credit is the only exception. Never "bank", "deposit", "APY", "guaranteed". Every number cites a source doc.

## 3. Logo

The mark is v5, the interlocking brackets (`assets/logos/v5/`): `cofferdam-mark-v5-white.svg` / `-black.svg` as a single ink (the default), `cofferdam-mark-v5-mono.svg` (light grounds) and `-mono-on-dark.svg` (dark grounds) where the tones should show. `cofferdam-mark-v5.svg` and `-on-dark.svg` carry the same greys under the icon and splash names. Keep the canvas padding as clear space. The coffer-and-seal mark in `assets/logos/legacy/` is retired. For anything that animates the mark, follow the splash grammar in `brand/sections/2-motion.md`: one piece at a time, A stem → A arm → B stem → B arm. "Built on Base." uses the Base lockup from `assets/partners/base/`.

## 4. Check before you hand over

- Text contrast ≥ 4.5:1 on its ground in every theme you show (3:1 for 24px+, icons, focus rings). `fg-muted-2`, light `warning` and light `success` are known weak — don't use them for body copy.
- No hue anywhere but a real status (`danger`, `warning`, `success`) or a partner's own logo; selected, focused and verified read in ink.
- Status uses a word or icon, not colour alone.
- Copy passes the voice rules; numbers have a source.

If the design needs a value the brand doesn't have (a new colour, a new radius), don't invent it in the design — propose it through the `cofferdam-brand-update` skill.
