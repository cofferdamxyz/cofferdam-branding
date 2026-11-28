# Wallpapers (accents retired)

In the app, people personalise Cofferdam with **two backgrounds** (Home and Lock). The options are fixed brand data in `tokens/brand.json`; the app and the site read them from the generated files, never from hand-copied hexes.

## Accents: retired

There is no accent to pick (decision 0104, the founder 2026-11-28). The brand is monochrome: selected, focused, in progress and verified read in ink (`fg`), and Customization keeps the theme and the wallpapers only.

- `accents` in `tokens/brand.json` holds one option per scheme, **Ink** (`ink`, `ink-light`), and `defaults.accent` points at it. `accent`, `accent-dim` and `accent-border` are ink (`fg`) and its alphas in both themes.
- They stay as names only while cofferdam-app's last un-swept screens read them, then leave with them. New work never uses them.
- The website's focus ring (`--brand`, `web.brandAccent`) is ink in both themes.

## Backgrounds

| Scheme | Options (default first) |
|---|---|
| Dark | **Pure Black**, Obsidian, Carbon, Graphite |
| Light | **Paper White**, Marble, Sand, Ice |

- Wallpapers are 1440×1440 PNGs, centre-cropped (cover) so foldables and tablets keep the middle. The flat colour behind each (`base`) shows while the image decodes.
- The website reuses Obsidian (dark) and Marble (light) as 1080px WebP texture layers.
- Text over a wallpaper stays on a `card` or glass surface. Never set body copy straight on texture.
