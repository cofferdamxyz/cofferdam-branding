---
name: cofferdam-seasonal-theme
description: Create, schedule, preview or retire a seasonal Cofferdam theme (Christmas, Carnaval, a launch week…) as a dated overlay that the app and website pick up automatically. Use when someone asks for a holiday, campaign or limited-time look.
---

# Seasonal themes

A season is a dated overlay in `themes/seasonal/<id>.json`. Read `brand/sections/3-seasonal-themes.md` first. Start from `themes/seasonal/christmas.json`.

## 1. Ask (once) for what's missing

- Name and id (kebab-case), the date window (month-day start and end; it may wrap the year), and which surfaces (`app`, `pages`).
- Any artwork (files go in `assets/seasonal/<id>/`, greyscale like the rest of the brand) and any one-line copy.

A season changes copy and artwork, never colour: the brand is monochrome (decision 0104). There is no accent to pick; if someone asks for a seasonal colour, say so and offer copy or artwork instead.

## 2. Write the overlay

```json
{
  "id": "carnaval",
  "name": "Carnaval",
  "enabled": true,
  "window": { "start": "02-13", "end": "02-18" },
  "surfaces": ["app", "pages"],
  "color": {},
  "copy": { "siteBanner": "…" }
}
```

- Leave `color` empty, and set no `defaults.accent` or `web.brandAccent`. Leave the neutrals, type, spacing and logo alone.
- Keep the copy to the voice rules: one line, no hype, at most one emoji.

## 3. Preview and validate

```bash
node scripts/build.mjs --check --season=carnaval      # validate + overlap check
node scripts/build.mjs --date=2027-02-14 --verbose    # what that date would ship
```

The build refuses overlapping enabled windows.

## 4. Ship

Commit with a `CHANGELOG.md` line and open a PR. After merge the daily `brand-sync` run turns the season on at the start date and off after the end date, opening a PR on each consumer each time. The app's artwork and copy reach people with the next release or OTA update — plan the PR merge a few days ahead of the start date. To end a season early, set `"enabled": false` (or `tokens/brand.json` → `season.force: "none"`).
