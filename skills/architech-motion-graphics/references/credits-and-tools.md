# Credits, tool choice and libraries skipped

This skill is original writing and code. The projects below informed it; none of their code, text or media is copied here. Check each project's current licence before using it directly.

## Tool choice

| Need | Use | Why |
|---|---|---|
| Graphics that end up as video | Remotion | React components rendered frame by frame; every value comes from the frame number |
| HTML/SVG motion with seekable timelines | [HyperFrames](https://github.com/heygen-com/hyperframes) | Optional Apache-2.0 renderer; hosted generation separate |
| Designer-made vector marks and icons | Lottie via `@remotion/lottie` | Vector, small files, plays frame-exact inside a render |
| A line that draws on a word | SVG path with `evolvePath` | No extra dependency; exact dash values |
| A standalone web figure that must also draw | two.js | One drawing API for SVG, Canvas and WebGL |
| An interactive canvas editor | Konva | Hit testing, dragging, layers |
| Exact geometry, graphs, dimension builds | Manim | See the explainer diagrams skill |
| Real 3D, lit buildings, fly-throughs | Blender | See the 2D/3D Render skill |
| A parametric fixture or fabrication solid | CadQuery, or the CAD tool already in the project | Keep the CAD app external. A mesh preview is not a fabrication release |
| Small looping demo for a README | gifenc | See the README demos skill |

## Credits

| Project | What it informed | Licence |
|---|---|---|
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | The renderer and its packages (`paths`, `lottie`, `transitions`) | [Remotion licence](https://www.remotion.dev/license): free for individuals and small companies, paid company licence above that |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | The idea of packaging frame-driven rules as agent guidance | No licence file found; credited link only, nothing reused |
| [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | The Lottie format and web player behind `@remotion/lottie` | MIT |
| [jonobr1/two.js](https://github.com/jonobr1/two.js) | Renderer-agnostic drawing as an alternative for strokes | MIT |
| [konvajs/konva](https://github.com/konvajs/konva) | Canvas scene graph as an alternative for strokes | MIT |
| [motiondivision/motion](https://github.com/motiondivision/motion) | Spring vocabulary (settle, bounce, visual duration) used in the timing notes | MIT |
| [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) | Naming motion-design looks, the idea of a written look brief and review rubric, and drawing any frame from a single time value | MIT |
| [yihui-dev/awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) | Examples of short films written entirely as code from one prompt, behind the code-made films section | MIT |
| [adrianhajdin/award-winning-website](https://github.com/adrianhajdin/award-winning-website) | Clip-path and scale scene changes, re-thought for frame progress | No licence file found; credited link only, nothing reused |
| [@ElevenCreative](https://x.com/ElevenCreative) | The idea of a labelled frame grid, and of patching only the span a note names | Public posts, no licence stated; wording in this skill is original |
| [gmidave/ai-motion-studio](https://github.com/gmidave/ai-motion-studio) | The idea of starting with a small tool set, checking each tool licence, and keeping upstream apps unvendored | LICENSE file is MIT for that repository's own scripts and docs, with a note that bundled tools keep mixed licences; GitHub labels the licence NOASSERTION. Credited as a reference link only; nothing copied |

## Considered and skipped

| Library | Why it isn't used here |
|---|---|
| [anime.js](https://github.com/juliangarnier/anime) (MIT) | Runs on its own clock; frames rendered in parallel or out of order come out wrong |
| [Ola](https://github.com/franciscop/ola) (MIT) | Interpolates against wall-clock time; same problem |
| [Shifty](https://github.com/jeremyckahn/shifty) (MIT) | A time-based tweening engine; same problem |
| [TweenJS](https://github.com/CreateJS/TweenJS) (MIT) | Ticker-driven tweens; same problem |
| [Motion Canvas](https://github.com/motion-canvas/motion-canvas) (MIT) | A good code-to-video tool, but it duplicates Remotion; running two renderers doubles the setup for no gain |
| [Lume](https://github.com/lume/lume) (MIT) | GPU 3D in HTML; Blender covers real 3D and Remotion covers 2.5D |

These are all fine libraries for interactive web pages. The objection is only to using them inside a frame-by-frame video render. If one is already in a project, drive it with a frame-derived time value and test that two renders of the same frame match.
