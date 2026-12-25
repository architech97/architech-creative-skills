# Sources

This file credits the specifications, tools and public projects that informed ArchiTECH Creative Skills. It does not republish third-party skill bundles or media. Four mesh-audit helpers are adapted under MIT with the upstream copyright and permission notice retained in each file. Each skill keeps its own licence notes. The pack itself is MIT; see [LICENSE](LICENSE).

## Specifications and installers

- [Agent Skills specification](https://agentskills.io/specification): `SKILL.md` frontmatter, folder layout and progressive disclosure. Every skill in this pack follows that format.
- [vercel-labs/skills](https://github.com/vercel-labs/skills): the open `npx skills add` installer documented in the README.
- [Agent Plugins specification 1.0.0](https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.0.0.md): portable root `plugin.json`.
- [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins): Codex marketplace file at `.agents/plugins/marketplace.json`, `codex plugin marketplace add`, and the `.codex-plugin/plugin.json` compatibility manifest.
- [Claude Code plugin manifest](https://code.claude.com/docs/en/plugins/manifest-reference) and [marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference): `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`.

## Packaging and discovery inspiration

- [101-percent-of-astra-6.3](https://github.com/51bodila/101-percent-of-astra-6.3) (MIT): packaging, discovery and developer-UX patterns only. This pack borrows the ideas of a pick-a-skill table, compact skill index, one-paste install prompt, plugin marketplace commands, a short `AGENTS.md` routing block, a `SOURCES.md` credit file, and CI that validates manifests and skill metadata. None of that repository's skills, installer scripts, profile or rule text is copied here.

## Design review and method credits

The [design skill review](docs/design-skill-review.md) records the first public skill shortlist. The [extended reference library](docs/extended-reference-library.md) maps later passes onto editorial diagrams, browser decks, matched breakdowns, export QA, web showcases, CPU-first stills, critique, human-voice copy, photo-to-blueprint concepts and tool preflight. Upstream installers, hooks and example code were not imported.

- [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): the nine craft passes in the UI/UX skill are adapted from this work.
- [Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design), [Taste Skill](https://github.com/Leonxlnx/taste-skill), [Impeccable](https://github.com/pbakaus/impeccable), [Hallmark](https://github.com/Nutlope/hallmark), [ibelick/skills](https://github.com/ibelick/skills), [Emil Kowalski skills](https://github.com/emilkowalski/skills), [Hairline](https://github.com/lucasmarkes/hairline), [Anatomy](https://github.com/wheresryan22/anatomy), [Astryx](https://github.com/meta/astryx) and [21st.dev Magic](https://github.com/21st-dev/magic-mcp): method references for the design review. No text, themes or assets from those projects are included.

The Blender mesh checks are adapted from [OpenVibeModel](https://github.com/Somiona/OpenVibeModel) (MIT); see the individual helper headers. The [spatial workflow credits](skills/architech-creative/references/routes.md#reference-credits) identify the public making-of notes, not bundled implementations.

## Motion, media and production tools

These projects informed original writing and code. Licences stay with the upstream projects.

- [Remotion](https://github.com/remotion-dev/remotion) (Remotion licence), [Lottie](https://github.com/airbnb/lottie-web), [two.js](https://github.com/jonobr1/two.js), [Konva](https://github.com/konvajs/konva), [Motion](https://github.com/motiondivision/motion), [Manim Community](https://github.com/ManimCommunity/manim), [gifenc](https://github.com/mattdesl/gifenc), [mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15), [awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos), [NullMotion](https://github.com/blixvip/NullMotion), [awesome-seedance](https://github.com/ZeroLu/awesome-seedance) and [Scenario's skills](https://github.com/scenario-labs/skills) (all MIT except Remotion as noted).
- [Blender](https://www.blender.org/) (GPL): optional free 3D route.
- [Prisma](https://github.com/Mdx2025/prisma-render) (Apache-2.0): optional CPU path tracer for locked GLB stills. It is not bundled.
- [python-pptx](https://github.com/scanny/python-pptx) (MIT), [Playwright](https://github.com/microsoft/playwright) (Apache-2.0), and typefaces under the [SIL Open Font License 1.1](https://openfontlicense.org/).
- [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO), [OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO), [OpenEXR](https://github.com/AcademySoftwareFoundation/openexr), [glTF Validator](https://github.com/KhronosGroup/glTF-Validator), [QCTools](https://github.com/bavc/qctools), [BagIt](https://github.com/LibraryOfCongress/bagit-python), [HyperFrames](https://github.com/heygen-com/hyperframes), [Vega-Lite](https://github.com/vega/vega-lite), [Typst accessibility](https://typst.app/docs/guides/accessibility/), [RO-Crate](https://github.com/ResearchObject/ro-crate) and [C2PA](https://spec.c2pa.org/specifications/specifications/2.3/explainer/Explainer.html): production-handoff references listed in the design review.

Projects without a licence file, such as [remotion-dev/skills](https://github.com/remotion-dev/skills) and [award-winning-website](https://github.com/adrianhajdin/award-winning-website), are credited links only. Nothing from them is reused.

Searchable design data, critique vocabulary, tactile motion and automated anti-generic checks were inspired by [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (MIT), [hallmark](https://github.com/Nutlope/hallmark) (MIT), [taste-skill](https://github.com/Leonxlnx/taste-skill) (MIT), [impeccable](https://github.com/pbakaus/impeccable) (Apache-2.0), [emilkowalski/skills](https://github.com/emilkowalski/skills) (MIT) and [frontend-slides](https://github.com/zarazhangrui/frontend-slides). None of their text, data or code is reused.

Human-voice copy cleanup is informed by [Humanizer](https://github.com/blader/humanizer) (MIT). The keep-the-helper-small rule is informed by [Ponytail](https://github.com/DietrichGebert/ponytail) (MIT). The [Anthropic skills](https://github.com/anthropics/skills) repository root is a packaging link only.

No private files, client work, personal paths, credentials or third-party skill folders are included.

## Curated production methods

[Maverick AI public resources](https://mavgpt.ai/resources) informed the [production reference guide](docs/production-reference-guide.md) and original scenario guidance for motion, editable models, style observation, alternative art direction, instructional visuals and scoped work orders. The linked guide catalogue and third-party products are references only; no prompt collections, installers, footage or upstream source code are redistributed.

## Visual realism and pattern-stacking references

- [Mina Sato](https://www.instagram.com/reel/DhWQbNsoSfY/): visual critique of recurring interface patterns. Used as a prompt for evidence-based review, not a rule to abandon a brand's palette or typography.
- [Ali](https://www.instagram.com/reel/DhVKMwOzeMP/): a visual demonstration of material, lighting and camera effects. Informs conditional applicability and motion checks; no footage, prompts or shader code imported.

## Google design, media and agent-workflow credits

Public repositories below were read for method. Guidance in this pack is original. No skill folders, CLIs, MCP servers, sample brands, model SDKs or plugin commands are copied.

- [google-labs-code/design.md](https://github.com/google-labs-code/design.md) (Apache-2.0): token-plus-prose DESIGN.md, `{token.path}` references, and the idea of linting a design file. The house 11-section template stays in the UI/UX skill.
- [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) (Apache-2.0): descriptive colour names with hex and role, prompt-to-screen structure, and extracting a system from existing code. Stitch MCP, baton loops and vendor UI keywords are out of scope.
- [GoogleCloudPlatform/genmedia-creative-studio](https://github.com/GoogleCloudPlatform/genmedia-creative-studio) (Apache-2.0), GenMedia MCP notes: photographer's brief, keep clauses, draft-then-upscale, clip modes, spoken-script cleanup and multi-track assembly. Cloud buckets, installers and sample agents are not included.
- [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) (Apache-2.0): current image, video, speech and music generation habits, rewritten without SDK snippets or model IDs as requirements.
- [google/skills](https://github.com/google/skills) (Apache-2.0): packaging convention only (`SKILL.md` plus optional references). Cloud, ads, analytics and identity skills are out of scope.
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (MIT): spec before build, one question at a time, thin slices, and browser proof with the project's own tools. TDD, CI, shipping-to-production and DevTools install recipes are not imported.
- [gemini-cli-extensions/conductor](https://github.com/gemini-cli-extensions/conductor) (Apache-2.0): context, spec, plan, then implement. Plugin setup, TDD workflow and language style guides are not used.
- [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) (Apache-2.0): fresh-eyes review of a written artifact without the drafting conversation. The plugin, reviewer personas and software-spec standards are not included.

The [optional tool routing review](skills/architech-creative/references/tool-preflight.md#google-ecosystem-choose-one-route-not-all-integrations) also credits design, browser, media and business documentation by task. No live integration was exercised.

## Reconstruction and footage-editing methods

- [Blender Anything](https://github.com/TiElixir/blender-anything) (MIT): multi-view marks, scale anchors, uncertainty labels and matched camera review. The original ArchiTECH ledger checker validates supplied numbers only; it does not implement the upstream solve.
- [Video Use](https://github.com/browser-use/video-use) (MIT): phrase indexing, decision-point filmstrips/waveforms and cut review; no upstream code, hosted Scribe credentials or install scripts included.
- [HyperFrames](https://github.com/heygen-com/hyperframes) (Apache-2.0): optional local HTML-to-video backend, distinct from hosted model credits.
- [OpenMontage](https://github.com/OpenMontageInc/OpenMontage): storyboard review and per-shot costs as workflow reference only; no code or provider integration copied.
- [Alma](https://github.com/yetone/alma) (MIT): separate multi-agent coordination candidate, not bundled as a creative specialist.
