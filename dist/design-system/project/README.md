Cofferdam is a work-matching app and website: workers find jobs, hirers post them, the money is set aside before the job starts, and every finished job is signed off by someone who was there. The brand inherits Base's system — the Square, motion grammar, voice — and keeps no colour of its own: **everything is ink on the ground**, black, white and grey, in both themes (decision 0104). Proof reads in ink, with a word and an icon, never in a hue.

**Brand statement:** *Work that proves itself.* Use it as written — same words, sentence case, with the full stop — on the site, the store listings, the cover and sign-offs.

## Principles

- **Monochrome, light and dark.** Dark first: pure black `bg` ground, white `fg`; light mirrors it on paper white with near-black ink. Structure is greyscale (`surface`, `card`, `border`, `divider`). Every surface, control and CTA stays zero-chroma; there is no accent colour and no picker (decision 0104).
- **Proof reads in ink, never a hue.** Selected, focused, in progress and verified are drawn in `fg`: a selected pill or segment is an ink fill with the ground's colour for its label; focus is an ink border or outline; verified is an ink disc with a check in the ground's colour; spinners, slider fills, chosen dots, cursors and text selections are ink. A state is told by shape, fill and a word.
- **Each surface opens in its own theme** (the founder, 2026-11-28). `cofferdam.xyz`, the Work Wallet's site, opens dark, as the brand's first expression; `cofferdam.ai`, Cofferdam AI's page for companies, and its console at `app.cofferdam.ai` open light. The websites never follow the visitor's system setting, keep the theme switch, and keep a visitor's pick per domain. Only the Cofferdam app (Expo) opens in the phone's system scheme. Everywhere the person can change it. All use the same tokens: `web-bg` (or `bg` in the app) and the ladder in the scheme in use.
- **The website is monochrome too** (the founder, 2026-11-23). Proof shown as an illustration (the sample CV's "Proven" lines and its "Passport bound" chip; never "verified", decision 0070) is set in `fg` with a word and an icon, the mark is single ink, even in the developers' scene, and the focus ring (`--brand`) is ink. Partner logos keep their owners' colours only where the owner gives no single-ink version.
- **The Square is the seed.** Base's Square is the atomic shape. The v5 brackets close into a slanted rounded square; avatars, tiles, cards and wallpapers rhyme with it through the `radius-*` scale.
- **Calm, physical motion.** Purposeful, with mass, on the UI thread. Never decorative jitter.
- **Plain, punchy voice.** Brief, human, active. "Your face is your key." not "Biometric authentication enrolment."

## Colour

- Set app screens on `bg` (pure black / paper white). Set the website on `web-bg` (#0a0a0a in dark so the sticky nav separates; white in light). Raise with `surface` → `surface-2` (dark: lighter greys; light: #F7F7F8 → #F0F0F3); put tiles and cards on `card` with a `card-border` hairline. In light mode, white cards read because they sit on `surface`/`surface-2` grounds.
- Outline anything interactive that has no fill (secondary buttons, inputs, checkboxes) with `border-control` — it holds 3:1 on every ground. `border`, `card-border` and `divider` are decorative structure and must never be the only cue that something is tappable.
- Body text in `fg`; secondary in `fg-muted` (≥7:1 in both themes). Keep `fg-muted-2` for tertiary hints or 24px+ text — it is 4.2:1 on dark `bg` and 3.5:1 on light. `fg-dim` is disabled only.
- Primary actions are **ink on the ground**: white-on-black in dark (`fg` fill, `bg` label), near-black on white in light.
- **Maps draw in the ground.** A range on a map (Cofferdam Maps and the Work card's copy of it) is one translucent disc in `bg`: white on the light map, black on the dark one, a 40% fill with an 85% edge, with no halo and no centre dot.
- **No colour of our own.** The brand has no swatch tokens: no Base palette, no Self teal (removed in tokens v9, decision 0104). `accent`, `accent-dim` and `accent-border` are ink (`fg`) and its alphas in both themes, and `identity` is ink (retired 2026-11-28, decision 0104): they stay as names only while cofferdam-app's last un-swept screens read them, then leave. New work never uses them; it reads `fg` and the neutral tokens. A design that seems to need a hue is proposed through `cofferdam-brand-update`, never drawn. One exception, the founder's (2026-12-08): the company bots' faces keep a colour each, Engineering Base Cerulean `#3c8aff`, Ops Base Green `#66c800`, Security Base Yellow `#ffd12f`, Marketing Base Red `#fc401f` (`bots` in `tokens/brand.json`, locked Base hexes and never a token, so no screen can borrow them).
- The app icon, the splash, the design-system cover, the GitHub banners and avatars and the X profile picture use the greyscale tile in both themes.
- In product UI the Base Square (chain badges, ChainLogo) is `chain-mark`: white on dark, black on light. Base's blue Square belongs only to Base's own lockups, if at all, and the rule "never Base Blue on a dark background" now matters only for Base's own artwork.
- `danger`, `warning` and `success` are the only status colours: an error or a destructive confirmation, a caution note, a completed state. Use them only for a real state, never as decoration or emphasis, and always with a word or icon. `info` is `fg-muted` (retired as a hue, decision 0104).
- Partners' logos keep their own colours (Base's marks, Self's, ZKPassport's, the USDC and BRS coins, X's mark): they are not ours (decision 0104, rule 4), and their colours are never borrowed for our own.

## Typography

- Set everything in **Geist** (`sans`); IDs, reference numbers and code in **Geist Mono** (`mono`). **Geist Serif** (`serif`, Regular only) sets two things and nothing else: a product's name beside the mark, in one lockup for every name, the mark's ink one cap height tall and 0.35 cap heights clear of the word, in one ink: Cofferdam Passport (the mark, then "Passport", on the Passport card; the founder, 2026-11-19) and Cofferdam Account (the mark, then "Account", on the recovery phrase sheet; the founder, 2026-11-27), the word in English in every language as a name; and two things on the website (the founder, 2026-11-23). First, one accent: the statement's verb, in italic, in the landing page's headline ("Work that *proves* itself.") and in the closing headline that repeats it, at the headline's size beside the bold sans. Second, the closing three sentences of the landing page's manifesto ("Why Cofferdam exists"), upright, at the manifesto's one reading size, one sentence a line: the face alone sets the conclusion apart from the argument above it. Geist Serif has no italic (Vercel ships a Regular and a variable font whose only axis is a shape axis), so the slant is the browser's, the upright letters inclined; replace it with a drawn italic if the family ever gains one. Never other body text, a whole heading, the wordmark, the docs or the app's own copy. On the website enable Geist's `ss01`, `cv01`, `cv11` stylistic sets on `body`.
- Use the scale as roles: `display` for the balance hero, `title` for onboarding and page headlines, `h1`/`h2` for section and card heads, `body` for copy, `body-muted` for secondary copy, `label` for buttons and chips, `caption` for metadata (never for a selling point or anything a reader must not miss: those take `body-muted` or larger), `eyebrow` (uppercase, 0.2em tracking) for website section labels. Two roles are the website's alone: `lead` (18/28 at 500) for the one paragraph under a page headline, from tablet width up, and `label-sm` (14/20 at 600) for the nav. On phones a card or step title under a section title takes `h2`, not `h1`, so the section title still leads.
- Build hierarchy with size and weight, never colour. Money always uses tabular figures; shorten long IDs in the middle, keeping the start and end (`CD-4821…09`).
- Website headlines may scale fluidly above `title`, and only through `--cd-headline-display-*` and `--cd-headline-title-*` (`tokens/brand.json` → `web.headlines`); they keep the role's weight and the negative tracking of `display`. Every other website text style reads its role from `--cd-text-<role>-*`; no component sets its own size.

## Shape and spacing

- Spacing runs on a 4px grid: `space-xxs` 2 → `space-huge` 64. Screen gutter and card padding `space-base`; gaps between cards `space-xl`; between sections `space-xxl`. Website sections pad `space-section` (96) on mobile and `space-section-lg` (128) from md up.
- Corners: small badges `radius-sm`, tiles and inputs `radius-lg`, cards and popovers `radius-xl`, sheets `radius-xxl`, buttons, status chips and the AI bar's chips `radius-pill`. The website's shadcn scale derives from `radius-web` (10px). Product UI never uses a hard rectangle.
- Prefer hairline borders to shadows, especially in dark. `shadow-card` lifts light-mode cards and the AI bar, its chips and its popover; `shadow-card-lg` raised cards, popovers and the chat's top sheet (iOS only, since an Android elevation there would paint over the bar). `shadow-fab` has no current user: Home dropped its floating action button (workspace decision 0024).
- Surfaces are **solid**, not glass, on the website (`surface`, `surface-strong` utilities). In the app, chrome over content may use the native glass material (Liquid Glass on iOS 26+, blur fallback elsewhere): the AI bar, its chips and its popover, never a content card. Glass never fades as a whole, because Liquid Glass under a fading ancestor is dropped and shows fully transparent; glass that comes and goes uses the material's own animation (`GlassSurface`).

## Logo

- The mark is **v5, the interlocking brackets**: two point-symmetric slanted brackets, A (top-left) and B (bottom-right), each a stem plus an arm with a folded-corner tone — the cofferdam's two sealed halves, linked but separate. 1024 viewBox, four pieces.
- **Single ink is the default.** In product chrome, nav, favicons, documents and anywhere the mark sits on a plain ground, use one colour: `fg`, or `cofferdam-mark-v5-white.svg` / `-black.svg`. The toned mark is for where the folded-corner depth should show.
- **Greyscale (mono):** `cofferdam-mark-v5-mono.svg` (`mark-mono-*`, dark greys) on white and light surfaces, the tinted/mono app icon and greyscale print; `-mono-on-dark.svg` (light greys) on black.
- **Toned (icon tile and splash):** `cofferdam-mark-v5-on-dark.svg` and `cofferdam-mark-v5.svg` carry the `mark-*` tones, which alias the greyscale `mark-mono-*` in both themes (decision 0104), so they are the same art as `-mono-on-dark.svg` and `-mono.svg`. The names stay for the icon, splash and lockup sources that read them.
- **Tone balance:** light falls from the top-left, so on dark grounds A is lighter than B and each arm lighter than its stem (on light grounds the greys invert: A darker) — but the range is deliberately tight. No face is pure white or black; the top bracket must never outshine the bottom one.
- **Clear space and size:** keep the 1024 canvas padding (about one-eighth of the size on every side). Single ink and the tile hold to 16px; the greyscale tones from 24px. Don't rotate, skew further, outline, add a glow, reorder the tones or separate the brackets.

### Lockups

- **Horizontal** (`cofferdam-lockup-horizontal-*.svg`) for nav, headers, footers and documents; **stacked** (`cofferdam-lockup-stacked-*.svg`) for title cards, store art and square spaces. Use the mark alone when the name is already on screen.
- The wordmark is "Cofferdam" in Geist 700 at -0.03em, outlined. Never retype it in live text or another weight.
- Geometry, in wordmark cap heights (C): horizontal mark 1.4C centred on the cap height, gap 0.5C; stacked mark 3.2C centred over the word, gap 0.6C; clear space 0.5C on every side (built into each file).
- Minimum: horizontal 34px tall (mark 20px); stacked 84px tall. Smaller than that, use the mark alone.
- Variants: `on-dark` (greyscale mark, white type), `on-light` (greyscale mark, `fg` type), `white`, `black`. Never put the statement inside the lockup; set it as text beside or below, outside the clear space.
- Regenerate marks and lockups with `python3 scripts/make-logos.py` whenever a mark token changes.

### App icon and splash

- **App icon:** the toned mark (ink about 70% of the tile) on the `splash-bg` ground with the `splash-gradient-from` → `splash-gradient-to` sweep (top-left to bottom-right), 22.5% corner, in the iOS/macOS 27 rounded-square glass style. It is the greyscale tile in both themes (`splash-bg` and its sweep from `tile-mono-from` to `tile-mono-to`): paper grey (#EBEBED) with dark greys in light, charcoal (#2D2E33, lifted so the tile separates from a black home screen) with a silver mark in dark; the tinted icon uses the same greys. `CofferdamMark tile` draws it on the web. The icon in `cofferdam-app` today is still Expo's placeholder — replace it with this.
- **Splash:** the mark draws itself piece by piece (A stem → A arm → B stem → B arm, one at a time), settles with a small pulse, holds until the app is ready, then fades in. See *Motion*.
- **Website intro:** the first home-page visit of a session replays the splash's draw and opens the page through the mark's square (about 1.3 s, skippable, never under Reduce Motion). See *Motion*, On the website.
- The previous coffer-and-seal mark is retired (`assets/logos/legacy/`). Don't use it in new work.
- **Built on Base:** use the approved Base lockup or Basemark (white on dark, black on light; Base's blue Square only in Base's own lockups, if at all) with the copy "Built on Base." Never type the Base wordmark in our font.
- **The AIs that connect to Cofferdam AI** (Claude, ChatGPT, Grok): each owner's own symbol from `assets/partners/` (`SOURCES.md` has the source and the terms each owner set), at the text's size, each in its own round chip, only where the page says those AIs connect to Cofferdam AI (`cofferdam.ai`'s "Connect your AI agent" pill). The chips may overlap at their rims as a stack (the founder, 2026-11-28), but a logo never covers another or touches it, so none reads as a new combined mark. Never recoloured or altered, never beside our mark as a lockup, never larger or more prominent than our name.
- **X:** the link to the company's account (`@cofferdamxyz`) uses X's own mark from `assets/partners/x/`, white on dark and black on light, at icon size beside or in place of the handle, with an accessible name that says where it goes. It is never recoloured, and never set beside our mark as if the two were partners.

## Imagery and texture

- Wallpapers are stone and fibre textures, square and centre-cropped so they survive any aspect ratio: **Obsidian, Carbon, Graphite** on dark; **Marble, Sand, Ice** on light; plus flat Pure Black / Paper White (the defaults).
- On the website, paint the texture as an `aria-hidden` layer behind content at `opacity-texture-dark` (0.5, Obsidian) or `opacity-texture-light` (0.4, Marble), faded with a mask. Never below 0.3 — the source art is low-contrast and disappears.
- No illustrations, mascots or emoji decoration. The one gradient in the brand is the icon/splash ground's grey sweep (`splash-gradient-from` → `splash-gradient-to`); nothing else gets one. Product footage and real app captures carry the story: screen recordings of the app on a seeded demo account, never stock, rendered phones or people (`sections/5-footage.md`).

## Iconography

- **Lucide** line icons: single weight, 2px rounded stroke, 24px grid, monochrome (`fg` / `fg-muted`). Rounded terminals echo the mark's soft corners.
- An icon never changes hue for a state: verified, active or selected sit in an ink fill with the glyph in the ground's colour (the verified disc), or stay `fg` beside a word. Container glyphs (documents, cards) stay square-cornered.
- Every icon-only control has a label; tap targets are at least 44px.

## Voice

- Write like a knowledgeable friend, not a bank: brief, active, direct, optimistic but real. Two short sentences beat one long one.
- Say "use", not "utilize"; "Sending your payment.", not "Your transaction is being processed."
- **Zero crypto jargon, on every surface** — app, website, store listings, notifications, support replies. No "crypto", "blockchain", "web3", "wallet", "token", "on-chain", "gas", "stablecoin", "seed phrase", "address" (for an account), "deploy". Say "your account", "payment", "the money is locked before you accept", "signed off". Two exceptions: the partner credit "Built on Base." with Base's own logo, and the developer docs and the engineering blog, which are technical writing for developers and their coding agents and use the technical words (the founder, 2026-11-23). Everything a worker, a hirer or a company reads stays under the rule.
- Never call Cofferdam a bank, never imply a return, never say "deposit", "savings account", "APY" or "guaranteed". Never imply Cofferdam holds people's money. Never overstate verification ("optional, but it unlocks more").
- Every number traces to a source document. No invented metrics, user counts or dates.
- One emoji at most, rarely. Times as `7am ET`; versions as `v2.6.4`.

## Accessibility

- Text holds 4.5:1 on the ground its token names, in both themes (3:1 for 24px+ text, icons, control borders, focus rings). The build enforces it, including `border-control` at 3:1 on `bg`, `card` and `surface-2`. Known source exceptions, flagged in their token notes: `fg-muted-2`, light `warning`, light `success`.
- Every state is ink (`fg`) on the ground, far above 4.5:1 in both themes; there is no picker and no hue to check.
- Status never relies on colour alone. Honour Reduce Motion: hero transitions fall back to a `fast` cross-fade.

## Not synced

- Components are **hand-written web renditions** of the React Native kit in cofferdam-app (`src/components/ui/`): Button, StatusChip, Avatar, ChainLogo, BottomChip, GlassSurface, plus CofferdamMark (v5) and a web replay of the launch Splash. Not carried over: Icon (use Lucide directly), Numpad, TxSpinner, AppBackground, SelfLogo, NativeMenu (the platform's own menu: SwiftUI on iOS, Compose on Android), and the site's shadcn Button.
- Fonts here are the Latin-subset woff2 files the website ships; native platforms cannot load woff2, so cofferdam-app embeds the Google Fonts static TTFs (400–700) from `@expo-google-fonts/geist` and `@expo-google-fonts/geist-mono` through the `expo-font` plugin, under the family names `Geist` and `Geist Mono` the generated `type` styles reference. Geist Serif is not on Google Fonts: its Regular comes from Vercel's `geist` package (1.9.2, OFL 1.1) as woff2, and cofferdam-app embeds the TTF decompressed from that same file, family `Geist Serif`. Full-charset files are pending.
- The Base Brand Guidelines PDF stays in cofferdam-app.
