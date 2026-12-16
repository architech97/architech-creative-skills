#!/usr/bin/env node
// Encode a video (or any input ffmpeg can read) as a looping GIF with gifenc.
// One palette is built from frames sampled across the clip, so colours stay steady.
//
//   node frames_to_gif.mjs in.mp4 out.gif [--width 480] [--fps 12] [--colors 128]
//        [--hold 1.0] [--start 0] [--duration 6] [--snap 8]
// --snap rounds each colour channel to a step before quantising. Decoded video carries faint
// noise that turns flat areas into many near-identical colours and bloats the GIF; a step of
// 4-8 removes it. Use --snap 1 for frames rendered straight from code (PNG, raw RGBA).
import { execFileSync, spawnSync } from "node:child_process";
import { writeFileSync } from "node:fs";
import gifenc from "gifenc";

const { GIFEncoder, quantize, applyPalette, prequantize } = gifenc;
const [input, output, ...rest] = process.argv.slice(2);
if (!input || !output) {
  console.error("usage: frames_to_gif.mjs in.mp4 out.gif [--width 480] [--fps 12] [--colors 128] [--hold 1] [--start s] [--duration s] [--snap 8]");
  process.exit(2);
}
const opt = { width: 480, fps: 12, colors: 128, hold: 1.0, start: 0, duration: 0, snap: 8 };
for (let i = 0; i < rest.length; i += 2) {
  const key = rest[i].replace(/^--/, "");
  if (!(key in opt)) throw new Error("unknown option " + rest[i]);
  opt[key] = Number(rest[i + 1]);
}

const probe = execFileSync("ffprobe", ["-v", "error", "-select_streams", "v:0",
  "-show_entries", "stream=width,height", "-of", "csv=p=0", input]).toString().trim().split(",");
const [srcW, srcH] = probe.map(Number);
const width = Math.round(opt.width / 2) * 2;
const height = Math.round((srcH * width) / srcW / 2) * 2;

const args = ["-v", "error"];
if (opt.start) args.push("-ss", String(opt.start));
if (opt.duration) args.push("-t", String(opt.duration));
args.push("-i", input, "-vf", "fps=" + opt.fps + ",scale=" + width + ":" + height + ":flags=lanczos",
  "-f", "rawvideo", "-pix_fmt", "rgba", "pipe:1");
const run = spawnSync("ffmpeg", args, { maxBuffer: 1 << 30 });
if (run.status !== 0) throw new Error("ffmpeg failed: " + run.stderr.toString());

const frameSize = width * height * 4;
const count = Math.floor(run.stdout.length / frameSize);
if (count === 0) throw new Error("no frames decoded");
const frames = [];
for (let i = 0; i < count; i++) {
  // gifenc reads the whole underlying buffer, so every frame must own its bytes (slice, not a view).
  const frame = Uint8Array.prototype.slice.call(run.stdout, i * frameSize, (i + 1) * frameSize);
  if (opt.snap > 1) prequantize(frame, { roundRGB: opt.snap });
  frames.push(frame);
}

// Palette from up to eight frames spread across the clip.
const picks = [...new Set(Array.from({ length: Math.min(8, count) }, (_, k) =>
  Math.round((k * (count - 1)) / Math.max(1, Math.min(8, count) - 1))))];
const sample = new Uint8Array(picks.length * frameSize);
picks.forEach((idx, k) => sample.set(frames[idx], k * frameSize));
const palette = quantize(sample, opt.colors);

const delay = Math.round(1000 / opt.fps);
const gif = GIFEncoder();
frames.forEach((rgba, i) => {
  const last = i === count - 1;
  const index = applyPalette(rgba, palette);
  gif.writeFrame(index, width, height, {
    palette: i === 0 ? palette : undefined,
    delay: last ? delay + Math.round(opt.hold * 1000) : delay,
    repeat: 0,
  });
});
gif.finish();
const bytes = gif.bytes();
writeFileSync(output, bytes);
console.log(JSON.stringify({ output, width, height, frames: count, fps: opt.fps,
  colors: palette.length, bytes: bytes.length }));
