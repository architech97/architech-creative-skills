# Design skill review

This review covers the 35 skill documents in the shared shortlist: 22 upstream skill entrypoints and 13 ArchiTECH specialists. The pack also includes the ArchiTECH Creative router, for 14 skills in total. It compares their decision rules and relevant supporting documentation. It is not a security certification, runtime benchmark or review of the entire UI Skills directory. Upstream installers, hooks, services and example code were not run. No upstream text, code, themes or assets were imported for this update; existing Unslop attribution remains in the UI/UX skill.

## Find a reference by job

| Job | References to reach for |
| --- | --- |
| Web design and art direction | Frontend Design, Taste Design and Copywriting, Hallmark, Unslop |
| UI/UX review and access | Improve UI, Baseline UI, Fixing Accessibility, Impeccable |
| Frontend implementation | Tabler for standalone icons; 21st Build and Review or Astryx only when they fit the approved stack |
| Exploration and design comparisons | 21st Explore and Reference; use findings as inspiration, not as a reason to add a service |
| Motion and performance | Emil’s four motion skills, Fixing Motion Performance |
| Diagrams and linework | Anatomy for technical explanations, Hairline Create/Adopt for accents |
| Video, rendering, graphics and presentation | Use the [ArchiTECH specialists](../README.md#all-skills). The external shortlist is mainly web/UI; it does not replace these workflows. |

## Upstream sources and the decision

| Source | Entries reviewed | Keep in ArchiTECH | Leave out of the default path |
| --- | ---: | --- | --- |
| [Frontend Design](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design) | 1 | Actual subject and intended next action drive the hierarchy | Treating current aesthetic heuristics as rules over a project brief |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill/tree/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills) (MIT) | 2: design, copywriting | Inspect real crops and text on them; make action labels meaningful alone | Installer, automated Stop hook, templates and generated palette when identity is locked |
| [Impeccable](https://github.com/pbakaus/impeccable/tree/e27f603ee6259fd7a7bc1429b9006a1bb3f16bca) (Apache-2.0) | 1 | Verify in browser and distinguish genuine failures from deliberate brand choices | Hook/launcher registration and claims of compliance from a detector |
| [Hallmark](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92) (MIT) | 1 | Compare materially different compact concepts for a new direction | Dealt themes and fixed section counts for existing designs |
| [Unslop](https://github.com/heydamir/unslop/tree/7b01aa91a3f0074dadc00d6d4b3d098ab12dcbfd) | 1 | Retain the attributed nine craft passes; rank by actual impact | A second overlapping redesign or compulsory stylistic bans |
| [ibelick](https://github.com/ibelick/skills/tree/9cbc21ecaadc099e4ba6478b051b615cbe9d066a/skills) | 4: Improve UI, Baseline UI, Fixing Accessibility, Fixing Motion Performance | Trace the design contract to the component or code that actually renders it; prefer small fixes, native controls, independent interaction checks | React/Tailwind defaults, unverified visual findings or prescribing a library for a single symptom |
| [Emil Kowalski](https://github.com/emilkowalski/skills/tree/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills) (MIT) | 4: Improve Animations, Review Animations, Animation Performance, Fix Layout Shift | Distinguish audit from diff review; trace jank and retest cold and post-action shifts; test interruption | Background browser session capture or dependencies by default |
| [Hairline](https://github.com/lucasmarkes/hairline/tree/034f4bf9902c6adcf3cf39d82f85e6010cb4e094/skills) | 2: create, adopt | Quiet static linework first, recognizable source outline, optional pointer response | Stock figures or a visual checker bootstrap by default |
| [Anatomy](https://github.com/wheresryan22/anatomy/tree/1482e8469b0a9e0d8cc18ea2740a01423d29ae80) | 1 | Geometry, mechanism and readout share a verified source; check intermediate states | WebGL and model detail for their own sake |
| [Astryx](https://github.com/meta/astryx/tree/0dbcd97a011472cb4d4aa97c2a1d43e51c2aa377) | 1 | Reuse actual compatible components and existing design tokens for approved React work | Introducing React 19 to a static site |
| [21st.dev Magic](https://github.com/21st-dev/magic-mcp/tree/4c9de1cef4d47d37a5a5a02880c93e4a8c3b0847/skills) | 4: build, explore, reference, review | Separate research, concept selection, build and QA; compare real alternatives on the same content | Auto-setup, remote MCP or metered retrieval; the repository licence does not clear each catalog asset |

[Tabler Icons](https://github.com/tabler/tabler-icons/tree/c6ff54c3ece8ee8008a1ff558a45eeaf2bf98527), [UI Skills](https://www.ui-skills.com/skills), Stylemoth and other design galleries are references, not additional skill entries. For accessibility, see W3C on [non-drag input](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) and [minimum target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).

## What stays in each ArchiTECH specialist

| Specialist | Distinct responsibility after the review |
| --- | --- |
| 2D/3D Render | Preserve approved model, light/material intent and the source record for stills. |
| 3D Animation | Use documented 3D scale and camera path, not generated approximate movement. |
| Shot Direction | Keep source and identity locked when generating one bounded shot. |
| Video Editor | Build a faithful story and master from approved footage; preserve provenance and scene continuity. |
| Motion Graphics | Make reusable timed titles, highlights, cues and overlays. |
| Explainer Diagrams | Make timed technical figures; anchor claims in source measurements. |
| Graphic Design | Design one-message posters, covers and identity materials for their destination. |
| Data Visualisation | Represent data honestly, including scales, units and limitations. |
| Presentations | Deliver an editable argument and QA it for the actual presentation format. |
| App Design | Specify mobile task flows, component states and recovery. |
| UI/UX Design | Audit a real surface and agree a correction without replacing its governing design. |
| Frontend Build | Implement and test scoped behavior on the approved stack. |
| README Demos | Capture a verifiable feature and make its reduced-motion and still versions readable. |

[ArchiTECH Creative](../skills/architech-creative/SKILL.md) connects these responsibilities when the brief crosses them. It does not replace them, install tools, or count a scenario as passed before it has been tested.

## Adjacent production projects

The second pass looked beyond UI prompting. These projects and standards informed the new handoff checks; none is required to use the pack.

| Primary source | What changes in our workflow |
| --- | --- |
| [OpenTimelineIO time ranges](https://github.com/AcademySoftwareFoundation/OpenTimelineIO/blob/main/docs/tutorials/time-ranges.md) | Keep source selection separate from edit placement and verify the recipient's reopened timeline, not only the final MP4. |
| [OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO) and [OpenEXR](https://github.com/AcademySoftwareFoundation/openexr) | Record the color transform and alpha convention through render, composite and output when those steps apply. |
| [Khronos glTF Validator](https://github.com/KhronosGroup/glTF-Validator) and [glTF Asset Auditor](https://github.com/KhronosGroup/gltf-asset-auditor) | Separate file validity and resource budgets from real interaction in the target viewer. |
| [BAVC QCTools](https://github.com/bavc/qctools) and [W3C accessible media](https://www.w3.org/WAI/media/av/) | Numeric checks complement listening and playback; captions for a web player may need speaker and meaningful sound cues, separately from a social overlay. |
| [Anthropic PPTX skill](https://github.com/anthropics/skills/tree/main/skills/pptx) and [Slidev exports](https://sli.dev/guide/exporting) | Review content and presentation separately; open the delivered deck and confirm intended editability and reveal states. |
| [Library of Congress BagIt implementation](https://github.com/LibraryOfCongress/bagit-python) | Record payload paths and hashes. The ArchiTECH checker is intentionally smaller and is not a BagIt implementation. |
| [HyperFrames composition format](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/references/format.md) | Inspect scene boundaries and audio ownership separately from a good frame preview. |
| [Vega-Lite scale resolution](https://github.com/vega/vega-lite/blob/main/site/docs/composition/resolve.md) and [WAI complex images](https://www.w3.org/WAI/tutorials/images/complex/) | Compare like with like across panels and provide a textual finding plus accessible values. |
| [Typst accessibility guide](https://typst.app/docs/guides/accessibility/) and [Anthropic DOCX skill](https://github.com/anthropics/skills/tree/main/skills/docx) | Treat editable documents, reading order and final PDF as their own deliverable, not a variant of slides. |
| [RO-Crate](https://github.com/ResearchObject/ro-crate) and [C2PA explainer](https://spec.c2pa.org/specifications/specifications/2.3/explainer/Explainer.html) | Track source-to-derivative lineage without assuming hashes or credentials establish truth. |
