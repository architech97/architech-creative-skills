# Transitions and motion

## Pacing

Two pacings. **Explainers and avatar reels** run on the rules below. **Architecture films** (walks, launches, timelines in the Monograph look) move slowly: eased push-ins, crane rises, lateral orbits and eye-height walks, shots of 3-7 s and never under 2, verticals straight except on a deliberate upward move, hard cuts or slow dissolves instead of whips, and no zoom punches on a building. In a 9:16 frame, use a full-screen crop of landscape footage for short beats only (720p cropped to 9:16 zooms about 2.7× and goes soft), otherwise show the film full-width in a band.

Explainers and avatar reels:
- Hook in motion within the first second. Open already moving; trim settling frames at the start of every clip.
- Change something on screen every 1–3 s: a cut, a push-in, a punch on an emphasis word, an insert, a label, a doodle.
- Shots are usually 2–5 s in motion-graphic explainers and up to ~7–9 s for avatar shots, as long as the frame keeps changing inside them.
- Slow zoom drift (1.02 → 1.07) keeps static shots and screen recordings alive.

## Transitions (one per cut, vary them)
| Transition | Feel | Length | Sound |
|---|---|---|---|
| Whip pan (horizontal) | fast sideways move with roll and horizontal blur | 0.25–0.35 s | whoosh |
| Match cut + white pop | continuity between similar shapes | ~0.12 s pop | hit / pop |
| Push-in / zoom-through | diving into the next scene | 0.35–0.45 s | heavy whoosh |
| Slide up / 3D slide | stacking scenes | 0.35 s | swoosh |
| Diagonal wipe with accent band | clean scene change | 0.35–0.4 s | swoosh |
| Punch with flash | emphasis, reveals | ~0.3 s | impact |
| Shatter / crack | breaking a problem (e.g. a frozen window) | 0.4–0.6 s | glass / glitch hit |
| Zoom-out reveal | showing context | ~0.4 s | whoosh |

- Strong, visible, eased (ease-in-out or ease-out). No light leaks unless the brand asks for them.
- Fire transitions on phrase boundaries, not mid-word.
- Avoid vertical whips unless the reference style uses them; horizontal whips read more naturally on phones.

## Horizontal-only whip blur (no ghosting)
A whip moves the frame by ~1000 px in a few frames. Multi-sample camera motion blur (e.g. averaging 5 samples across a wide shutter) then shows **several discrete copies** of the frame instead of a smear. Fixes:
1. **Directional blur, horizontal only.** In HTML/SVG/Remotion, apply an SVG filter to both outgoing and incoming layers:
   ```html
   <filter id="whipb" x="-30%" y="-5%" width="160%" height="110%" colorInterpolationFilters="sRGB">
     <feGaussianBlur stdDeviation="X 0"/>
   </filter>
   ```
   with `X = 30–34 * sin(pi * p)` where `p` goes 0 → 1 across the transition, so the blur peaks in the middle and is zero at both ends. The second value `0` keeps the blur horizontal.
2. Or exclude whips from any multi-sample motion-blur wrapper.
3. Or, if you must use sampled blur, raise the sample count (e.g. 12) and narrow the shutter (e.g. 90°) so samples merge into a smear.
4. In ffmpeg, a horizontal box blur approximates it for a short segment: `boxblur=lr=20:lp=1:cr=20:cp=1` animates poorly, so prefer rendering the whip in the compositor.

Check every whip on stills at its start, middle and end (e.g. three frames across the transition). You should see a smooth horizontal smear, never stacked copies.

## Backgrounds stay sharp
- No smeared dolly-zoom / vertigo effects unless the brief asks for one, and never on backgrounds behind a presenter.
- Do not add background blur or bokeh to generated shots; ask for deep focus in prompts.
- Depth-of-field blur is acceptable only on a deliberate background layer of a motion-graphic scene, never on the hero element.

## Motion quality
- No linear easing on spatial movement (linear only for rotation, progress bars, timers).
- Ease-out for entrances, ease-in for exits; exits about 65–75 % of the entrance duration.
- Durations: small pops 80–180 ms, cards 200–350 ms, scene reveals 400–600 ms, big reveals 600–1200 ms.
- Overshoot: 0 % for premium/serious, 2–5 % for feedback pops, more only for playful celebration.
- One focal point per beat; follow-through: labels trail their parent by 2–5 frames.
- Counters and odometers must land on the correct final value and hold it long enough to read.

## Density
Strong short-form explainers usually carry 3–4 layers per shot: background, depth/parallax layer, hero, and overlays (labels, doodles, captions). A single small card floating in empty space looks weak. Add depth with perspective-tilted windows, soft shadows, glow rims and parallax, but keep text legible.
