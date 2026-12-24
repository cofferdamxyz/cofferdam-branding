# Changelog

## 2026-12-24 — generated output stamped with its source

- The tokens v10 commit built `dist/` before it was committed, so the generated files said "uncommitted" and `dist/source.json` still named the previous revision. Rebuilt from the committed inputs; no brand input changed.

## 2026-12-23 — a lighter dark tile and a silver mark (tokens v10)

- The greyscale tile is a little lighter in dark and its mark is silver: `tile-mono-from` #35363B and `tile-mono-to` #26272B (they were #26272C and #141518), `splash-bg` #2D2E33, the tile's middle (it was #1C1D21), and `mark-mono-a-arm` #F2F2F4, `mark-mono-a-stem` #E0E0E4, `mark-mono-b-arm` #C6C6CC, `mark-mono-b-stem` #B0B0B7 (they were #DEDEE2, #C4C4CA, #9A9AA1 and #82828A). The founder asked for it on the app icon: on a dark home screen the tile read as black and the mark as dull. Light values are unchanged. `motion/splash/` and the generated logos follow; the brand is still monochrome (decision 0104).
- Re-rendered in these tones: the dark GitHub avatars and profile banner, the dark desktop tile wallpapers, the dark Slack emoji, the icon preview, the splash keyframes and both splash videos and the GIF, and the bots' faces on the new ground (`scripts/render-bots/avatar.html`). `cofferdam-mark-v5-on-dark.svg`, the geometry the renderers read, has its four fills retoned. The light splash video and GIF still showed the blue ground retired by decision 0104; they are greyscale now.
- Housekeeping: `assets/README.md` opens with "Find it fast", one row per need and the file to take, and gains the folders it left out (`logos/lockups/`, `logos/lockkeeper/`, `github/`, three partners). The README lists every render script and how to run them with `uv` and nothing installed; `cofferdam-brand-update` names the renders a tile or mark change needs.
- `cofferdam-brand-sync` now says how the app icon's `icon.json` must carry its dark tones: a default entry and a dark entry with no plain `fill`, or Icon Composer ignores them.

## 2026-12-23 — the development pipeline article

