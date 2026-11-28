#!/usr/bin/env node
/**
 * Copy the generated brand files into the consumer repositories.
 *
 *   node scripts/sync.mjs                                  # dry run against ../cofferdam-app, ../cofferdam-pages and the others below
 *   node scripts/sync.mjs --write                          # actually copy
 *   node scripts/sync.mjs --app=/path/app --pages=/path/pages --write
 *   node scripts/sync.mjs --only=pages --write
 *   node scripts/sync.mjs --only=github --write             # the org profile, into a local clone of cofferdamxyz/.github
 *   node scripts/sync.mjs --only=coworkers --write          # the bots fork (../coworkers); local only, the brand-sync workflow does not open its PRs
 *   node scripts/sync.mjs --only=web --write                # Cofferdam AI's front ends (../cofferdam-web packages/ui); local only, the repository has no remote yet
 *
 * Run `node scripts/build.mjs` first. Only the files in TARGETS are ever written,
 * and only when their bytes differ; nothing is deleted. Exit code 0 = in sync after
 * the run (or nothing to do), 2 = dry run found differences.
 */
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const args = Object.fromEntries(process.argv.slice(2).map((a) => { const [k, v] = a.replace(/^--/, '').split('='); return [k, v ?? true]; }));
const repos = {
  app: path.resolve(ROOT, args.app ?? '../cofferdam-app'),
  pages: path.resolve(ROOT, args.pages ?? '../cofferdam-pages'),
  // The company's bots, a fork of fayazara/coworkers (src/cofferdam/brand/theme.css maps the --cd-* tokens).
  coworkers: path.resolve(ROOT, args.coworkers ?? '../coworkers'),
  // Cofferdam AI's front ends (workspace decision 0106 rule 20): the console's design layer, packages/ui,
  // takes the website's sheet, the Geist faces and the marks, as cofferdam-pages does.
  web: path.resolve(ROOT, args.web ?? '../cofferdam-web'),
  // cofferdamxyz/.github, cloned under another folder name so it doesn't clash with a parent repo's .github/.
  github: path.resolve(ROOT, args.github ?? '../github-profile'),
};

const wallpapers = fs.readdirSync(path.join(ROOT, 'assets/wallpapers')).filter((f) => f.endsWith('.png'));
const textures = fs.readdirSync(path.join(ROOT, 'assets/textures')).filter((f) => f.endsWith('.webp'));
const LOGOS = ['cofferdam-mark-v5.svg', 'cofferdam-mark-v5-on-dark.svg', 'cofferdam-mark-v5-white.svg', 'cofferdam-mark-v5-black.svg', 'cofferdam-mark-v5-mono.svg', 'cofferdam-mark-v5-mono-on-dark.svg'];
const LOCKUPS = ['horizontal', 'stacked'].flatMap((l) => ['on-dark', 'on-light', 'white', 'black'].map((v) => `cofferdam-lockup-${l}-${v}.svg`));
const profileAssets = fs.readdirSync(path.join(ROOT, 'github/profile/assets'));
const fonts = fs.readdirSync(path.join(ROOT, 'fonts')).filter((f) => /\.(woff2?|ttf|otf)$/.test(f));
// The website's "Built with" strip (cofferdam-pages TrustStrip): each partner's own on-black and
// on-white files, copied verbatim (assets/partners/SOURCES.md). `x` is not in the strip: it is X's
// mark for the link to the company's account, in the site's nav and footer. `claude`, `openai` and
// `grok` are the AIs that connect to Cofferdam AI, in the cofferdam.ai "Connect your AI" pill.
const SITE_PARTNERS = ['zkpassport', 'planetscale', 'xmtp', 'expo', 'nextjs', 'x', 'claude', 'openai', 'grok'];
const partnerFiles = SITE_PARTNERS.flatMap((p) =>
  fs.readdirSync(path.join(ROOT, 'assets/partners', p)).filter((f) => /-on-(black|white)\.(svg|png)$/.test(f)).map((f) => `${p}/${f}`));
// The app's credits, the same verbatim files: ZKPassport's at the foot of the Cofferdam Passport result (workspace
// decision 0080 G7), on-white in the light theme and on-black in the dark.
const APP_PARTNERS = ['zkpassport'];
const appPartnerFiles = APP_PARTNERS.flatMap((p) =>
  fs.readdirSync(path.join(ROOT, 'assets/partners', p)).filter((f) => /-on-(black|white)\.svg$/.test(f)).map((f) => `${p}/${f}`));
// The coins the app's money is in (assets/coins/SOURCES.md), one file each for both themes: the website's
// hero names them beside the fee.
const coins = fs.readdirSync(path.join(ROOT, 'assets/coins')).filter((f) => f.endsWith('.svg'));

