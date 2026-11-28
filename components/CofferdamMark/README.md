The Cofferdam mark, v5: two interlocking slanted brackets with folded-corner tones, drawn from the official 1024 geometry.

## When to use
Favicons, avatars, tab bars, app chrome and anywhere the name is already on screen. When the name isn't, use `CofferdamLockup`. For the app icon use `tile`; for the launch animation use `Splash`.

## The consumer provides
`size` (default 32), `tone` and `tile`:
- `ink` (default) — all four pieces in one colour (`currentColor`, or `color`): `fg` on any surface. This is the everyday mark.
- `mono` — the greyscale tones (`mark-mono-*`): dark greys on light grounds, light greys on `bg` in dark. Use where the folded-corner depth should show.
- `tones` — the icon and splash tones (`mark-*`), which alias the `mark-mono-*` greys in both themes (decision 0104): the same as `mono`.
- `tile="brand"` (or `tile`) — the app-icon tile: `splash-gradient-from` → `splash-gradient-to`, 22.5% corner, `chain-tile-edge` hairline, toned mark (ink ≈ 70% of the tile). It is the greyscale tile in both themes.
- `tile="mono"` — the greyscale tile: `tile-mono-from` → `tile-mono-to` with the `mark-mono-*` greys, the same greys as `tile="brand"`; also the tinted icon.

## Rules
- Clear space: the 1024 canvas padding (about 1/8 of the size).
- Minimum: 16px (ink or tile); `mono` and `tones` from 24px, where the tone steps still read.
- Don't rotate, outline, glow, reorder tones or pull the brackets apart.

Hand-written from `cofferdam-branding/motion/splash/cofferdamMark.ts`; replaces the retired coffer-and-seal mark.