- `social/articles/development-pipeline/` holds the X Article and the thread for the blog post "Our development pipeline, hop by hop": `article.md`, `launch-post.md` (seven posts), `publish.py` (Lockkeeper's, with a copy button for each post of the thread) and `render.py`, which draws the cover (1500x600 at 2x, X's 5:2; the obsidian stone, the white lockup, "Hop by hop." in Geist 700, the connector's key exchange in Geist Mono on the right) and three diagrams (the connections, what was checked and what was not, a development build). A heavy line or a lighter card means a hybrid key exchange checked on that session, and nothing else does: the server's tunnel connector and the Tailscale sessions of one laptop and two phones. The test iPhone's request to one endpoint is drawn as an offer, and SSH's own key exchange as not measured. `render.py` drops the relative `@font-face` lines of `dist/tokens.css`, which fail from an article's folder and could leave a picture without its text. The cover and two of the diagrams reach `cofferdam-pages` as `public/blog/development-pipeline/*.webp`. No token or asset of the brand changed; nothing to sync.

## 2026-12-19 — generated branding refresh

- Refresh the motion guide and preserve the source revision across generated-only commits. No brand inputs changed.

## 2026-12-14 — the Slack emoji

- `scripts/render-slack.py` draws the Slack workspace emoji `:cofferdam:` from the current tokens and the v5 geometry: `assets/social/slack-emoji-light.png`, the light greyscale icon tile on a rounded square with transparent corners, 128×128 and about 7 KB (Slack asks for a square under 128 KB), the one to upload since it matches the workspace icon and holds in both Slack themes, and `slack-emoji-dark.png`, the dark tile. The mark sits as on the GitHub avatars, with the tile's edge (`chain-tile-edge`) as a hairline. Pillow, not Playwright: the art is a gradient and four polygons, drawn at 1024 and downsampled. `brand/asset-groups/Social.md`, `assets/README.md` and the README list it. No token changed; nothing to sync; upload by hand in Slack's Customize workspace, Emoji.

## 2026-12-14 — the White Circle Halo entry's showcase picture

- `social/posts/white-circle-halo/render.py` draws `models-and-cobra.png` for the entry's post on Discord and X: the X cover's layout (1600x900 at 2x, the stone fading left, the lockup, a Geist 700 headline, the Geist Mono foot line) with three columns of words, the retriever, System One and COBRA, each with its one figure from the write-up. Words on the stone, nothing drawn; COBRA's emblem in its own colours beside its name (workspace decision 0132 ruling 9). No token or asset changed; nothing to sync.

## 2026-12-14 — covers for the System One and COBRA articles

- `social/articles/system-one/render.py` and `social/articles/cobra/render.py` draw the two articles' covers in the XMTP and Lockkeeper articles' shape (1500x600 at 2x, X's 5:2; the obsidian stone fading left, the white lockup top left, a Geist 700 headline, `cofferdam.xyz` bottom left), every word the post's. System One has no mark, so its right side is the post's headline result in Geist Mono (0.558 → 0.739 on 37,145 held-out questions). COBRA's right side is COBRA's own emblem in its own colours, copied verbatim from `cofferdamxyz/cobra` at 07277c0 (`cobra-emblem.svg`): COBRA's identity sits outside the monochrome rule (workspace decision 0132 ruling 9), the one coloured thing on the cover. COBRA also gets `00-cover-pt-br.png` for its Brazilian Portuguese post on the site. The covers reach `cofferdam-pages` as `public/blog/<slug>/cover.webp` (2400x960). No token or asset of the brand changed; nothing to sync.

## 2026-12-13 — the X Articles skill

- New `.claude/skills/cofferdam-x-articles` (the founder, 2026-12-13, for the company Grok Bot, workspace decision 0097): an X Article carries a published blog post to X from the source an approved brief names, `social/articles/<slug>/article.md`, and nothing else; no new text, facts, links or pictures. It maps the Markdown to X's draft Article blocks (read on docs.x.com 2026-12-13: `header-two`, lists, `blockquote`, `bold`/`italic`, `link` and `post` entities, code and tables in a `markdown` entity, no inline code style), keeps the `[image: …]` markers and uploads nothing unless the account owner asks, reports differences instead of the text, and saves a draft only on the owner's word in its chat, never publishing. The house rule (the pattern, never our deployment) is restated.
- `.claude/skills/cofferdam-design`, section 4: one line pointing articles at the new skill. `AGENTS.md` lists it. No token or asset changed; nothing to sync.

## 2026-12-09 — pictures and clips for X in the design skill

- `.claude/skills/cofferdam-design`: a section on pictures and clips for X (the founder, 2026-12-09, after the Marketing bot's first brief went through the company Grok Bot, workspace decision 0097). They are built from this repository, never generated: the X cover's layout of `social/x-thread-end.html` and the article covers (1600×900, dark, the Obsidian stone fading left, the white horizontal lockup top left, a Geist 700 headline, the Geist Mono foot line with `cofferdam.xyz` and `@cofferdamxyz`), words on the stone and nothing drawn, and a clip as the same layout in motion. A check line follows. No token or asset changed; nothing to sync.

## 2026-12-08 — the bots' faces keep their colours

- The founder, 2026-12-08: the bots' faces "need color", the one exception to the monochrome brand (decision 0104). `tokens/brand.json` `bots`: Engineering Base Cerulean `#3c8aff` (Base's blue that holds on dark; Base Blue `#0000ff` reads 2.4:1 there), Ops Base Green `#66c800`, Security Base Yellow `#ffd12f`, Marketing Base Red `#fc401f`, trims `fg` (white) as before. The shell is a locked Base hex, not a token: no swatch token comes back, so no screen can read these colours.
- `scripts/build.mjs`: a bot's shell must be one of the Base palette's locked hexes (the build lists them and fails on any other); the trim still names a token. `dist/bots/bot-looks.generated.ts` and `dist/brand.resolved.json` carry the new colours; the other outputs change only their source commit.
- `assets/github/bot-*.png` re-rendered with `scripts/render-bots/render.sh` (all 16, every bot's states and its transparent App logo). Upload each `bot-<bot>-idle-transparent.png` to its GitHub App by hand (coworkers `DEPLOYMENT.md`).
- `brand/README.md` names the exception; `brand/asset-groups/GitHub.md` and the renderer's header follow. Synced into coworkers (`--only=coworkers`).

## 2026-12-08 — the website's `--brand` resolves again

- `scripts/build.mjs`, `brandFor`: `dist/pages/brand.generated.css` wrote `--brand: var(--fg)` since the monochrome turn (decision 0104), but that sheet declares only `--cd-*` names, so `--brand` computed empty on the website (its focus outline and `--color-brand`). It now writes `var(--cd-fg)` in `:root` and `.dark`. `dist/tokens.css` keeps the bare `--fg`, which it declares; no other output referenced the missing name. Sync `--only=pages` (coworkers worked around it in 4f876a9).

## 2026-12-03 — desktop wallpapers

- New `assets/desktop/`: two monochrome desktop wallpapers in dark and light, at 5120×2880 and 3456×2234. **Tile** is the greyscale icon tile's sweep (`tile-mono-*`) with the greyscale mark (`mark-mono-*`) in the middle; **Ink** is the plain ground (`bg`) with the single-ink mark (`fg`). Picked by the founder from four directions (tile, edge, stone, ink).
- `scripts/render-desktop.py` renders them from `dist/brand.resolved.json` and the v5 geometry, all vector; the asset group `brand/asset-groups/Desktop.md` reaches the Design System through the build.
- No token value changed; nothing to sync.

## 2026-12-02 — the X Article for the Lockkeeper post

- `social/articles/lockkeeper/`: the article from the blog post `cofferdam.xyz/blog/lockkeeper`, its launch post, a 5:2 cover in the XMTP article's shape with Lockkeeper's white mark, and Lockkeeper's four README diagrams rendered again at 3200x2400 (`render.py` imports `social/diagrams/lockkeeper/render.py`); `publish.py` writes `paste.html` for X's editor. Not yet on X.

## 2026-11-28 — the Connect pill can be dismissed

- `brand/sections/2-motion.md`: on hover or focus a round dismiss button fades in beside the `cofferdam.ai` pill, which slides left to stay centred; dismissed, the pill fades out (the founder, 2026-11-28, after Cloudflare's pill).

## 2026-11-28 — the Connect pill: a static label and a drawn outline

- `brand/sections/2-motion.md`: the `cofferdam.ai` pill's label is static ("Onboard your agent to Cofferdam") and its outline draws itself once on arrival, as the mark does in the splash, turning ink on hover; the typing is gone, and with it the Geist Mono note in `brand/README.md` (the founder, 2026-11-28).

## 2026-11-28 — the Connect pill: Geist Mono, and only the button moves

- `brand/README.md`, Typography: the `cofferdam.ai` pill's typed label is Geist Mono, not Geist Serif (Geist Serif's third website use is withdrawn); `brand/sections/2-motion.md`: only the button moves (the typing, the press, the copy); its partner marks stand still in their stack (the founder, 2026-11-28).

## 2026-11-28 — the Connect pill types its phrases in Geist Serif

- `brand/README.md`, Typography: Geist Serif's third website use, the `cofferdam.ai` pill's typed label; `brand/sections/2-motion.md`: the typing loop and its Reduce Motion fallback, and the stack spreading while the pointer is anywhere on the pill (no lift of a single chip), the founder, 2026-11-28.

## 2026-11-28 — the Connect pill's marks as a stack

- `brand/README.md`, `assets/partners/SOURCES.md`: the three AI marks may sit in round chips that overlap at their rims (the founder, 2026-11-28), never a logo over another; `brand/sections/2-motion.md`: the stack spreads under the pointer and the chip under it comes to the front and lifts.

## 2026-11-28 — the Connect pill's motion

- `brand/sections/2-motion.md`, On the website and Reduce Motion: the `cofferdam.ai` "Connect your AI agent" pill moves in the splash's rhythm (its marks arrive one at a time, fan apart on hover, and a drawn check on copy), CSS only (the founder, 2026-11-28). Built in cofferdam-pages.

## 2026-11-28 — the AIs that connect to Cofferdam AI: Claude, ChatGPT, Grok

- `assets/partners/claude/`, `openai/`, `grok/`: each owner's symbol, byte for byte, on black and on white (Claude's one terracotta spark for both); sources, hashes and the owners' terms in `assets/partners/SOURCES.md`. The founder accepted OpenAI's and SpaceXSI's marks usage terms on 2026-11-28; Anthropic's kit carries none.
- `brand/README.md`, Logo: how the three marks may appear (the `cofferdam.ai` "Connect your AI" pill).
- `scripts/sync.mjs`: the three folders sync to cofferdam-pages `public/partners/`.

## 2026-11-28 — a sync target for cofferdam-web

- `scripts/sync.mjs`: a `web` target for `cofferdam-web` (workspace decision 0106 rule 20, the founder: one design language for `cofferdam.xyz` and Cofferdam AI's console). It writes into `packages/ui/src/brand/` the website's sheet (`dist/pages/brand.generated.css`), every face from `fonts/` with Geist Serif's OFL licence, the v5 marks and the horizontal lockups. Until now that repository copied them by hand. `--only=web --write`, local, as for the bots fork; `--web=<path>` points it at a worktree. No token changed. The `cofferdam-brand-sync` skill lists the target.

## 2026-11-28 — the console opens light; the app follows the system

- `brand/README.md`, Principles: `app.cofferdam.ai` (the Cofferdam AI console) opens light like `cofferdam.ai`, and only the Cofferdam app follows the phone's system scheme; the person can change it everywhere (the founder, 2026-11-28). `web-bg`'s note names the console. No token value changes.
- Consumers: cofferdam-web's console sets its own default (branch `console-local`); cofferdam-app still opens dark until its default moves to the system scheme (workspace `docs/app/design.md`, Light mode).

## 2026-11-28 — each website opens in its own theme

- `brand/README.md`, Principles: `cofferdam.xyz` opens dark and `cofferdam.ai` (Cofferdam AI) opens light (the founder, 2026-11-28); neither follows the system, both keep the switch, and the pick is kept per domain. `web-bg`'s note names both sites. No token value changes.
- Consumers: cofferdam-pages sets each domain's default itself (branch `cofferdam-ai-site`, `c4a9692`); nothing to sync.

## 2026-11-28 — the brand is monochrome (tokens v9, brand v9)

- Workspace decision 0104, questions 1 and 2 ruled by the founder: "abandoning accent colors in favor of monochrome, no more Base colors, Cerulean, Self green", with the tokens pointed at ink and all artwork monochrome.
- Tokens: `accent`, `accent-dim`, `accent-border` and `identity` are ink (`fg` and its alphas) in both themes, kept as names only while cofferdam-app's un-swept screens read them; `info` is `fg-muted`. The eight Base swatches (`base-blue` … `base-pink`) and `self-teal` are removed: the app's `palette` export is empty and the website CSS emits no `--base-*` or `--self-teal`. `chain-tile*` are neutral greys.
- `brand.json`: the accent options are one Ink option per scheme (`ink`, `ink-light`), and the defaults point at them, so a stored Cerulean falls back to Ink. The website's `--brand` (its focus ring) is ink. The bots' face colours are greys (`mark-mono-*`) with `fg` trims.
- Artwork: the app icon and launch splash are the greyscale tile (`splash-bg` #1C1D21 / #EBEBED, `splash-gradient-*` = `tile-mono-*`, the `mark-*` tones = `mark-mono-*`). `motion/splash/` follows (`cofferdamMark.ts`, `CofferdamSplash.tsx`, `app.json.snippet`); the toned mark files and the on-dark lockups carry the grey tones; the GitHub enterprise avatars, the X profile picture and the icon previews are re-rendered.
- The Christmas example changes copy and artwork, never colour. `scripts/make-logos.py` resolves token aliases.
- The brand book, its sections, the asset pages, the component readmes and the brand skills describe monochrome.
- Not yet re-rendered: the splash preview videos and keyframes (`python3 scripts/render-previews.py` needs ffmpeg) and the bots' pictures (`scripts/render-bots/render.sh` needs esbuild in the coworkers fork).
- Consumers: cofferdam-app and cofferdam-pages need the sync; the app's new icon and native splash also need a prebuild and a rebuild.

## 2026-11-27 — the website's phone in three.js; no push-in; shorter loops

- `brand/sections/5-footage.md`, On the page: the films play on a plain phone the site draws in three.js (cofferdam-pages `PhoneStage`), on a studio stage, pale in light and near black in dark; as the page scrolls the camera moves in towards the screen and the phone turns to face it (the founder, 2026-11-27, after Bleap's films). The flat device frame and its tilt are gone. Edit: the push-in is set aside, nothing zooms inside the screen. What we film: the hero is the map opening on the live listing (the founder: "the biggest selling point"), Open to work the Work Profile and the job history, AI chat's reply shown by about 5 s.
- `tokens/brand.json` `web.video.loop.duration`: 10,000 ms (was 15,000), at most three vignettes, so a loop's proof moment shows within 5 s; Open to work runs 9 s in two.
- `brand/sections/2-motion.md`, On the website: the scroll moves the camera and the 3D phone, with a slow idle sway that stops when the film is paused, in place of the tilt.

## 2026-11-27 — website footage in the Pixel's shape, and one push-in

- `tokens/brand.json` `web.video`: the master is the Pixel 10's screen, 1080 × 2424, and the delivery half of it, 540 × 1212 (was the iPhone's 1179 × 2556 and 590 × 1278): the founder chose on 2026-11-27 to record the website's films on the Pixel, driven from the Mac, and to reshape the site's device frame rather than crop the films. `--cd-video-aspect` follows.
- `brand/sections/2-motion.md`, On the website: the phone settles from a slight tilt (12°, 9°, 2° at most) and the scroll drift to flat as it scrolls into view, the founder's second borrowing from Bleap (cofferdam-pages `device-tilt`).
- `brand/sections/5-footage.md`: capture on the Pixel (`cofferdam-footage`'s `yarn take`, Android's demo status bar, a made-up person and a test location); the edit allows one slow push-in per film onto its proof moment, at most 1.25×, the founder's one borrowing from Bleap's films; Open to work shows the listing going live and the CV's job history, not a funded job arriving, which is not built; AI chat names what the assistant understood.

## 2026-11-27 — Cofferdam Account, the second name beside the mark

- `brand/README.md`, Typography: Geist Serif's lockup sets a product's name beside the mark, now two: Cofferdam Passport and Cofferdam Account (the founder, 2026-11-27: "Cofferdam (logo) Account", in the Passport's style, so the brand reads the same). The lockup's measures are written down: the mark's ink one cap height tall, 0.35 cap heights clear of the word, one ink; the word stays English in every language, as a name. `fonts/README.md` and the build's note on `fonts.serif` say the same. No token changed.

## 2026-11-26 — USDC from Circle's brand kit

- `assets/coins/usdc.svg` is Circle's official Token Logo from its brand kit (`usdc.zip`, `Token Logo/USDC Token.svg`); the file nora.finance serves is the same bytes, so nothing in it changed (the founder, 2026-11-26: "Use Circle's official USDC logo instead"). `assets/coins/SOURCES.md` names Circle's kit as the source and sums up its Brand Use Policy: no modification, nothing superimposed, the clear zone and the 32px minimum, and its clause against commercial use. The website shows the two coins overlapping (the founder, 2026-11-26), which the sources note records against Circle's no-superimposition rule, open with the commercial-use clause.

## 2026-11-26 — the USDC and BRS coins

- New `assets/coins/`: `usdc.svg` (nora.finance's file, byte for byte) and `brs.svg` (the BRS coin from nora.finance's landing page, Nora's five paths and colours in one file, since Nora publishes no static file) (the founder, 2026-11-26: "the logos for USDC and BRS (take from nora.finance)"). Sources and how `brs.svg` was put together are in `assets/coins/SOURCES.md`.
- `scripts/sync.mjs` copies both to `cofferdam-pages/public/coins/`, where the landing page's hero names the coins beside the fee. `assets/README.md` lists them. No token changed.

## 2026-11-26 — X's mark, for the link to the company's account

- New `assets/partners/x/`: X's own files from its brand toolkit (`x-logo.zip`), byte for byte, under this folder's names: `x-logo-on-black.svg` (the white mark, the only vector X ships) and `x-logo-on-white.png` (the black mark) (the founder, 2026-11-26: "Add X logo to cofferdam-branding and wire it"). Source, the archive's hash and X's terms are in `assets/partners/SOURCES.md`.
- `brand/README.md`, Logo: the mark is for one use, the link to `@cofferdamxyz`, white on dark and black on light, never recoloured and never as a partnership.
- `scripts/sync.mjs` copies the two files to `cofferdam-pages/public/partners/x/`. `assets/README.md` lists them. No token changed; the Design System's Partners group is as it was (it holds Base and Self only).

## 2026-11-26 — the thread's closing picture loses its sentence

- `social/x-thread-end.html`, `assets/social/x-thread-end.png`: the sentence under the statement ("The money is set aside before the job starts…") is gone (the founder, 2026-11-26: "not needed"; "Yes, remove it"). The picture is the lockup, "End of thread", the statement and the two addresses; the statement is a little larger (148px on the 1600 canvas) and centred in the space the sentence left.

## 2026-11-26 — the thread's closing picture says "End of thread"

- `social/x-thread-end.html`, `assets/social/x-thread-end.png`: the line "End of thread" sits above the statement, in the eyebrow role (uppercase, 0.2em tracking), white and large enough to read in a timeline (the founder, 2026-11-26: "we need to add end of thread text somewhere in it"). The block moved up to make room; nothing else changed.

## 2026-11-26 — a picture that closes a thread on X

- New `assets/social/x-thread-end.png` (3200×1800, 16:9) from the template `social/x-thread-end.html`: the brand statement as the sign-off on the Obsidian stone, the single-ink lockup, one sentence that says what Cofferdam is (the brand README's first, cut to its second half), and `cofferdam.xyz` and `@cofferdamxyz` in Geist Mono (the founder, 2026-11-26: "Create the end of thread picture for X based off our branding"). It takes the article cover's layout and names no post, so one picture closes every thread. Dark only, no accent, no token changed.
- `scripts/render-social.py` renders it at 2x, renders only the pictures named on its command line, and falls back to the installed Chrome when Playwright's own browser is not downloaded. The header and the profile picture were not re-rendered.
- `brand/asset-groups/Social.md`, `assets/README.md` and `README.md` describe it. The Design System artifact's Social group does not hold the file yet: that takes a republish.
- `social/articles/xmtp-on-cloudflare/`: `article.md` and `launch-post.md` record that the article was published on 2026-11-26, with its post's link.

## 2026-11-26 — the XMTP article's edit sheet removed

- `social/articles/xmtp-on-cloudflare/edit.html` is gone: the founder made its two edits in X's editor ("Done, you can remove the Edit html now"). The sheet is for one sitting, so `.gitignore` now keeps any later one out of the repository; `publish.py --since` still writes it. `article.md`'s header records the commit the text on X matches (`53d9f66`), which is the one to give `--since` next time.

## 2026-11-26 — the XMTP article gains "In short", and an edit sheet for an article already on X

- `social/articles/xmtp-on-cloudflare/article.md`: a section "In short" opens the body, four sentences in plain words for a reader who is not an engineer (the founder, 2026-11-26: "Update the X article as well"). They are the site post's `summary`, which `cofferdam-pages` shows in a box above the contents list; change both together. `paste.html` regenerated.
- `publish.py --since <commit>` also writes `edit.html`: what changed in `article.md` since that commit, as edits to make by hand in X's editor, each with where it goes, what to delete and a button that copies the new text as rich text. `edit.html` here is against the first draft (`1a8fdf3`): two edits, the summary at the top and the new ending.

## 2026-11-26 — the XMTP article's ending, rewritten for an engineer

- `social/articles/xmtp-on-cloudflare/article.md`: the two-line closing section "The shape" gives way to three (the founder, 2026-11-26: "This ending is not very good, imagine you were an engineer reading"). "What each part can see" lists every part with what it sees and keeps; "What a blind server does not give you" says what an operator can still observe (from XMTP's own security page, linked), which records are permanent, and that inbound TCP is a beta; "Where to start" gives a build order. Every statement is one the article already makes or XMTP's page does. `paste.html` regenerated. The site's copy in `cofferdam-pages` carries the same text.

## 2026-11-26 — the bots' faces in the bots app, and a face for Marketing

- New `bots` in `tokens/brand.json`: each company bot's head (Engineering rectangle, shell `accent`, trim `mark-a-stem`; Security hexagon, shell `mark-mono-a-stem`, trim `accent`; Ops square, shell `base-tan`, trim `accent`; Marketing circle, shell `base-pink`, trim `accent`), colours read from the base tokens in the dark theme, in both themes and every season, as a logo is. The first three are the GitHub pictures' looks of 2026-11-03 and 2026-11-04, until now written only in `render.sh`. The bots app still drew upstream's hub-assigned looks (Ops a green hexagon, Security a coral circle, Engineering a navy rectangle), off the Base palette; the founder asked on 2026-11-25 for the app to match the brand.
- The build validates them (a shape robot-heads draws, one shape per bot, known tokens), adds them to `dist/brand.resolved.json` as `bots`, and writes `dist/bots/bot-looks.generated.ts`, which `scripts/sync.mjs` copies to `coworkers/src/cofferdam/brand/`.
- `scripts/render-bots/render.sh` reads each bot's look from `dist/brand.resolved.json` instead of its own table, takes `marketing`, and takes `COWORKERS=` for the folder whose `node_modules` it bundles from. Re-rendering the other three bots' idle pictures gives identical bytes.
- New `assets/github/bot-marketing-{idle,working,happy}.png` and `bot-marketing-idle-transparent.png`: Marketing's GitHub App picture, Base Pink (`#fea8cd`) the founder's pick, for when the Marketing bot exists (the app runs three preset bots today).
- No token value changed.

## 2026-11-25 — a mark for Lockkeeper

- New `assets/logos/lockkeeper/`: the mark and a horizontal lockup for `cofferdamxyz/lockkeeper`, each in white and in black, drawn on 2026-11-23 and accepted by the founder on 2026-11-25. The mark is a lock chamber: an L (one wall and the floor) holding one bar, the water level. It is drawn in the Cofferdam mark's vocabulary (one heavy stroke of 152 on the 1024 canvas, outer corners at 50, the stems' 10° lean) and is single ink only: Lockkeeper is a tool of Cofferdam's, not a second brand, so it has no toned or colour version, and where the two marks appear together the Cofferdam mark is the one that carries tone.
- `scripts/make-lockkeeper-logo.py` writes the four SVGs; curves are polygons, as in the Cofferdam mark, and the lockup follows the Cofferdam lockup's rules through `make-logos.py`'s wordmark (Geist 700 at -0.03em, mark 1.4 cap heights, gap and clear space 0.5). `preview.png` and the four `*-on-black.png` / `*-on-white.png` files are renders of those SVGs for places that take no SVG.
- No token, guideline or generated output changed: the mark is not part of the Design System, and `dist/` is as it was. Lockkeeper's monitor page draws the same two polygons inline.

## 2026-11-23 — diagrams for Lockkeeper's README, with the article's builder

- New `social/diagrams/lockkeeper/`: `render.py` and four 4:3 diagrams at 2400×1800 for the README of `cofferdamxyz/lockkeeper` (at a glance, one session from start to landing, how it knows what is in flight, from open pull requests to advice). The article's rules hold: dark only, greyscale, the only colour in the logos, the single-ink lockup bottom left. One thing is marked wherever it appears, by a heavy white line or a lighter card: Lockkeeper's only write to GitHub, the advice comment. The PNGs are copied byte for byte into `lockkeeper/docs/diagrams/`; the text follows `lockkeeper/DESIGN.md`.
- The builder is the XMTP article's, imported from `social/articles/xmtp-on-cloudflare/`. Two changes there let another diagram set use it, with the article's own output unchanged: `stack.ICON_DIRS` (a set appends its icon folder) and a legend line and footer a caller can set on `stack.canvas` and `render.frame`.
- Icons (`social/diagrams/lockkeeper/icons/manifest.json`): GitHub's mark, copied byte for byte from the Cloudflare OS upstream checkout, never recoloured; lucide's `terminal` (ISC) with the stroke of the article's bell. The Cloudflare and Workers logos are the article's.

## 2026-11-23 — developer docs are the exception to zero jargon

- `brand/README.md`, Voice: the developer docs and the engineering blog use the technical words (passkey, escrow, on-chain, chain id); the founder, 2026-11-23, workspace decision 0094 question 6. The app, the landing pages, store listings, notifications and support replies stay under the rule. No token changed.

## 2026-11-23 — the Built with strip is a film strip

- `brand/sections/2-motion.md`: the founder chose the film-strip look for the website's Built with loop over a plain row of logos: each logo in a frame on a `surface-2` band, with sprocket holes punched through to the page ground, small squares with soft corners after the Square. Monochrome and hairlines; the motion is unchanged. No token or file changed.

## 2026-11-23 — the website's "Built with" marks, and the strip moves

- New `assets/partners/zkpassport/`, `planetscale/`, `xmtp/`, `expo/` and `nextjs/`: each owner's own logo for dark and light grounds, byte for byte, renamed to `-on-black` / `-on-white`; `assets/partners/SOURCES.md` records where each came from and what its owner's terms say. XMTP is its "Secured by XMTP" badge (its plain lockup exists in black only, and XMTP asks integrations to use the badge); Expo's white wordmark is its PNG, the only white file Expo ships. Google DeepMind has no public kit and Google's rules keep its logo off a non-partner's page.
- `scripts/sync.mjs`: the pages target copies those files into `cofferdam-pages/public/partners/`.
- `brand/sections/2-motion.md`: the website may move one more thing, the Built with strip, a continuous right-to-left loop that pauses on hover or focus and stands still under Reduce Motion (the founder, 2026-11-23).

## 2026-11-23 — on the website, colour is kept for actions

- `brand/README.md` (Principles) and `brand/sections/1-accents-and-wallpapers.md`: the website is monochrome and keeps the accent for where the reader acts, focus today (the founder, 2026-11-23: "we reserve the colors for certain actions"). The sample CV's "Proven" ticks and "Verified human" chip, which were the site's accent, are now `fg` with a word and an icon, and the developers' scene uses the single-ink mark instead of the dark colour tones. The app's rule (the accent marks proof) is unchanged. No token or file changed.

## 2026-11-23 — Geist Serif sets the manifesto's closing on the website

- `brand/README.md`: the website's second use of Geist Serif is the closing three sentences of the landing page's manifesto ("Why Cofferdam exists"), upright, at the manifesto's one reading size, one sentence a line (the founder, 2026-11-23: every line of the manifesto at the same size, the last part in the serif). The headline accent stays as it was. No token or file changed.

## 2026-11-23 — the website's serif accent is italic, in two headlines

- `brand/README.md`: the accent word is set in italic and appears twice, in the landing headline and in the closing headline that repeats the statement (the founder, 2026-11-23, replacing the same day's "one accent, upright"). Geist Serif has no italic: `geist` 1.9.2 ships Regular, three shape variants and a variable font whose only axis is `ELSH`, so the slant is the browser's synthesis. No token or file changed.

## 2026-11-23 — Geist Serif gets one accent on the website

- `brand/README.md`: Geist Serif now sets two things, the credential's name beside the mark and one word of the landing page's headline ("Work that *proves* itself."), after bleap.finance's two-face headlines (the founder, 2026-11-23). One accent on the whole site, Regular and upright; the 2026-11-19 rule kept it off the website altogether.
- `scripts/sync.mjs`: the pages target copies `fonts/GeistSerif-Regular.woff2` and `GeistSerif-OFL.txt` into `cofferdam-pages/public/fonts/`, since Google Fonts does not serve the face. No token changed.

## 2026-11-23 — two website type roles, and where captions stop

- New type styles in `tokens/tokens.json` (tokens v8): `lead`, 18/28 at 500, for the one paragraph under a page headline on the website from tablet width up; `label-sm`, 14/20 at 600, for the website's nav (its links, menus and button). Both sizes were already on the landing page as one-offs outside the scale; a type critique of the page found them and the founder said to settle them in the brand. `lead` was drawn at a 1.63 line height and is now 28px.
- `brand/README.md`: `caption` is for metadata, never for a selling point; on phones a card or step title under a section title takes `h2` so the section title leads.
- The app's generated `type` gains the two keys and uses neither. The web sheet gains `--cd-text-lead-*` and `--cd-text-label-sm-*`.

## 2026-11-23 — the first X Article: private messaging on Cloudflare

- New `social/articles/xmtp-on-cloudflare/`: `article.md` (the draft, with each image's alt text), the cover `00-cover.png` (3000×1200, 5:2) and five diagrams at 3200×2400, 4:3 so a phone gives them room. Dark only and greyscale: the only colour is in the logos, and a heavy white line marks bytes carried without being read.
- `render.py` and `stack.py` draw the cover and diagrams from `dist/tokens.css` and the brand fonts, with the installed Chrome through Playwright. Diagrams 1 and 2 put logos on white tiles; Cofferdam's tile is `assets/github/avatar-cofferdamdev-light.svg`. The third-party logos are in `icons/`, copied verbatim, with their sources in `icons/manifest.json`.
- `publish.py` (standard library only) writes `paste.html`, a page to copy from for X's editor: the title, the body as rich text with a marker where each diagram and code sample goes, each sample's code for the editor's Insert, Code, the alt texts, and `launch-post.md`'s post. It refuses a code line over 60 columns.
- House rule for public engineering posts (the founder, 2026-11-22): the pattern, never our deployment. No costs, sizes, regions, hostnames, internal names, dates, incidents or status.
- Not posted. Posting is the founder's, by hand, from the company account.

## 2026-11-19 — Geist Serif, for a credential's name beside the mark

- New `fonts/GeistSerif-Regular.woff2`, Vercel's file from the `geist` package 1.9.2 (OFL 1.1), byte for byte; `type.fonts` lists it and `type.families.serif` is `"Geist Serif", ui-serif, Georgia, serif`. Tokens v7.
- The app's generated `fonts` gains `serif: 'Geist Serif'`; the web sheet gains `--cd-font-serif` and `--font-serif`.
- Use: the Cofferdam Passport card sets "Passport" in Geist Serif beside the mark (the founder, 2026-11-19). Regular only; never body text, headings or the wordmark (`brand/README.md`).
- Consumers: cofferdam-app embeds the TTF decompressed from this file through `expo-font` (a native change: prebuild and rebuild).

## 2026-11-11 — the X profile header and picture

- New `assets/social/x-header.png` (1500×500): the brand statement in Geist 700, set right on the Obsidian stone, `cofferdam.xyz` beneath in Geist Mono. It keeps to the band phones show and clear of the lower left, where X lays the profile picture; no mark or name, which the picture and X's own name line carry. Dark only. Picked by the founder from three previews (statement right, centred line, Marble).
- New `assets/social/x-avatar.png` (400×400): the colour icon tile, the GitHub enterprise avatar's art at X's size.
- Template `social/x-header.html`, renderer `scripts/render-social.py` (Playwright, the GitHub renderer's pattern), and the asset group `brand/asset-groups/Social.md`, which the build copies into the Design System.
- No token value changed; no consumer needs a sync.

## 2026-11-04 — the Ops bot's picture

- `assets/github/bot-ops-{idle,working,happy}.png` and `bot-ops-idle-transparent.png`: the GitHub App avatar of the Ops bot (`Cofferdam Ops Bot`, coworkers `DEPLOYMENT.md` step 11.1), 1024 px, circle-safe. The same `robot-heads` 0.3.0 head in the square shape, a ledger box, so the three bots tell apart at GitHub's 20 px by outline before colour: shell `base-tan` (`#b8a581`, the locked Base Tan, paper and receipts rather than the warning yellow), ears and antenna collar `accent` (Cerulean `#3c8aff`), LEDs the package's `#e8f2ff`, on the `splash-gradient-from` → `splash-gradient-to` background. The idle-transparent one is the App's logo, badge colour `splash-gradient-to` (`0b1124`); working and happy are spares.
- `scripts/render-bots/render.sh` takes `ops`. No token value changed.

## 2026-11-04 — the bots fork is a consumer

- `scripts/sync.mjs` gains the `coworkers` consumer (`--coworkers=<path>`, default `../coworkers`): `dist/pages/brand.generated.css` to `src/cofferdam/brand/brand.generated.css` and the two Geist woff2 files to `src/cofferdam/brand/fonts/`, the copies the fork has carried since its brand layer (coworkers `ddfb79f`). Local only (`--only=coworkers --write`); the `brand-sync` workflow still opens pull requests on the app and the website alone.
- `cofferdam-brand-sync` lists the fork in its generated-files table and says how its sheet is wired. No token value changed.

## 2026-11-04 — the Security bot's picture

- `assets/github/bot-security-{idle,searching,happy}.png` and `bot-security-idle-transparent.png`: the GitHub App avatar of the Security bot (`Cofferdam Security Bot`, coworkers `DEPLOYMENT.md` step 10.1), 1024 px, circle-safe. The same `robot-heads` 0.3.0 head as the Engineering bot in the hexagon shape, a shield, so the two tell apart at GitHub's 20 px: shell the dark `mark-mono-a-stem` (`#c4c4ca`, steel), ears and antenna collar `accent` (Cerulean `#3c8aff`), LEDs the package's `#e8f2ff`, on the `splash-gradient-from` → `splash-gradient-to` background. The idle-transparent one is the App's logo, badge colour `splash-gradient-to` (`0b1124`); searching and happy are spares.
- `scripts/render-bots/render.sh` takes the bot first (`engineering` default, `security`) with each bot's shape and colours, and renders `idle-transparent` itself (`avatar-transparent.html`, transparent background); `entry.tsx` reads the shape and colours from the page's query, defaulting to the Engineering bot's. Re-rendering the Engineering bot's idle picture gives identical pixels. No token value changed.

## 2026-11-03 — the seasonal merge skips prototype keys

- `scripts/build.mjs`: the seasonal overlay's `merge` helper skips `__proto__`, `constructor` and `prototype`, closing CodeQL alert 2 (js/prototype-pollution-utility). No token value changed, so no consumer needs a sync.

## 2026-11-03 — the Engineering bot's picture

- `assets/github/bot-engineering-{idle,working,happy}.png`: the GitHub App avatar of the Engineering bot (workspace decision 0053, `coworkers/`), 1024 px, circle-safe. It is Coworkers' own bot face, the `robot-heads` 0.3.0 TV head the bots app draws, in the brand's colours: shell `accent` (Cerulean `#3c8aff`), ears and trim `mark-a-stem` (`#b5cff7`), LEDs the package's `#e8f2ff`, on the `splash-gradient-from` → `splash-gradient-to` background of the enterprise avatar. The bots app itself keeps its hub-assigned look (`blue-rectangle`, `#2b49a3`); the picture is for GitHub, where the bot signs issues and comments.
- `scripts/render-bots/` (`render.sh`, `entry.tsx`, `avatar.html`) renders it: esbuild and `robot-heads` from `../coworkers/node_modules`, a screenshot from the Mac's Chrome. Idle is the GitHub App's logo, as `bot-engineering-idle-transparent.png`: the head alone on transparency (`avatar-transparent.html`), because GitHub inscribes the logo in a circle of the App's "Badge background color" and a gradient cannot meet one hex; the badge colour is `splash-gradient-to` (`0b1124`). Working and happy are spares for the bots' pages. No token value changed.

## 2026-10-31 — the cover and GitHub banners go monochrome

- `components/Cover/preview.html` (the design-system cover, rendered 2x as `github/profile/assets/banner-*.png`) now uses the greyscale icon tile (`tile-mono-*` and `mark-mono-*`) in both themes. Each theme keeps its own stone: Obsidian in dark, Marble in light. Before this, dark used the navy colour tile, which clashed with the monochrome ground.
- The tile's outline is `border` instead of `chain-tile-edge`, a navy hairline meant for the testnet tile that tinted the grey tile blue.
- `brand/README.md`: the identity blue no longer lists the cover among its uses.
- No token value changed, so no consumer needs a sync for this. The new banners reach `cofferdamxyz/.github` through `node scripts/sync.mjs --only=github --write`.

## 2026-10-21 — the website intro is adopted (brand v8)

- Workspace decision 0050 closes OD-13: cofferdam.xyz opens, on the first home-page visit of a browsing session, with the launch splash's ground and draw, then the page revealed through the mark's slanted rounded square over `slow` with ease-in-out, about 1.3 s, skippable, never on an anchor deep link and never under Reduce Motion. The rule is the Intro row of `brand/sections/2-motion.md` (On the website) and its Reduce Motion row; `brand/proposals/web-intro.md` keeps the rationale and is marked adopted.
- `tokens/brand.json` → `motion.webIntro` (the reveal shape, frequency, scope and the open duration as a `motion.duration` name; the draw reuses `motion.splash` as it is). The website CSS gains `--cd-intro-start`, `-piece`, `-gap`, `-draw-end`, `-open`, `-total`, `-gradient-fade` and `-mark-scale`, from which cofferdam-pages builds the keyframes; the build fails if the open duration names no duration token.
- No value changed for the app.

## 2026-10-21 — footage and website motion rules (brand v7)

- New `brand/sections/5-footage.md`: the website's footage is screen recordings of the app shown in the site's device frame (Home in the hero, Open to work in the Workers scene, the AI chat in the Hirers scene). It sets capture (demo account, clean status bar, 60 fps native), two edit forms (play-once 4 s ending on its poster frame; 15 s loops of three vignettes, changes no longer than `slower`, holds of 2 s or more, the seam inside a hold), encoding (590 × 1278, 30 fps, 1 s GOP, HEVC then H.264, 1 MB a file, a poster per film), how the page plays it, and placeholder slates until the real films exist.
- `tokens/brand.json` → `web.video` and `web.scroll`; the website CSS gains `--cd-video-aspect`, `--cd-scroll-parallax-max` and `--cd-scroll-inset-radius`. The build fails if a loop cannot hold its vignettes or a play-once film settles after it ends.
- `brand/sections/2-motion.md` is reorganised: tokens, rules everywhere, the app, the website (what may move: hero, tiles, scroll, scenes, footage, press and hover, focus) and one Reduce Motion table for every moment. Scroll moves containers and never a video's playhead; scene swaps cross-fade with no auto-advance. From design studies of revolut.com and bleap.finance (research only; neither site scrubs video with scroll). Workspace decision 0049.
- Every website loop carries a visible pause control under the phone (WCAG 2.2.2: anything that moves on its own for more than 5 s must be pausable).
- The README's imagery line points at the footage rules instead of "crop personal data out": personal data is never filmed.
- The motion checks in `scripts/build.mjs` now run before the build reports errors, so they can fail it.

## 2026-10-21 — website motion tokens (brand v6)

- `tokens/brand.json` → `motion.easing`: the brand's three timing curves (ease-out, ease-in and ease-in-out cubic, the same curves as the app's Reanimated easings). The website CSS now carries them as `--cd-ease-out | in | in-out`.
- The springs (`snappy`, `soft`, `bouncy`) reach the website as CSS `linear()` curves, `--cd-spring-<name>` with `--cd-spring-<name>-duration`, simulated by `scripts/build.mjs` from the app's spring values. The site can move like the app without a JavaScript animation loop. Idea from a design study of bleap.finance and revolut.com (research only).
- `brand/sections/2-motion.md`: the easing rows, "On the website", and per-animation Reduce Motion overrides on the site.
- Proposed, not adopted: `brand/proposals/web-intro.md`, a first-visit website intro that replays the launch splash and opens into the hero (workspace OD-13).
- `components/Splash/README.md` stated the pre-2026-10-11 timings; it now gives the current ones.
- No value changed for the app: its generated file differs only in the build header.

## 2026-10-21 — the website gets the type roles and fluid headlines (brand v5)

- The website CSS (`dist/pages/brand.generated.css`) now carries every type role as `--cd-text-<role>-size / -line / -weight / -tracking`, the same values the app reads from `type`. The site had no type tokens and improvised its sizes per component (a Hallmark audit of cofferdam-pages found the same `clamp()` copied four times and sizes from 8 to 15px).
- New `web.headlines` in `tokens/brand.json`: the two fluid headlines the brand book allows on the website only, written as `--cd-headline-display-*` (40px at a 375px viewport to 88px at 1280px, line height 1, −0.03em) and `--cd-headline-title-*` (28px to 52px, 1.05, −0.02em). Both keep their role's weight (700), which is what makes the app read as finished; the lighter display weights of the reference sites studied (Bleap 400, Revolut 500) were rejected for that reason.
- No value changed for the app: its generated files differ only in the build header.

## 2026-10-18 — token notes follow the guidelines; the Design System artifact republished

- Usage notes only (no value changes): `accent` also marks the current selection; `radius-sm` is for small badges and a chat bubble's tail corner, chips being pills; `radius-xl` covers popovers. They had lagged the 2026-10-17 README.
- The Design System artifact carries the 2026-10-17 guidelines (`README.md`, `2-motion.md`, `GlassSurface`, `tokens.json`; via `af4e96f`); `dist/design-system/project/design-system.json` mirrors its index. These three notes reach it on the next publish.

## 2026-10-17 — guidelines follow the assistant-first Home (no value changes)

- The app's Home rebuild (workspace decisions 0024 and 0033 to 0036) left the guidelines describing chrome that is gone and missing rules the new chrome set. No token value changed, so consumers need no sync.
- `GlassSurface`: the material now covers the AI bar, its chips and its + popover (the tab bar and the FAB are gone). Glass never fades as a whole, because Liquid Glass under a low-opacity ancestor is dropped and shows fully transparent. A surface that comes and goes uses the native `materialized` prop. Pressed controls on glass dim and never fill. The `glass-scrim` values in the doc are repaired.
- README: the accent also marks the current selection; maps draw in the ground (the range is one translucent `bg` disc, 40% fill and 85% edge, never the accent). Corners: chips are pills and `radius-sm` is for small badges. Shadows: `shadow-card` and `shadow-card-lg` name their app users, and `shadow-fab` has none since the FAB left Home. NativeMenu is not carried over.
- Motion: two app exceptions to "exits ease in" (the chat's top sheet lifts away with ease-out over `base`; in-place swaps run `fast` ease-out both ways), and controls on glass dim instead of the 3% / 10% press.
- `tokens.json` usage notes for `radius-pill`, `shadow-card`, `shadow-card-lg` and `shadow-fab` follow the same changes (values unchanged).
- `cofferdam-design` skill: the same accent, map and glass rules.

## 2026-10-11 — faster launch splash (brand v4)

- Splash fix from the first device run: the pieces animate as `Path` `d` strings (`wipePath` in `splashMath.ts`), not `Polygon` `points` — react-native-svg converts points to a path only on React render, so the animated polygons never appeared and the launch showed a bare ground. The exit-timer ref is assigned in an effect (React Compiler rule).
- `motion.splash` tightened from about 2.4 s to about 1.4 s: start 40 ms (was 120), 200 ms per piece (340), 20 ms gaps (40), 220 ms settle (350), 40 ms hold (120), 220 ms exit (300), gradient fade 400 ms (700). The first screen was arriving before the mark was half drawn.
- `CofferdamSplash` starts its timeline on the first frame instead of after the asynchronous Reduce Motion query (which still jumps to the finished mark when it reports reduced motion). `splashMath.ts` carries `gradientFadeIn`; the motion section and the splash README follow. Splash preview videos/keyframes not re-rendered (no Playwright on this machine).

## 2026-10-11 — cofferdam-app wired

- The app consumes the brand: `brand.generated.ts`, wallpapers, v5 marks, lockups and the splash module synced in; `theme.ts` / `customization.ts` re-export the tokens, accents, wallpapers and defaults; `CofferdamMark` is the v5 geometry; `CofferdamSplash` is the launch splash over a plain `splash-bg` native splash; the Base Square in chain tiles is `chain-mark`; app icon, Android adaptive layers and favicon rendered from the mark geometry on the `splash-gradient-*` ground.
- Fonts: native platforms cannot load woff2, so the app embeds the Google Fonts static TTFs from `@expo-google-fonts/geist` / `geist-mono` (400–700) through the `expo-font` plugin under the families `Geist` and `Geist Mono` (`fonts/README.md`, brand book "Not synced", `cofferdam-brand-sync` step 3).

## 2026-10-11 — GitHub presence

- Avatars (`assets/github/`): enterprise / `cofferdamxyz` org on the colour icon tile, CofferdamDev on the greyscale tile, each in light and dark, 1024 px PNG + SVG, circle-safe.
- Organisation profile (`github/profile/README.md` + assets): the cover as a light/dark header via `<picture>`, the product story in brand voice, the open-source repositories with plain one-liners, and the "Built on Base." credit.
- `scripts/render-github.py` renders avatars and banners from the tokens (`npm run renders` now includes it); `scripts/sync.mjs --only=github` copies the profile into a local clone of `cofferdamxyz/.github`.

## 2026-10-10 — v6, blue means proof, mono tile, no hand-copied values

- New `chain-mark` token: the Base Square in chain badges and ChainLogo is white on dark and **black on light** (was Base Blue), so blue only ever means proof. The light testnet dot is now `warning` (was Base Blue).
- `CofferdamMark tile="mono"`: the greyscale icon tile from new `tile-mono-from` / `tile-mono-to` tokens (`tile` / `tile="brand"` keeps the colour tile; both get a `chain-tile-edge` hairline). The cover and `render-previews.py` use the same tokens.
- `CofferdamLockup tone="tones"` falls back to the greyscale mark in light instead of vanishing.
- Avatar: the chain badge shows at `lg` and `xl` only, on a filled `chain-tile` disc with an edge.
- New `radius-device` (28px) for phone frames; the Splash replay uses it. No hard-coded colours or radii remain in `bundle.css`.
- Build: `components/bundle.js` now carries the splash timing (`motion.splash`) and the wordmark (`wordmark.json`) in `@generated` blocks that the build refreshes and `--check` enforces; the Cover's mark comes from `{{mark-polygons}}`, filled from the official geometry.

## 2026-10-10 — v5, identity kit, cover, light-mode rule

- Lockups: horizontal and stacked, in `on-dark`, `on-light`, `white` and `black` (`assets/logos/lockups/`). Wordmark is Geist 700 at -0.03em, outlined. Geometry in cap heights: horizontal mark 1.4C / gap 0.5C, stacked 3.2C / 0.6C, clear space 0.5C; minimum 34px / 84px tall.
- New marks: `cofferdam-mark-v5-black.svg`, `cofferdam-mark-v5-mono.svg` and `-mono-on-dark.svg`, from new `mark-mono-*` tokens (greyscale, same tone order, tight range).
- `CofferdamMark` now defaults to single ink (`tone="ink"`); new `tone="mono"` and a `tile` prop that draws the app-icon tile. New `CofferdamLockup` component.
- Dark icon/splash ground lifted so the tile separates from black: `splash-bg` #0A0F1F → #121A33, gradient #141C34 → #1B2645 and #060A18 → #0B1124. Splash source and native splash colour updated.
- Brand book: single ink is the default mark; lockup rules; new "Light mode: brand art and proof stay apart" rule.
- Cover (v5.1): the stone texture is now the full background at the website texture opacity, faded under the name; the light cover uses the greyscale icon tile; the verified tick is removed from both covers (a brand moment carries no proof elements).
- Cover rebuilt around the idea: the app-icon tile on one stone texture (Obsidian / Marble) with one verified tick; the white square and grey band are gone.
- Icon previews, splash videos (light and dark) and keyframes re-rendered in the current tones (`scripts/render-previews.py`); designer originals kept in `original-renders/`.
- Build: new checks for mark-face contrast (mono on bg/surface-2, dark tones on the navy tile) and for stale generated logo files.

## 2026-10-10 — v4, light ladder, control borders, blue roles

- Light neutral ladder: `surface` #F7F7F8, `surface-2` #F0F0F3, `card-border` #DCDCE0, `border` #E2E2E6, `divider` #ECECEF (were all white / near-invisible).
- New `border-control` (dark #6C7079, light #8A8A8A): ≥3:1 outline for secondary buttons and inputs; the build now enforces it.
- Light `danger` darkened #D92B1A → #CC2818 so it holds 4.5:1 on the new `surface-2` (caught by the build).
- Blue roles: `accent` stays Base Blue (light) / Cerulean (dark) for proof; new `identity` token (Cerulean, both themes) for icon, splash, glow and brand art.
- Hard-coded component colours moved to tokens: `danger-dim`, `danger-border`, `glass-scrim`, `chain-tile`, `chain-tile-testnet`, `chain-tile-edge`; all exported to the app module.
- Light accent picker trimmed to Base Blue, Cerulean, Red, Self Teal (Yellow, Green, Pink, Tan removed: <3:1 on white).
- Cover: dropped the faint accent sliver.

## 2026-10-10 — v3, brand statement and mark tones

- Brand statement is now *Work that proves itself.* everywhere; "sealed crypto" is gone.
- Zero crypto jargon on every surface (was website only). Copy samples, StatusChip labels ("Getting ready", "Setting up") and token notes rewritten.
- Mark tones tightened (option A): no pure-white face; light #EAF3FF / #CFE2FF / #BDD7FF / #A3C8FF, dark #DCE9FF / #B5CFF7 / #7DB2FF / #5A97F2. Applied to the `mark-*` tokens, the v5 SVGs, the four layers and the splash source.
- Design-system cover: one v5 mark on the icon ground with the new statement.

## 2026-10-10 — v2, the v5 mark and the launch splash

- Logo: v5 interlocking brackets is now the mark (`assets/logos/v5/`, designer files verbatim, plus a generated on-dark variant). The coffer-and-seal mark moves to `assets/logos/legacy/`.
- New colour tokens: `splash-bg`, `splash-gradient-from`, `splash-gradient-to`, `mark-a-stem`, `mark-a-arm`, `mark-b-stem`, `mark-b-arm` (dark + light).
- Launch splash: `motion/splash/` (Expo source and previews); timings in `tokens/brand.json` → `motion.splash`; `splash` export in the app module; the build fails if the splash source and the tokens disagree.
- Sync now ships the splash component and v5 logos to the app and v5 logos to the site.
- Pending: a mono (greyscale) v5 SVG; the app icon rebuilt from the v5 layers.

## 2026-10-10 — v1, unified brand

- Created from `cofferdam-app` (`src/lib/theme.ts`, `src/lib/customization.ts`, `src/lib/motion.ts`, `docs/DESIGN.md`, `assets/wallpapers`, `assets/base`), `cofferdam-pages` (`src/app/globals.css`, `README.md` §3, `public/textures`, `CofferdamMark.tsx`) and `cofferdam-os/assets/branding/cofferdam-mark.svg`.
- Neutrals: app ladder canonical (pure black / white); website keeps `web-bg` #0a0a0a dark.
- Dark default accent Cerulean on both surfaces (website was Lime).
- Typeface Geist + Geist Mono everywhere (app was system font; Self's Advercase/DINOT/IBM Plex Mono retired).
- Seasonal overlay mechanism + disabled Christmas example.
- Pending: full-charset Geist files (current files are the Latin subsets the website ships).
