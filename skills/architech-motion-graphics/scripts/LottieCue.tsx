// Plays one Lottie animation from a cue frame, positioned in composition pixels.
import { Lottie, LottieAnimationData } from "@remotion/lottie";
import React from "react";
import { Sequence } from "remotion";

export const LottieCue: React.FC<{
  animationData: LottieAnimationData;
  startFrame: number;
  durationInFrames?: number;
  x: number;
  y: number;
  size: number;
  playbackRate?: number;
}> = ({ animationData, startFrame, durationInFrames = 45, x, y, size, playbackRate = 1 }) => (
  <Sequence from={startFrame} durationInFrames={durationInFrames} layout="none">
    <div style={{ position: "absolute", left: x, top: y, width: size, height: size }}>
      <Lottie animationData={animationData} loop={false} playbackRate={playbackRate} />
    </div>
  </Sequence>
);
