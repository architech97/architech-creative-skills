/**
 * Self-drawing white-pen strokes for Remotion, timed to word timestamps.
 *
 *   import {DrawOnStroke, wordStart, strokeStart} from './DrawOnStroke';
 *   const t = strokeStart(words, 'snappy');          // key word start minus 0.05 s
 *   <DrawOnStroke d="M..." start={t} duration={0.45} />
 *
 * Progress comes only from useCurrentFrame(), so every render is identical.
 * Solid strokes reveal along their length (pathLength=1 + strokeDashoffset).
 * Dotted strokes keep their round dots and are revealed by a moving mask instead.
 */
import React, {useId} from 'react';
import {Easing, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';

export type Word = {text?: string; word?: string; w?: string; start?: number; s?: number; end?: number; e?: number};

/** Accepts words_qa.py output ({words:[{text,start,end}]}) or raw Whisper words ({word,start,end}). */
export function wordStart(words: Word[] | {words?: Word[]; segments?: {words?: Word[]}[]}, match: string, occurrence = 0): number {
  const list: Word[] = Array.isArray(words)
    ? words
    : words.words ?? (words.segments ?? []).flatMap((s) => s.words ?? []);
  const norm = (x: string) => x.toLowerCase().replace(/[^\p{L}\p{N}]/gu, '');
  const hits = list.filter((w) => norm(w.text ?? w.word ?? w.w ?? '') === norm(match));
  const hit = hits[occurrence];
  if (!hit) throw new Error(`word "${match}" (#${occurrence}) not found in word timestamps`);
  const t = hit.start ?? hit.s;
  if (typeof t !== 'number') throw new Error(`word "${match}" has no start time`);
  return t;
}

/** Doodle style guide: start about 0.05 s before the key word. */
export const strokeStart = (words: Parameters<typeof wordStart>[0], match: string, lead = 0.05, occurrence = 0) =>
  Math.max(0, wordStart(words, match, occurrence) - lead);

export type DrawOnStrokeProps = {
  d: string;                 // SVG path data
  start: number;             // seconds on the composition timeline
  duration?: number;         // draw-on seconds, 0.3-0.6 per the doodle style guide
  out?: number;              // optional seconds to start a 0.25 s fade-out
  strokeWidth?: number;      // 6-9 px at 1080x1920
  color?: string;
  dotted?: boolean;          // round dots instead of a solid line
  dotGap?: number;           // px between dot centres
  shadow?: boolean;          // soft drop shadow for light backgrounds
  children?: React.ReactNode;
};

export const DrawOnStroke: React.FC<DrawOnStrokeProps> = ({
  d, start, duration = 0.45, out, strokeWidth = 8, color = '#FFFFFF', dotted = false,
  dotGap = 26, shadow = true, children,
}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const id = useId().replace(/:/g, '');
  const t = frame / fps;
  const p = interpolate(t, [start, start + duration], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic),
  });
  const fade = out === undefined ? 1 : interpolate(t, [out, out + 0.25], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  if (p <= 0 || fade <= 0) return null;
  const common = {d, fill: 'none', strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const};
  return (
    <g opacity={fade} style={shadow ? {filter: 'drop-shadow(0px 4px 3px rgba(0,0,0,0.28))'} : undefined}>
      {dotted ? (
        <>
          <mask id={`m${id}`} maskUnits="userSpaceOnUse">
            <path {...common} stroke="#fff" strokeWidth={strokeWidth * 4} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - p} />
          </mask>
          <path {...common} stroke={color} strokeWidth={strokeWidth} strokeDasharray={`0.01 ${dotGap}`} mask={`url(#m${id})`} />
        </>
      ) : (
        <path {...common} stroke={color} strokeWidth={strokeWidth} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - p} />
      )}
      {children}
    </g>
  );
};

/** Arrowhead that appears after the shaft: pass the last ~15 % of the draw as its window. */
export const ArrowHead: React.FC<{d: string; start: number; duration?: number; strokeWidth?: number; color?: string}> = ({
  d, start, duration = 0.1, strokeWidth = 8, color = '#FFFFFF',
}) => <DrawOnStroke d={d} start={start} duration={duration} strokeWidth={strokeWidth} color={color} />;

/** Full-frame SVG layer to place strokes in (1080x1920 by default). */
export const StrokeLayer: React.FC<{width?: number; height?: number; children: React.ReactNode}> = ({width = 1080, height = 1920, children}) => (
  <svg width={width} height={height} viewBox={`0 0 ${width} ${height}`} style={{position: 'absolute', inset: 0}}>
    {children}
  </svg>
);
