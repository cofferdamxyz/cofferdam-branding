// Dev launcher only, decision 0171. Run from the brand repo with a local
// sharp installation (or set NODE_PATH) and the App assets directory as argv[2].
// Reads the official V5 polygons and Icon Composer masks. Never modifies the originals.
import { createRequire } from 'node:module';
import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import assert from 'node:assert/strict';

const sharp = createRequire(import.meta.url)('sharp');
const assets = process.argv[2];
const palette = JSON.parse(readFileSync('assets/launchers/canary.json', 'utf8'));
const svg = readFileSync('assets/logos/v5/cofferdam-mark-v5.svg', 'utf8');
const icon = JSON.parse(readFileSync(join(assets, 'expo.icon/icon.json'), 'utf8'));
const rgb = hex => [...Buffer.from(hex.slice(1), 'hex')].map(n => n / 255);
const solid = hex => ({ solid: 'extended-srgb:' + rgb(hex).map(n => n.toFixed(5)).join(',') + ',1.00000' });
const luminance = hex => rgb(hex).map(v => v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4)
  .reduce((y, n, i) => y + n * [0.2126, 0.7152, 0.0722][i], 0);
let last = 0;
for (const name of ['a-arm', 'a-stem', 'b-arm', 'b-stem']) {
  const y = luminance(palette[name]);
  assert(y > last && (luminance(palette.ground) + 0.05) / (y + 0.05) >= 3, name);
  last = y;
}
icon.fill = solid(palette.ground);
delete icon['fill-specializations'];
const layers = icon.groups[0].layers;
assert.deepEqual(layers.map(l => l.name), ['a-stem', 'a-arm', 'b-stem', 'b-arm']);
for (const layer of layers) {
  const image = 'Assets/' + layer['image-name'];
  assert(readFileSync(join(assets, 'expo.icon', image)).equals(readFileSync(join(assets, 'canary.icon', image))));
  layer.fill = solid(palette[layer.name]);
  delete layer['fill-specializations'];
}
writeFileSync(join(assets, 'canary.icon/icon.json'), JSON.stringify(icon, null, 2) + '\n');
const polygons = layers.map(({ name }) => {
  const points = svg.match(new RegExp('<polygon id="' + name + '" points="([^"]+)"'))[1];
  return '<polygon points="' + points + '" fill="' + palette[name] + '"/>';
}).join('');
// Preserve the adaptive safe zone and full-tile scales of the existing launcher.
for (const [file, scale] of [['canary-foreground', 0.58], ['canary', 0.93]]) {
  const bg = file === 'canary' ? '<rect width="1024" height="1024" fill="' + palette.ground + '"/>' : '';
  const source = '<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024">' + bg +
    '<g transform="translate(512 512) scale(' + scale + ') translate(-512 -512)">' + polygons + '</g></svg>';
  await sharp(Buffer.from(source)).png().toFile(join(assets, 'images', file + '.png'));
}
