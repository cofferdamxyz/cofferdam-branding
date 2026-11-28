# Seasonal themes

A seasonal theme is a **dated overlay** on the brand, not a new brand. It lives in `themes/seasonal/<id>.json` in cofferdam-branding and can change only these things:

- optional seasonal artwork under `assets/seasonal/<id>/`;
- optional copy strings.

A season changes copy and artwork, never colour: the brand is monochrome (decision 0104), so an overlay's `color` stays empty and it sets no accent. It never changes the neutral ladder, type, spacing, radii or the logo.

## How it goes live

1. The overlay has `"enabled": true` and a `window` (`"start": "12-01", "end": "12-26"`, month-day, may wrap the year).
2. The build picks the live overlay for the current date (or `--season=<id>` / `--date=` to preview) and fails if two overlap.
3. The sync workflow runs on every push **and daily**, so a season starts and ends on its own: it opens a pull request on cofferdam-app and cofferdam-pages with the regenerated files.
4. A person merges. The app ships the season's artwork and copy in the next release (or over the air); the site redeploys.

## Rules for a season

- No hue: no accent, no tinted ground, no coloured mark. Artwork is greyscale or the stone textures, like the rest of the brand.
- Copy stays in the brand voice: one line, no hype, at most one emoji.

The repository ships a disabled **Christmas** example, its colour empty, to copy from.
