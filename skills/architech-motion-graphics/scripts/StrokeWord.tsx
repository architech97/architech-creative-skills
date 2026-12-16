// A pen line that draws itself from startFrame over drawFrames, then holds.
// Coordinates are in the composition's own pixels (viewBox = width x height).
import { evolvePath } from "@remotion/paths";
import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";

export const StrokeWord: React.FC<{
  d: string;
  startFrame: number;
  drawFrames?: number;
  width?: number;
  color?: string;
}> = ({ d, startFrame, drawFrames = 12, width = 6, color = "white" }) => {
  const frame = useCurrentFrame();
  const { width: w, height: h } = useVideoConfig();
  const progress = interpolate(frame, [startFrame, startFrame + drawFrames], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.out(Easing.cubic),
  });
  if (progress === 0) return null;
  const { strokeDasharray, strokeDashoffset } = evolvePath(progress, d);
  return (
    <AbsoluteFill>
      <svg viewBox={`0 0 ${w} ${h}`} width={w} height={h}>
        <path
          d={d}
          fill="none"
          stroke={color}
          strokeWidth={width}
          strokeLinecap="round"
          strokeLinejoin="round"
          strokeDasharray={strokeDasharray}
          strokeDashoffset={strokeDashoffset}
        />
      </svg>
    </AbsoluteFill>
  );
};
