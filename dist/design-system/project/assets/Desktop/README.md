Desktop wallpapers, rendered from the current tokens by `scripts/render-desktop.py`. Monochrome (decision 0104), each in dark and light.

- `cofferdam-tile-{dark,light}-<size>.png` — the greyscale icon tile's sweep (`tile-mono-from` → `tile-mono-to`, top-left to bottom-right) as the whole ground, with the greyscale mark (`mark-mono-*`) in the middle at 30% of the screen's height: the app icon, as a desktop.
- `cofferdam-ink-{dark,light}-<size>.png` — the plain ground (`bg`: black, or paper white) with the single-ink mark (`fg`) in the middle at 16% of the height. The quietest one.

Sizes: 5120×2880 (16:9; it scales down cleanly to 4K and 1440p) and 3456×2234 (the 16-inch MacBook Pro's panel). Set them to "Fill screen"; the mark stays centred on any other shape. Everything is vector, so another size is one line in `SIZES`.
