Cofferdam on GitHub: account avatars and the organisation profile header, rendered from the current tokens by `scripts/render-github.py`.

- `avatar-enterprise-light.png` / `-dark.png` — the icon tile, for the GitHub Enterprise account and the `cofferdamxyz` organisation.
- `avatar-cofferdamdev-light.png` / `-dark.png` — the greyscale tile, for the CofferdamDev account. The icon tile is the greyscale tile (decision 0104), so both pairs are the same art.
- `banner-light.png` / `banner-dark.png` — the profile header (the design-system cover at 2x, rounded, transparent corners). The README swaps them with `<picture>` and `prefers-color-scheme`.

- `bot-<bot>-<state>.png` — the company bots' faces (Engineering, Security, Ops, Marketing) for their GitHub Apps: the `robot-heads` head the bots app draws, one shape per bot, in the colours `bots` in `tokens/brand.json` names (greys from `mark-mono-*` with `fg` trims since decision 0104), on the splash gradient. `idle-transparent` is each App's logo (badge colour `splash-gradient-to`); the other states are spares. The PNGs are not yet re-rendered for the greys (the renderer's toolchain is missing on the Mac) and still show the old colours. `scripts/render-bots/render.sh <bot> <state…>` renders them from the built looks; the bots app draws the same looks from `dist/bots/bot-looks.generated.ts`, synced into the fork with `node scripts/sync.mjs --only=coworkers --write`.

GitHub shows one avatar per account in every theme, so pick one of each pair. Recommended: the **dark** icon for both (charcoal reads on GitHub light and still separates from GitHub dark). Avatars are full-bleed 1024 px squares with the mark inside the circle-safe area — upload as is; GitHub rounds organisation avatars and circles user avatars. SVG sources sit beside the PNGs in `assets/github/`.

The profile README lives in `github/profile/README.md`; `node scripts/sync.mjs --only=github --write` copies it and its assets into a local clone of `cofferdamxyz/.github` (default `../github-profile`).