/** [repo, from (in this repo), to (in the consumer)] */
const TARGETS = [
  ['app', 'dist/app/brand.generated.ts', 'src/lib/brand.generated.ts'],
  ['app', 'dist/brand.resolved.json', 'src/lib/brand.resolved.json'],
  ...wallpapers.map((f) => ['app', `assets/wallpapers/${f}`, `assets/wallpapers/${f}`]),
  ...fonts.map((f) => ['app', `fonts/${f}`, `assets/fonts/${f}`]),
  ['pages', 'dist/pages/brand.generated.css', 'src/app/brand.generated.css'],
  ...textures.map((f) => ['pages', `assets/textures/${f}`, `public/textures/${f}`]),
  ...['CofferdamSplash.tsx', 'splashMath.ts', 'cofferdamMark.ts'].map((f) => ['app', `motion/splash/${f}`, `src/components/brand/splash/${f}`]),
  ...LOGOS.map((f) => ['app', `assets/logos/v5/${f}`, `assets/brand/${f}`]),
  ...LOGOS.map((f) => ['pages', `assets/logos/v5/${f}`, `public/brand/${f}`]),
  ...LOCKUPS.map((f) => ['app', `assets/logos/lockups/${f}`, `assets/brand/${f}`]),
  ...LOCKUPS.map((f) => ['pages', `assets/logos/lockups/${f}`, `public/brand/${f}`]),
  // The website sets one accent in Geist Serif (brand/README.md, Typography), which Google Fonts
  // does not serve: it loads the brand's file, with the licence beside it as OFL 1.1 asks.
  ...['GeistSerif-Regular.woff2', 'GeistSerif-OFL.txt'].map((f) => ['pages', `fonts/${f}`, `public/fonts/${f}`]),
  ...partnerFiles.map((f) => ['pages', `assets/partners/${f}`, `public/partners/${f}`]),
  ...appPartnerFiles.map((f) => ['app', `assets/partners/${f}`, `assets/partners/${f}`]),
  ...coins.map((f) => ['pages', `assets/coins/${f}`, `public/coins/${f}`]),
  ['coworkers', 'dist/pages/brand.generated.css', 'src/cofferdam/brand/brand.generated.css'],
  // The bots' faces (tokens/brand.json bots), which src/lib/types.ts gives the preset bots.
  ['coworkers', 'dist/bots/bot-looks.generated.ts', 'src/cofferdam/brand/bot-looks.generated.ts'],
  ...fonts.map((f) => ['coworkers', `fonts/${f}`, `src/cofferdam/brand/fonts/${f}`]),
  // cofferdam-web's packages/ui (decision 0106 rule 20): the website's sheet, every face with the serif's
  // licence (the console is a Vite app and loads no Google font: its CSP allows only itself), the marks
  // and the horizontal lockups.
  ['web', 'dist/pages/brand.generated.css', 'packages/ui/src/brand/brand.generated.css'],
  ...[...fonts, 'GeistSerif-OFL.txt'].map((f) => ['web', `fonts/${f}`, `packages/ui/src/brand/fonts/${f}`]),
  ...LOGOS.map((f) => ['web', `assets/logos/v5/${f}`, `packages/ui/src/brand/logos/${f}`]),
  ...LOCKUPS.filter((f) => f.startsWith('cofferdam-lockup-horizontal-')).map((f) => ['web', `assets/logos/lockups/${f}`, `packages/ui/src/brand/logos/${f}`]),
  ['github', 'github/profile/README.md', 'profile/README.md'],
  ...profileAssets.map((f) => ['github', `github/profile/assets/${f}`, `profile/assets/${f}`]),
];

const hash = (p) => (fs.existsSync(p) ? crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex') : null);
let changed = 0;
for (const [repo, from, to] of TARGETS) {
  if (args.only && args.only !== repo) continue;
  if (!fs.existsSync(repos[repo])) {
    console.log(`- skip ${repo}: ${repos[repo]} not found`);
    continue;
  }
  const src = path.join(ROOT, from);
  if (!fs.existsSync(src)) {
    console.error(`✗ ${from} missing — run node scripts/build.mjs first`);
    process.exit(1);
  }
  const dst = path.join(repos[repo], to);
  const before = hash(dst);
  if (before === hash(src)) continue;
  changed++;
  console.log(`${args.write ? '✓ wrote' : '~ would write'} ${repo}/${to}${before ? '' : ' (new)'}`);
  if (args.write) {
    fs.mkdirSync(path.dirname(dst), { recursive: true });
    fs.copyFileSync(src, dst);
  }
}
console.log(changed ? `${changed} file(s) ${args.write ? 'updated' : 'differ'}` : 'consumers already in sync');
process.exit(changed && !args.write ? 2 : 0);
