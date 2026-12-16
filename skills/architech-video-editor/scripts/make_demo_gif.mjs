#!/usr/bin/env node
/**
 * Small, sharp demo GIF for a GitHub README, made with gifenc (https://github.com/mattdesl/gifenc).
 *
 * Usage:
 *   node make_demo_gif.mjs INPUT.mp4 OUT.gif [--width 480] [--fps 12] [--start 0] [--duration S]
 *                         [--colors 256] [--max-mb 5] [--dither 0.8]
 *
 * Frames are pulled with ffmpeg (lanczos scaling), then encoded with ONE palette shared by all
 * frames, so flat backgrounds and held frames do not shimmer between frames. gifenc has no
 * dithering of its own, so a serpentine Floyd-Steinberg dither (--dither, 0 = off, 1 = full) is
 * applied first; it keeps gradients smooth instead of banded. With dithering the GIF gets larger,
 * because neighbouring frames no longer compress alike. If the GIF is over
 * --max-mb, fps, then colours, then width are reduced step by step and it is encoded again.
 * Needs Node 18+, ffmpeg on PATH, and gifenc + pngjs (npm i gifenc pngjs).
 * If Node or gifenc is unavailable, use the ffmpeg fallback in references/animation-extensions.md.
 */
import {spawnSync} from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {createRequire} from 'node:module';

const require = createRequire(import.meta.url);
const {GIFEncoder, quantize, applyPalette} = require('gifenc');
const {PNG} = require('pngjs');

const args = process.argv.slice(2);
const opt = (name, def) => { const i = args.indexOf('--' + name); return i >= 0 ? args[i + 1] : def; };
const positional = args.filter((a, i) => !a.startsWith('--') && !(i > 0 && args[i - 1].startsWith('--')));
const [input, output] = positional;
if (!input || !output) { console.error('usage: node make_demo_gif.mjs INPUT.mp4 OUT.gif [--width 480] [--fps 12] ...'); process.exit(2); }
let width = parseInt(opt('width', '480'), 10);
let fps = parseFloat(opt('fps', '12'));
let colors = parseInt(opt('colors', '256'), 10);
const dither = parseFloat(opt('dither', '0.8'));
const start = parseFloat(opt('start', '0'));
const duration = opt('duration', null);
const maxBytes = parseFloat(opt('max-mb', '5')) * 1024 * 1024;

function frames(w, f) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'demogif-'));
  const a = ['-v', 'error', '-y'];
  if (start > 0) a.push('-ss', String(start));
  a.push('-i', input);
  if (duration) a.push('-t', String(duration));
  a.push('-vf', 'fps=' + f + ',scale=' + w + ':-2:flags=lanczos,format=rgba', path.join(dir, 'f_%05d.png'));
  const r = spawnSync('ffmpeg', a, {stdio: 'inherit'});
  if (r.status !== 0) throw new Error('ffmpeg failed');
  return {dir, files: fs.readdirSync(dir).filter((x) => x.endsWith('.png')).sort().map((x) => path.join(dir, x))};
}

function encode(w, f, c) {
  const {dir, files} = frames(w, f);
  const imgs = files.map((p) => PNG.sync.read(fs.readFileSync(p)));
  const {width: W, height: H} = imgs[0];
  // one global palette from sampled frames spread across the clip
  const pick = imgs.filter((_, i) => i % Math.max(1, Math.floor(imgs.length / 12)) === 0);
  const sample = new Uint8Array(pick.length * W * H * 4);
  pick.forEach((im, i) => sample.set(im.data, i * W * H * 4));
  const palette = quantize(sample, c, {format: 'rgb565'});
  const pal = palette.map((q) => [q[0], q[1], q[2]]);
  const nearest = (r, g, b) => {
    let best = 0, bd = Infinity;
    for (let k = 0; k < pal.length; k++) {
      const dr = r - pal[k][0], dg = g - pal[k][1], db = b - pal[k][2];
      const dd = dr * dr * 0.3 + dg * dg * 0.59 + db * db * 0.11;
      if (dd < bd) { bd = dd; best = k; }
    }
    return best;
  };
  const ditherFS = (data) => {
    const buf = new Float32Array(W * H * 3);
    for (let i = 0, j = 0; i < W * H; i++, j += 4) { buf[i * 3] = data[j]; buf[i * 3 + 1] = data[j + 1]; buf[i * 3 + 2] = data[j + 2]; }
    const index = new Uint8Array(W * H);
    for (let y = 0; y < H; y++) {
      const ltr = y % 2 === 0;
      for (let n = 0; n < W; n++) {
        const x = ltr ? n : W - 1 - n;
        const i = y * W + x;
        const r = Math.min(255, Math.max(0, buf[i * 3])), g = Math.min(255, Math.max(0, buf[i * 3 + 1])), b = Math.min(255, Math.max(0, buf[i * 3 + 2]));
        const k = nearest(r, g, b);
        index[i] = k;
        const er = (r - pal[k][0]) * dither, eg = (g - pal[k][1]) * dither, eb = (b - pal[k][2]) * dither;
        const spread = (xx, yy, w) => {
          if (xx < 0 || xx >= W || yy >= H) return;
          const q = (yy * W + xx) * 3;
          buf[q] += er * w; buf[q + 1] += eg * w; buf[q + 2] += eb * w;
        };
        const dir = ltr ? 1 : -1;
        spread(x + dir, y, 7 / 16); spread(x - dir, y + 1, 3 / 16); spread(x, y + 1, 5 / 16); spread(x + dir, y + 1, 1 / 16);
      }
    }
    return index;
  };
  const gif = GIFEncoder();
  const delay = Math.round(1000 / f / 10) * 10; // GIF delays are in 10 ms steps
  imgs.forEach((im, i) => {
    const index = dither > 0 ? ditherFS(im.data) : applyPalette(new Uint8Array(im.data), palette, 'rgb565');
    gif.writeFrame(index, W, H, {palette: i === 0 ? palette : undefined, delay, repeat: 0});
  });
  gif.finish();
  fs.rmSync(dir, {recursive: true, force: true});
  return {bytes: gif.bytes(), W, H, n: imgs.length, delay};
}

let res;
for (let attempt = 0; attempt < 8; attempt++) {
  res = encode(width, fps, colors);
  const mb = res.bytes.length / 1024 / 1024;
  console.log('attempt ' + (attempt + 1) + ': ' + res.W + 'x' + res.H + ', ' + fps + ' fps, ' + colors + ' colours, ' + res.n + ' frames -> ' + mb.toFixed(2) + ' MB');
  if (res.bytes.length <= maxBytes) break;
  if (fps > 8) fps = 8; else if (colors > 64) colors = 64; else width = Math.round(width * 0.8);
}
fs.writeFileSync(output, res.bytes);
console.log(output + ': ' + (res.bytes.length / 1024 / 1024).toFixed(2) + ' MB' + (res.bytes.length > maxBytes ? ' (still over the limit)' : ''));
