<p align="center">
  <img src="assets/hero.svg" width="100%" alt="ArchiTECH Creative Skills. A brass line drawing of a classical facade draws itself on a dark drafting grid, beside the line: faithful renders, honest films, calm interfaces.">
</p>

<p align="center">
  <a href="#the-three-skills">Skills</a> &nbsp;·&nbsp;
  <a href="#motion-and-media-skills">Motion</a> &nbsp;·&nbsp;
  <a href="#see-it-in-motion">Demos</a> &nbsp;·&nbsp;
  <a href="#install">Install</a> &nbsp;·&nbsp;
  <a href="#try-it">Try it</a> &nbsp;·&nbsp;
  <a href="#how-they-work-together">Workflow</a> &nbsp;·&nbsp;
  <a href="#principles">Principles</a> &nbsp;·&nbsp;
  <a href="#questions">Questions</a> &nbsp;·&nbsp;
  <a href="#licence">Licence</a>
</p>

<!-- architech-docs-motion:v1 -->
Render, edit and design with evidence at every hand-off.

<details>
<summary><b>Pick a starting point</b></summary>

**Render → Edit → Design**

- [Choose a skill: 2D/3D Render](skills/architech-2d-3d-render/SKILL.md)
- [Choose a skill: Video Editor](skills/architech-video-editor/SKILL.md)
- [Choose a skill: UI/UX Design](skills/architech-ui-ux-design/SKILL.md)
- [Motion Graphics](skills/architech-motion-graphics/SKILL.md), [Explainer Diagrams](skills/architech-explainer-diagrams/SKILL.md), [Shot Direction](skills/architech-shot-direction/SKILL.md), [README Demos](skills/architech-readme-demos/SKILL.md)
- [The three skills](#the-three-skills)
- [See it in motion](#see-it-in-motion)
- [Install](#install)

</details>
<!-- /architech-docs-motion:v1 -->

Seven independent [Agent Skills](https://agentskills.io/specification) from ArchiTECH Design, an architecture and design practice. They take a creative brief from source assets to a deliverable someone else can verify, Three core skills render, edit and design; four motion and media skills feed them graphics, diagrams, generated shots and demo media. They share one way of working: the approved design is the source of truth, pictures say what they are, and nothing goes live without the owner's yes.

They work with Claude Code, Cursor, Codex and any agent that reads `SKILL.md` folders.

<p align="center">
  <b>7</b> skills &nbsp;·&nbsp; <b>67</b> prompt templates &nbsp;·&nbsp; <b>17</b> tested helper scripts &nbsp;·&nbsp; <b>1</b> shared rulebook &nbsp;·&nbsp; <b>0</b> trackers
</p>

## The three skills

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="skills/architech-2d-3d-render/SKILL.md"><img src="assets/card-render.svg" width="100%" alt="2D/3D Render card: a white massing model draws in and takes on stone and glass."></a>
      <p><b>2D/3D Render</b><br>Faithful photoreal and presentation renders, rendered plans, sections, axonometric and exploded views, boards, and a free Blender pipeline. 67 prompt templates, a source-versus-render checklist and a comparison script.</p>
      <p><a href="skills/architech-2d-3d-render/SKILL.md">Open the skill →</a></p>
    </td>
    <td width="33%" valign="top">
      <a href="skills/architech-video-editor/SKILL.md"><img src="assets/card-video.svg" width="100%" alt="Video Editor card: a phone frame plays a reel with a progress line, a white pen circle and captions lighting up word by word."></a>
      <p><b>Video Editor</b><br>Narrated reels, Shorts, explainers and walkthroughs cut to the words: speech QA, kinetic captions, white-pen doodles, three house looks, sound at -14 LUFS and delivery exports, with seven tested helpers.</p>
      <p><a href="skills/architech-video-editor/SKILL.md">Open the skill →</a></p>
    </td>
    <td width="33%" valign="top">
      <a href="skills/architech-ui-ux-design/SKILL.md"><img src="assets/card-ui.svg" width="100%" alt="UI/UX Design card: a page wireframe fills in while a brass underline moves between navigation links."></a>
      <p><b>UI/UX Design</b><br>Sites, portfolios, product pages and apps that look designed on purpose: a locked DESIGN.md, an audit-first review with nine craft passes, page playbooks, motion, accessibility and a draft-PR workflow.</p>
      <p><a href="skills/architech-ui-ux-design/SKILL.md">Open the skill →</a></p>
    </td>
  </tr>
</table>

Rules every skill shares (consent, truth and labelling, voice, colour and type, the verification record, human scale) live once, in [shared/architech-house.md](shared/architech-house.md). Each skill folder also has a README with its requirements and example prompts.

<details>
<summary><b>Inside 2D/3D Render</b>: 4 references, 3 scripts</summary>
<br>

| File | What it gives the agent |
| --- | --- |
| [prompt-framework.md](skills/architech-2d-3d-render/references/prompt-framework.md) | Prompt blocks, reference roles, iteration, people, materials and a drift table |
| [prompt-library.md](skills/architech-2d-3d-render/references/prompt-library.md) | 67 templates in 13 groups, from clay to photoreal and drawings to boards |
| [qa-checklist.md](skills/architech-2d-3d-render/references/qa-checklist.md) | Ten-section source-versus-render check and a run log |
| [blender-3d-pipeline.md](skills/architech-2d-3d-render/references/blender-3d-pipeline.md) | Free Blender route: setup, walkthrough camera, asset library |
| [side_by_side.py](skills/architech-2d-3d-render/scripts/side_by_side.py) | Side by side, a 50% overlay and an edge check to spot drift |
| [blender_mcp_headless.sh](skills/architech-2d-3d-render/scripts/blender_mcp_headless.sh), [blender_mcp_client.py](skills/architech-2d-3d-render/scripts/blender_mcp_client.py) | Drive a local Blender without opening its window |

</details>

<details>
<summary><b>Inside Video Editor</b>: 12 references, 12 scripts</summary>
<br>

| File | What it gives the agent |
| --- | --- |
| [script-and-formats.md](skills/architech-video-editor/references/script-and-formats.md), [looks.md](skills/architech-video-editor/references/looks.md) | Script shapes, formats and the Doodle, Monograph and Grid looks |
| [captions.md](skills/architech-video-editor/references/captions.md), [doodle-style-guide.md](skills/architech-video-editor/references/doodle-style-guide.md) | Word-timed captions, safe zones and the white-pen style |
| [transitions-and-motion.md](skills/architech-video-editor/references/transitions-and-motion.md), [audio-and-sound.md](skills/architech-video-editor/references/audio-and-sound.md) | Two pacings, wipes, music beds and loudness |
| [ffmpeg-recipes.md](skills/architech-video-editor/references/ffmpeg-recipes.md) | Framing, progress line, wipe and the export table |
| [generation-prompts.md](skills/architech-video-editor/references/generation-prompts.md) | Avatar and B-roll prompts with a realism block |
| [qa-checklist.md](skills/architech-video-editor/references/qa-checklist.md), [thumbnails-and-post-copy.md](skills/architech-video-editor/references/thumbnails-and-post-copy.md), [reference-libraries.md](skills/architech-video-editor/references/reference-libraries.md) | Per-clip review, covers, post copy and tool notes |
| [words_qa.py](skills/architech-video-editor/scripts/words_qa.py), [captions_ass.py](skills/architech-video-editor/scripts/captions_ass.py) | Speech check against the script, then styled captions |
| [doodle_overlay.py](skills/architech-video-editor/scripts/doodle_overlay.py), [contact_sheet.sh](skills/architech-video-editor/scripts/contact_sheet.sh) | Transparent pen overlays and a frame grid for review |
| [loudness_check.sh](skills/architech-video-editor/scripts/loudness_check.sh), [loudnorm_2pass.sh](skills/architech-video-editor/scripts/loudnorm_2pass.sh), [export_delivery.sh](skills/architech-video-editor/scripts/export_delivery.sh) | Measure, normalise to -14 LUFS and export |
| [animation-extensions.md](skills/architech-video-editor/references/animation-extensions.md) | Optional Lottie doodles, self-drawing strokes, Manim beats and README GIFs |
| [lottie_doodles.py](skills/architech-video-editor/scripts/lottie_doodles.py), [LottieDoodle.tsx](skills/architech-video-editor/scripts/remotion/LottieDoodle.tsx), [DrawOnStroke.tsx](skills/architech-video-editor/scripts/remotion/DrawOnStroke.tsx) | White-pen doodles as Lottie JSON, and doodle strokes timed to words |
| [manim_explainer.py](skills/architech-video-editor/scripts/manim_explainer.py), [make_demo_gif.mjs](skills/architech-video-editor/scripts/make_demo_gif.mjs) | Transparent Manim beats for the cut, and a README demo GIF |

</details>

<details>
<summary><b>Inside UI/UX Design</b>: 9 references</summary>
<br>

| File | What it gives the agent |
| --- | --- |
| [design-system.md](skills/architech-ui-ux-design/references/design-system.md), [house-style.md](skills/architech-ui-ux-design/references/house-style.md) | A DESIGN.md template and the house look |
| [anti-slop-audit.md](skills/architech-ui-ux-design/references/anti-slop-audit.md) | Nine craft passes, the tells of generic pages and a score |
| [page-structure.md](skills/architech-ui-ux-design/references/page-structure.md) | Page order, 3D viewers and image handling |
| [motion-interaction.md](skills/architech-ui-ux-design/references/motion-interaction.md), [accessibility-performance.md](skills/architech-ui-ux-design/references/accessibility-performance.md) | Calm motion, reduced motion, contrast and page speed |
| [review-pr-workflow.md](skills/architech-ui-ux-design/references/review-pr-workflow.md), [ui-qa.md](skills/architech-ui-ux-design/references/ui-qa.md) | Draft PRs, previews and the checks before anything ships |
| [credits-and-tools.md](skills/architech-ui-ux-design/references/credits-and-tools.md) | Sources and tool licences |

</details>

## Motion and media skills

| Skill | What it does |
| --- | --- |
| [Motion Graphics](skills/architech-motion-graphics/SKILL.md) | Code-made graphics that render the same every time: pen strokes that draw on the spoken word, Lottie overlays, scene transitions, cards and motion-design looks. Two tested helpers and two components. |
| [Explainer Diagrams](skills/architech-explainer-diagrams/SKILL.md) | Geometry-exact animated diagrams timed to the voice: dimensions and areas, plan to section, load paths, sun angles, setbacks and phasing, with every number computed in the scene. |
| [Shot Direction](skills/architech-shot-direction/SKILL.md) | Time-coded prompts for generated shots, locks that keep a building or a person exact, video-to-video swaps, moves and restyles from a target frame, and a beat checker. |
| [README Demos](skills/architech-readme-demos/SKILL.md) | Small, honest demo media for repositories and docs: looping GIFs, animated SVG that respects reduced motion, process breakdowns, and a media checker. |

<details>
<summary><b>Inside Motion Graphics</b>: 6 references, 3 scripts</summary>
<br>

| File | What it gives the agent |
| --- | --- |
| [frame-driven-animation.md](skills/architech-motion-graphics/references/frame-driven-animation.md) | Interpolate, springs, timing numbers, structure and a determinism checklist |
| [word-timed-strokes.md](skills/architech-motion-graphics/references/word-timed-strokes.md), [lottie-overlays.md](skills/architech-motion-graphics/references/lottie-overlays.md) | Lines that draw on a word, and Lottie marks played frame by frame |
| [scene-transitions.md](skills/architech-motion-graphics/references/scene-transitions.md), [style-presets.md](skills/architech-motion-graphics/references/style-presets.md) | Clip-path and scale transitions, a four-part look brief and seven looks |
| [credits-and-tools.md](skills/architech-motion-graphics/references/credits-and-tools.md) | Tool choice, sources and licences, and the libraries skipped |
| [word_cues.py](skills/architech-motion-graphics/scripts/word_cues.py), [StrokeWord.tsx](skills/architech-motion-graphics/scripts/StrokeWord.tsx), [LottieCue.tsx](skills/architech-motion-graphics/scripts/LottieCue.tsx) | Word timestamps to a cue table, then the stroke and Lottie components |

</details>

<details>
<summary><b>Inside Explainer Diagrams, Shot Direction and README Demos</b>: 6 references, 4 scripts</summary>
<br>

| File | What it gives the agent |
| --- | --- |
| [beat-catalogue.md](skills/architech-explainer-diagrams/references/beat-catalogue.md), [manim-render-and-timing.md](skills/architech-explainer-diagrams/references/manim-render-and-timing.md) | Nine diagram beats with truth checks; vertical setup, timing and rendering |
| [explainer_beats.py](skills/architech-explainer-diagrams/scripts/explainer_beats.py) | A room-area beat whose labels are computed from the source numbers |
| [timecoded-prompts.md](skills/architech-shot-direction/references/timecoded-prompts.md), [video-to-video-changes.md](skills/architech-shot-direction/references/video-to-video-changes.md) | Beat-by-beat prompts with locks; swap, move and restyle from a target frame |
| [beat_prompt.py](skills/architech-shot-direction/scripts/beat_prompt.py) | Checks beat timing and locks, then prints the prompt |
| [demo-gifs.md](skills/architech-readme-demos/references/demo-gifs.md), [readme-motion.md](skills/architech-readme-demos/references/readme-motion.md) | GIF formats, encoding and budgets; animated SVG that GitHub shows safely |
| [frames_to_gif.mjs](skills/architech-readme-demos/scripts/frames_to_gif.mjs), [check_readme_media.py](skills/architech-readme-demos/scripts/check_readme_media.py) | Encode a looping GIF, then check sizes, SVG safety and alt text |

</details>

## See it in motion

<p align="center">
  <a href="skills/architech-2d-3d-render/SKILL.md"><img src="assets/demo-render-reveal.svg" width="100%" alt="Source versus render: a brass wipe slides across a house elevation, line drawing on one side and the same house at blue hour on the other, while four checks tick: geometry, openings, camera, labelled AI-finished."></a>
</p>
<p align="center"><sub><b>Render.</b> The wipe shows the rule: the render changes light and surfaces, never the design.</sub></p>

<p align="center">
  <a href="skills/architech-video-editor/SKILL.md"><img src="assets/demo-reel-looks.svg" width="100%" alt="Three phone frames caption the same line word by word in the Doodle, Monograph and Grid looks, beside a loudness meter reading minus 14 LUFS."></a>
</p>
<p align="center"><sub><b>Video.</b> One script, three house looks, captions timed to each spoken word.</sub></p>

<p align="center">
  <a href="skills/architech-ui-ux-design/SKILL.md"><img src="assets/demo-ui-audit.svg" width="100%" alt="A generic page gets three audit pins, gradient blob, vague headline and icon card grid, then an arrow leads to a calm page with a real project image, a serif heading and a project list."></a>
</p>
<p align="center"><sub><b>UI/UX.</b> Audit first, then design: the generic tells go, real work comes first.</sub></p>

## How they work together

<p align="center"><img src=".github/architech-brand/readme-motion.svg" width="840" alt="From source to final. Render, edit and design with evidence at every hand-off. Render, Edit, Design."></p>

<details>
<summary>Original Render → Video → Site diagram</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/workflow-dark.svg">
  <img src="assets/workflow.svg" width="100%" alt="Workflow: a brass dot travels from Render, where the still is checked against the source, to Video, where it is cut to the words, to Site, where it is placed in a calm case study.">
</picture>

</details>

Render verifies a still against the source scene. Video Editor takes only that still and its source record into a captioned cut. UI/UX Design places it in a responsive case study with a still fallback and reduced-motion support. Motion Graphics and Explainer Diagrams make inserts the Video Editor cuts in, Shot Direction supplies generated clips with their checks, and README Demos turns finished work into repository media. Each skill also works alone.

<details>
<summary><b>The hand-off, step by step</b></summary>
<br>

```mermaid
flowchart LR
  A[Source model or drawing<br/>revision named] --> B[2D/3D Render]
  B --> C{Matches the source?}
  C -- no --> B
  C -- yes --> D[Still plus source record]
  D --> E[Video Editor]
  E --> F{Words, captions,<br/>loudness pass?}
  F -- no --> E
  F -- yes --> G[Review copy]
  D --> H[UI/UX Design]
  G --> H
  H --> I[Draft PR and preview]
  I --> J((Owner says yes))
```

Every loop ends in a check, and nothing past the last box happens without the owner.

</details>

## Install

Build a self-contained zip for each skill. Each zip holds the skill, the shared rules and the licence.

```bash
git clone https://github.com/architech97/architech-creative-skills
cd architech-creative-skills
python3 scripts/build_skill_zips.py        # writes dist/<skill>.zip
```

<details>
<summary><b>Claude Code</b></summary>
<br>

Unzip into `~/.claude/skills/` to use a skill everywhere, or into `.claude/skills/` inside one project. Start a new session and ask for the skill by name.

</details>

<details>
<summary><b>Cursor</b></summary>
<br>

Unzip into `.cursor/skills/` in the project, then mention the skill in your request.

</details>

<details>
<summary><b>Codex and other agents</b></summary>
<br>

Put the folder in the skills directory your agent documents. If it doesn't load skills natively, attach the folder's Markdown files and ask it to follow `SKILL.md`.

</details>

Copying a folder straight from `skills/` also works when `shared/` sits two levels above it, as it does here.

## Try it

<details open>
<summary><b>Render</b>: a faithful blue-hour still</summary>

```text
Use the ArchiTECH 2D/3D Render skill. Here is a screenshot of my house model at revision B.
Make a photoreal blue-hour version that keeps the geometry, fixtures and camera exactly as
in the source, then give me a side-by-side QA check against the screenshot.
```

</details>

<details>
<summary><b>Video</b>: a 30-second launch reel</summary>

```text
With the ArchiTECH Video Editor skill, cut a 30-second launch reel from walk.mp4 in the
Monograph look, caption it from script.txt, and send me the review copy and the QA results.
Don't post it.
```

</details>

<details>
<summary><b>UI/UX</b>: an audit with no changes</summary>

```text
Audit the portfolio pages against DESIGN.md with the ArchiTECH UI/UX Design skill and report
what looks generic or off-brand. Don't change anything.
```

</details>

<details>
<summary><b>Motion</b>: a pen stroke on the spoken word</summary>

```text
Use the ArchiTECH Motion Graphics skill. Underline "facade" and circle the window on "light"
from words.json, as a transparent 1080x1920 overlay. Show me stills at each cue first.
```

</details>

Tell the assistant the audience, the goal, the source assets or revision, what must not change, and whether you want a plan, a draft, a local test or an export.

## Principles

- **Only surfaces, light and air change.** Renders and films present the design; they never alter it.
- **Say what a picture is.** Visualisations, concepts and AI-finished images are labelled as such, and nothing is measured from them.
- **One accent, used small.** Calm type, real work first, no hype and no sales lines.
- **Check the actual file.** Every deliverable is reopened and checked, and anything not checked is reported as not verified.
- **Drafts until you say yes.** These files don't install tools, grant access, spend credits, publish anything or change live sites.

<details>
<summary><b>What's inside the repository</b></summary>
<br>


```text
architech-creative-skills/
├── shared/architech-house.md        rules every skill shares
├── skills/
│   ├── architech-2d-3d-render/       SKILL.md, 4 references, 3 scripts
│   ├── architech-video-editor/       SKILL.md, 11 references, 7 scripts
│   ├── architech-ui-ux-design/       SKILL.md, 9 references
│   ├── architech-motion-graphics/    SKILL.md, 6 references, 3 scripts
│   ├── architech-explainer-diagrams/ SKILL.md, 2 references, 1 script
│   ├── architech-shot-direction/     SKILL.md, 2 references, 1 script
│   └── architech-readme-demos/       SKILL.md, 2 references, 2 scripts
├── scripts/
│   ├── check_bundle.py              static checks, including a no-repeat check
│   └── build_skill_zips.py          self-contained zips in dist/
└── assets/                          the animated graphics on this page
```

</details>

## Questions

<details>
<summary><b>Do I need paid tools?</b></summary>
<br>

No. Every workflow has a free route: Blender for 3D, ffmpeg and faster-whisper for video, and plain HTML and CSS for sites. Paid image and video generators are optional, and the skills ask before spending credits.

</details>

<details>
<summary><b>Will the agent change my design or post anything?</b></summary>
<br>

No. Renders may change light, surfaces and air only, and every skill stops at a draft, a review copy or a preview until you say yes.

</details>

<details>
<summary><b>Can I use one skill without the others?</b></summary>
<br>

Yes. Each zip is self-contained and carries its own copy of the shared rules.

</details>

<details>
<summary><b>Why do the graphics stay still on my screen?</b></summary>
<br>

They respect your system's reduced-motion setting. Turn it off to see them move.

</details>

<p align="right"><a href="#readme">Back to top ↑</a></p>

## Verification

`python3 scripts/check_bundle.py` (Python 3.9+) checks the folders, metadata, linked references and scripts, the shared rules link, local links, and that no substantial line appears twice anywhere in the bundle. It doesn't run an assistant or judge a produced video, render or site. The synthetic examples inside each skill are test cases, not claims that any tool or project has passed them.

## Credits

The workflows, templates, examples and graphics are original. The nine craft passes in the UI/UX skill are adapted from [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The realism blocks for AI video follow widely shared public advice on making AI video look real, rewritten in our own words. The motion and media skills are original writing and code informed by public projects, each credited with its licence in the skill: [Remotion](https://github.com/remotion-dev/remotion) (Remotion licence), [Lottie](https://github.com/airbnb/lottie-web), [two.js](https://github.com/jonobr1/two.js), [Konva](https://github.com/konvajs/konva), [Motion](https://github.com/motiondivision/motion), [Manim Community](https://github.com/ManimCommunity/manim), [gifenc](https://github.com/mattdesl/gifenc), [mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15), [awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos), [NullMotion](https://github.com/blixvip/NullMotion), [awesome-seedance](https://github.com/ZeroLu/awesome-seedance) and [Scenario's skills](https://github.com/scenario-labs/skills) (all MIT), and [Blender](https://www.blender.org/) (GPL). Projects without a licence file, such as [remotion-dev/skills](https://github.com/remotion-dev/skills) and [award-winning-website](https://github.com/adrianhajdin/award-winning-website), are credited links only; nothing from them is reused. Third-party tools and references keep their own licences, listed in each skill. No private files, client or employer work, media, fonts or component code are included.

## Licence

MIT for this repository's own text, code and graphics. See [LICENSE](LICENSE).

<p align="center"><sub>Made by ArchiTECH Design. The graphics on this page are plain animated SVG and stay still when your system asks for reduced motion.</sub></p>

<!-- architech-readme-brand -->
<p align="center"><a href="https://architechdesign.in/"><img src=".github/architech-brand/architech-brass.png" alt="ArchiTECH Design" width="146"></a><br><a href="https://architechdesign.in/">architechdesign.in</a></p>
<!-- /architech-readme-brand -->
