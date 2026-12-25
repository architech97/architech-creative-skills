# Evals

Two kinds of checks keep the skills honest.

## Smoke test (automatic)

```bash
python3 evals/run_smoke.py            # from the repository root
CHROME_PATH=/path/to/chrome python3 evals/run_smoke.py   # also run the design QA check with an installed Chrome
```

Runs representative helper checks on the examples bundled in the skills and compares exit codes and key output. Checks whose tools are missing (python-pptx, Node, Playwright) are skipped and reported as skipped.

The dependency-free handoff checker has its own local success and failure tests: `python3 evals/test_handoff.py`.

Run `python3 evals/test_chart_inputs.py` to verify date spacing and invalid chart input handling.

Run `python3 evals/test_export_qa.py` to synthesise tiny MP4s and check export QA PASS/FAIL cases plus the review evidence pack (ffmpeg, numpy and Pillow).
Run `python3 evals/test_mesh_audit.py` to check the map auditor on synthetic PNGs and, when Blender is installed, the mesh, hard-surface and print auditors on a factory cube.

## Behaviour evals (scored)

[evals.json](evals.json) lists at least two prompts per skill, each with the behaviour a good answer shows. Give the prompt to an agent with the skill installed, then mark each expected check as pass or fail, by hand or with your own grader. A skill change should not lower its score.

| Field | Meaning |
| --- | --- |
| `skill` | Folder name of the skill under test |
| `id` | Short, stable name for the eval |
| `prompt` | What to send to the agent |
| `expect` | Checks a good response passes |

Add two evals for every new skill (see [CONTRIBUTING.md](../CONTRIBUTING.md)).

## Offline browser artifacts and render comparisons

- With Playwright Core and Chromium available, run `CHROME_PATH=/path/to/chromium node evals/browser_artifacts.mjs`. An optional output directory saves screenshots and a print PDF. It verifies both examples at two widths, a keyboard path, print visibility and no-script fallbacks with networking disabled. This is not a device or assistive technology matrix.
- Run `python3 evals/test_render_comparison.py` to exercise unequal and equal crop ratios and guard against stale overlays (Pillow required).
- Run `python3 evals/test_mesh_audit.py` for the PNG map checks and the optional Blender mesh audits.

Run `python3 evals/test_edit_style.py` for the manual annotation summarizer, including format separation, missing caption values, invalid ranges and exclusion of rejected clips.

Run `python3 evals/test_motion_inputs.py` for shot-spec validation, per-beat light cues, camera input limits, and measured camera-motion regressions. These tests do not assess generated footage.
