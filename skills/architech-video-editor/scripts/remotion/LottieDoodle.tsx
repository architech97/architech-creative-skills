/**
 * Lottie doodle layer for Remotion (@remotion/lottie, lottie-web underneath).
 * Plays a Lottie JSON frame by frame (goToAndStop on the Remotion frame), so it is deterministic.
 *
 *   import sparkle from './lottie/doodle-sparkle.json';
 *   <LottieDoodle data={sparkle} x={700} y={300} size={320} start={0.6} />
 *
 * Make the JSON with scripts/lottie_doodles.py (original white-pen doodles, no third-party licence).
 */
import React from 'react';
import {Lottie, type LottieAnimationData} from '@remotion/lottie';
import {Sequence, useVideoConfig} from 'remotion';

export const LottieDoodle: React.FC<{
  data: LottieAnimationData;
  x: number;            // centre x, px
  y: number;            // centre y, px
  size?: number;        // px, square
  start?: number;       // seconds on the timeline (e.g. key word minus 0.05 s)
  playbackRate?: number;
  rotate?: number;      // degrees
  shadow?: boolean;
}> = ({data, x, y, size = 320, start = 0, playbackRate = 1, rotate = 0, shadow = true}) => {
  const {fps} = useVideoConfig();
  const from = Math.round(start * fps);
  const len = Math.ceil(((data.op - Number(data.ip ?? 0)) / data.fr) * fps / playbackRate) + 1;
  return (
    <Sequence from={from} durationInFrames={len} layout="none">
      <Lottie
        animationData={data}
        playbackRate={playbackRate}
        style={{
          position: 'absolute', left: x - size / 2, top: y - size / 2, width: size, height: size,
          transform: `rotate(${rotate}deg)`,
          filter: shadow ? 'drop-shadow(0px 4px 3px rgba(0,0,0,0.28))' : undefined,
        }}
      />
    </Sequence>
  );
};
