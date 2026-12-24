# Production handoff: make it reopenable

Use this when multiple outputs, editors or viewers must agree. For one small deliverable, record only the relevant rows. The procedure is local; it does not authorize uploads or infer that a recipient can open an artifact.

| Handoff | Keep | Verify at the destination |
| --- | --- | --- |
| Model to still or composite | Revision, units, camera, geometry locks, input color space, viewing transform, output encoding and alpha convention where relevant | Same framing, a neutral patch and bright detail; inspect transparent edges over light and dark without applying the display transform twice |
| Edit to another editor | Stable asset IDs, exact frame-rate fraction, source in and duration, timeline position, edit handles, gaps, retimes and unsupported effects | Reopen in the receiving editor, check first/last included frames and sync at start/middle/end; an interchange timeline is not a media bundle or guaranteed effect reproduction |
| Composed scenes and overlays | Source time offset, placement, layer order, explicit audio ownership and frame rate | Inspect just before, at and after scene boundaries; seek forward and back to the same frame. Missing media and doubled sound are failures even when one preview looks correct |
| Audio to final master | Approved stems if requested, gain choices, licence and synthetic-voice disclosure where applicable | Listen to the actual mux on stereo and mono/phone if available; check masking, sync and true peaks in addition to loudness. Machine checks do not certify intelligibility |
| Model to interactive viewer | Export version, scale, axis/origin, textures, extensions, loading and draw budgets, poster fallback | Validate the file, then open the intended viewer; test an asymmetric scale anchor, movement/collisions, material fallbacks, keyboard, touch and static access |
| Chart, deck and document | Source revision, values/units, transformation, visual description or data alternative, fonts, image credits and editable original | Reconcile one known value against the source; inspect exports at projection/phone size, font fallback and clipping. Verify reading order and alternative content separately |
| Web or docs release | Existing entry point, key routes, states, copy, source version and deployable format | Reopen the exact draft artifact and complete the primary task at representative widths. Compare against a baseline; do not call snapshot success accessibility conformance |

## One local manifest

For a multi-file handoff, list payloads by relative path and stable ID. Record the source, role, provenance, rights for the intended use, and SHA-256 of the exact output. Record required tests separately from optional checks. Evidence can be a timecode, a page, a viewer/browser and device, or a named reviewer observation. Use `not-verified` when you lack evidence. Unknown rights or a failed or unverified required test stops the QA gate, even if the files hash correctly.

Run `python scripts/check_handoff.py <package-root> <manifest.json>` for a local integrity and record check. Add `--qa-gate` to require cleared rights and passing required checks in the supplied record. This cannot know if the recorded evidence is true, if all required files were declared, if the output meets accessibility standards, or if the owner has approved release. It does not connect to services, open the files in target apps or publish anything. See the bundled [example manifest](../examples/handoff.json) and [synthetic payload](../examples/sample-note.txt).

## Reports, booklets and print

If the brief is an editorial report, booklet or spec sheet rather than a talk, start with the editable document and a reading order. Establish page size, margins, heading hierarchy, tables and figure captions. Include alt text where the format supports it, and keep a text equivalent for critical content. Do not force the work into slide software.

Export the actual PDF, check every page for clipping, missing fonts, bad breaks, low-resolution assets and dead links, then inspect text selectability and logical reading order separately. If it is a print job, obtain the printer's profile, bleed, trim and output requirements before claiming readiness. A visual proof is neither PDF accessibility validation nor press certification.

For a deck, compare speaker and handout versions. Open the exact editable file and test a text edit and the important reveals; an image-only slide can look correct while losing editability. For a chart, use consistent measures, time windows and scales across comparisons or label the difference; distinguish missing values from zero. Provide the key finding in words and a readable data alternative when viewers need the actual values.

When a source revision changes, find the affected derivatives by their recorded source IDs and rerun only their required checks. If the supplied export already has Content Credentials, check preservation when supported. Do not treat an integrity hash or a valid signature as proof of accuracy, rights or release permission.

## Reviewable agent-to-agent work

Use a concise work order with the audience, expected artifact, authorised source revision, exclusions and explicit acceptance checks. Each producer records version, inputs, decisions, open risks and result location. At review, separate the producer's claims from observed evidence; ask for the smallest corrective change and the affected test. A handoff is complete only when the recipient can open the exact version; publishing, external account actions and new costs require the owner's explicit authorization. Preserve the previous accepted version for comparison.
