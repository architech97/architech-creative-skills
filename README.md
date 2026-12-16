<p align="center">
  <img src="assets/hero.svg" width="100%" alt="ArchiTECH Creative Skills. A brass line drawing of a classical facade draws itself on a dark drafting grid, beside the line: faithful renders, honest films, calm interfaces.">
</p>

<p align="center">
  <a href="#the-three-skills">Skills</a> &nbsp;·&nbsp;
  <a href="#install">Install</a> &nbsp;·&nbsp;
  <a href="#try-it">Try it</a> &nbsp;·&nbsp;
  <a href="#how-they-work-together">Workflow</a> &nbsp;·&nbsp;
  <a href="#principles">Principles</a> &nbsp;·&nbsp;
  <a href="#licence">Licence</a>
</p>

Three independent [Agent Skills](https://agentskills.io/specification) from ArchiTECH Design, an architecture and design practice. They take a creative brief from source assets to a deliverable someone else can verify, and they share one way of working: the approved design is the source of truth, pictures say what they are, and nothing goes live without the owner's yes.

They work with Claude Code, Cursor, Codex and any agent that reads `SKILL.md` folders.

## The three skills

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="skills/architech-2d-3d-render/SKILL.md"><img src="assets/card-render.svg" width="100%" alt="2D/3D Render card: a white massing model draws in and takes on stone and glass."></a>
      <p><b>2D/3D Render</b><br>Faithful photoreal and presentation renders, rendered plans, sections, axonometric and exploded views, boards, and a free Blender pipeline. 67 prompt templates, a source-versus-render checklist and a comparison script.</p>
    </td>
    <td width="33%" valign="top">
      <a href="skills/architech-video-editor/SKILL.md"><img src="assets/card-video.svg" width="100%" alt="Video Editor card: a phone frame plays a reel with a progress line, a white pen circle and captions lighting up word by word."></a>
      <p><b>Video Editor</b><br>Narrated reels, Shorts, explainers and walkthroughs cut to the words: speech QA, kinetic captions, white-pen doodles, three house looks, sound at -14 LUFS and delivery exports, with seven tested helpers.</p>
    </td>
    <td width="33%" valign="top">
      <a href="skills/architech-ui-ux-design/SKILL.md"><img src="assets/card-ui.svg" width="100%" alt="UI/UX Design card: a page wireframe fills in while a brass underline moves between navigation links."></a>
      <p><b>UI/UX Design</b><br>Sites, portfolios, product pages and apps that look designed on purpose: a locked DESIGN.md, an audit-first review with nine craft passes, page playbooks, motion, accessibility and a draft-PR workflow.</p>
    </td>
  </tr>
</table>

Rules all three share (consent, truth and labelling, voice, colour and type, the verification record, human scale) live once, in [shared/architech-house.md](shared/architech-house.md). Each skill folder also has a README with its requirements and example prompts.

## How they work together

<p align="center">
  <img src="assets/workflow.svg" width="100%" alt="Workflow: a brass dot travels from Render, where the still is checked against the source, to Video, where it is cut to the words, to Site, where it is placed in a calm case study.">
</p>

Render verifies a still against the source scene. Video Editor takes only that still and its source record into a captioned cut. UI/UX Design places it in a responsive case study with a still fallback and reduced-motion support. Each skill also works alone.

## Install

Download a skill zip from the [latest release](https://github.com/architech97/architech-creative-skills/releases/latest), or build them yourself. Each zip already holds the shared rules and the licence.

```bash
git clone https://github.com/architech97/architech-creative-skills
cd architech-creative-skills
python3 scripts/build_skill_zips.py        # writes dist/<skill>.zip
```

| Agent | Where the skill folder goes |
| --- | --- |
| Claude Code | `~/.claude/skills/` for you, or `.claude/skills/` in a project |
| Cursor | `.cursor/skills/` in a project |
| Codex and others | The skills directory your agent documents |

If your agent doesn't load skills natively, attach the folder's Markdown files and ask it to follow `SKILL.md`. Copying a folder straight from `skills/` also works when `shared/` sits two levels above it, as it does here.

## Try it

```text
Use the ArchiTECH 2D/3D Render skill. Here is a screenshot of my house model at revision B.
Make a photoreal blue-hour version that keeps the geometry, fixtures and camera exactly as
in the source, then give me a side-by-side QA check against the screenshot.
```

```text
With the ArchiTECH Video Editor skill, cut a 30-second launch reel from walk.mp4 in the
Monograph look, caption it from script.txt, and send me the review copy and the QA results.
Don't post it.
```

```text
Audit the portfolio pages against DESIGN.md with the ArchiTECH UI/UX Design skill and report
what looks generic or off-brand. Don't change anything.
```

Tell the assistant the audience, the goal, the source assets or revision, what must not change, and whether you want a plan, a draft, a local test or an export.

## Principles

- **Only surfaces, light and air change.** Renders and films present the design; they never alter it.
- **Say what a picture is.** Visualisations, concepts and AI-finished images are labelled as such, and nothing is measured from them.
- **One accent, used small.** Calm type, real work first, no hype and no sales lines.
- **Check the actual file.** Every deliverable is reopened and checked, and anything not checked is reported as not verified.
- **Drafts until you say yes.** These files don't install tools, grant access, spend credits, publish anything or change live sites.

## What's inside

```text
architech-creative-skills/
├── shared/architech-house.md        rules all three skills share
├── skills/
│   ├── architech-2d-3d-render/       SKILL.md, 4 references, 3 scripts
│   ├── architech-video-editor/       SKILL.md, 11 references, 7 scripts
│   └── architech-ui-ux-design/       SKILL.md, 9 references
├── scripts/
│   ├── check_bundle.py              static checks, including a no-repeat check
│   └── build_skill_zips.py          self-contained zips in dist/
└── assets/                          the animated graphics on this page
```

## Verification

`python3 scripts/check_bundle.py` (Python 3.9+) checks the folders, metadata, linked references and scripts, the shared rules link, local links, and that no substantial line appears twice anywhere in the bundle. It doesn't run an assistant or judge a produced video, render or site. The synthetic examples inside each skill are test cases, not claims that any tool or project has passed them.

## Credits

The workflows, templates, examples and graphics are original. The nine craft passes in the UI/UX skill are adapted from [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The realism blocks for AI video follow widely shared public advice on making AI video look real, rewritten in our own words. Third-party tools and references keep their own licences, listed in each skill. No private files, client or employer work, media, fonts or component code are included.

## Licence

MIT for this repository's own text, code and graphics. See [LICENSE](LICENSE).

<p align="center"><sub>Made by ArchiTECH Design. The graphics on this page are plain animated SVG and stay still when your system asks for reduced motion.</sub></p>
