# ffmpeg recipes

All commands assume ffmpeg 5+ with libx264 and libass. Replace file names as needed.

## Inspect
```bash
ffprobe -v error -show_entries stream=codec_name,profile,width,height,r_frame_rate,pix_fmt -show_entries format=duration,bit_rate -of compact in.mp4
```

## Normalise a clip to the 9:16 timeline
```bash
ffmpeg -i clip.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p" -c:v libx264 -crf 16 -c:a aac -ar 48000 norm.mp4
```

## Landscape or odd-size footage inside 9:16 (sharp crop over blurred fill)
```bash
ffmpeg -i wide.mp4 -filter_complex "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2[bg];[0:v]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,fps=30" -c:a aac out.mp4
```
Use blurred fill only as a framing device for wide footage, never to blur a background that should be sharp.

## Trim accurately (re-encode for frame-exact cuts)
```bash
ffmpeg -i clip.mp4 -ss 1.20 -to 6.80 -c:v libx264 -crf 16 -c:a aac -af "afade=t=in:d=0.03,afade=t=out:st=5.57:d=0.03" part.mp4
```

## Concatenate parts with the same format
```bash
printf "file 'part1.mp4'\nfile 'part2.mp4'\n" > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy joined.mp4
```
For transitions between parts, use the `xfade`/`acrossfade` filters or render transitions in your compositor.

## Slow push on a still (fallback for a broken clip)
```bash
ffmpeg -loop 1 -i start.png -t 4 -vf "scale=2160:3840,zoompan=z='1.02+0.05*on/(4*30)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30" -c:v libx264 -crf 16 push.mp4
```

## Overlays
Doodle overlay with alpha (ProRes 4444 from `scripts/doodle_overlay.py`):
```bash
ffmpeg -i cut.mp4 -i doodles.mov -filter_complex "[0:v][1:v]overlay=0:0:format=auto" -c:v libx264 -crf 17 -c:a copy doodled.mp4
```
Burn ASS captions:
```bash
ffmpeg -i cut.mp4 -vf "ass=captions.ass" -c:v libx264 -crf 17 -c:a copy captioned.mp4
```
Overlay order: picture → doodles → captions (captions on top, so doodles never hide words).

## House-look framing
Landscape film full-width on a Monograph night band:
```bash
ffmpeg -i walk.mp4 -vf "scale=1080:-2,pad=1080:1920:0:(oh-ih)/2:color=0x171311" -r 30 -c:v libx264 -crf 18 -pix_fmt yuv420p band.mp4
```
Progress line at the top (set the clip length in place of 30; brass shown):
```bash
ffmpeg -i cut.mp4 -vf "drawbox=x=0:y=0:w='iw*t/30':h=2:color=0xB98D5C:t=fill" -c:a copy progress.mp4
```
Day-to-dusk wipe between matching twins (1 s day, 2 s wipe, 2 s dusk):
```bash
ffmpeg -loop 1 -t 4 -i day.png -loop 1 -t 4 -i dusk.png -filter_complex "[0][1]xfade=transition=wipeleft:duration=2:offset=1,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,format=yuv420p" -r 30 wipe.mp4
```

## Horizontal-only blur on a segment (approximation)
```bash
ffmpeg -i in.mp4 -vf "avgblur=sizeX=25:sizeY=0:enable='between(t,16.25,16.55)'" -c:a copy hblur.mp4
```
Constant strength; for an eased whip, render the transition in the compositor with a directional blur (see transitions-and-motion.md).

## Audio
Extract audio:
```bash
ffmpeg -i in.mp4 -vn -ac 2 -ar 48000 audio.wav
```
Mix voice + ducked music + SFX:
```bash
ffmpeg -i voice.wav -i music.wav -i sfx.wav -filter_complex \
"[0:a]highpass=f=80,equalizer=f=250:t=q:w=1:g=-1.5,deesser=i=0.25,loudnorm=I=-16:TP=-2:LRA=7,asplit=2[v][sc]; \
 [1:a]volume=-17dB[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=350[m]; \
 [2:a]volume=-13dB[fx]; \
 [v][m][fx]amix=inputs=3:normalize=0:duration=longest[mix]" -map "[mix]" -ar 48000 premix.wav
```
Replace the video's audio with the final mix:
```bash
ffmpeg -i picture.mp4 -i final_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart final.mp4
```
Loudness:
```bash
scripts/loudness_check.sh final.mp4
scripts/loudnorm_2pass.sh final.mp4 final_norm.mp4
```

## Stills and contact sheets
```bash
ffmpeg -ss 16.42 -i final.mp4 -frames:v 1 still_16.42.png
scripts/contact_sheet.sh final.mp4 sheet.jpg 1        # 1 frame per second, time-stamped tiles
ffmpeg -i final.mp4 -vf "fps=2" frames/%04d.png        # 2 frames per second for close review
```

## Scene changes (to compare cut timing)
```bash
ffmpeg -i ref.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep pts_time
```

## Export

| Use | Size | fps | Encode |
|---|---|---|---|
| Reel master | 1080x1920 | 30 | H.264 High CRF 17, yuv420p, AAC 256k 48 kHz, `+faststart` |
| Review copy | 1080x1920 | 30 | H.264 Main CRF 24, AAC 128k, at or under 30 MB |
| Website walkthrough | 1920x1080 | 24 | H.264, yuv420p, no audio or quiet music |
| Muted website loop | 1280x720 | 24-30 | H.264 plus a WebM or AV1 copy, no audio track |

```bash
scripts/export_delivery.sh final_norm.mp4 deliver myvideo
# deliver/myvideo_master.mp4  H.264 High CRF 17, AAC 256k, +faststart
# deliver/myvideo_review.mp4  H.264 Main CRF 24, AAC 128k, +faststart, <= 30 MB (re-encoded at CRF 28 if larger)
```
