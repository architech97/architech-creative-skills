# Contributing

Thanks for helping. This pack aims for a few excellent skills rather than many thin ones, so every addition needs to earn its place.

## What makes a good skill here

- **A sharp trigger.** The `description` in `SKILL.md` says what the skill does and lists the phrases people actually use, so agents load it at the right moment. Keep it under 1,024 characters.
- **Something that runs.** At least one tested helper script or a worked example in `examples/`. Standard-library Python is preferred; name any other requirement in the skill's README.
- **Self-contained.** A skill folder must work on its own after `npx skills add`: no links outside the folder. Mention related skills by name instead.
- **Original writing.** Credit inspirations with a link and their licence in the skill's README. Do not copy text, data or code from projects without a compatible licence.
- **Honest output.** Generated or illustrative images are labelled, numbers are checked, and every workflow stops at a draft until the owner approves.
- **Nothing private.** No personal names, handles, emails, local paths, client or employer names, or credentials in any file.

## Adding or changing a skill

1. Create `skills/<name>/` with `SKILL.md` (frontmatter `name` matching the folder, and `description`), a `README.md`, `references/` and, where useful, `scripts/` and `examples/`.
2. Link the shared rules from `SKILL.md` as `references/architech-house.md`, then run:

   ```bash
   python3 scripts/sync_shared.py      # copies shared/architech-house.md into every skill
   ```

3. Name every script in `SKILL.md` and link every reference file.
4. Add the skill to `NAMES` in `scripts/check_bundle.py`, to the routing list in `AGENTS.md`, and keep the plugin manifests pointed at `./skills/`.
5. Add two behaviour evals to `evals/evals.json` and, if the skill has a script, a smoke check in `evals/run_smoke.py`.
6. Update the pick-a-skill table, the All 14 skills table, helper-script counts and `CHANGELOG.md`. Credit new sources in `SOURCES.md`.

## Before you open a pull request

```bash
python3 scripts/check_bundle.py     # structure, links, manifests, counts, shared-rule copies, no repeated lines
python3 evals/run_smoke.py          # runs the helpers on the bundled examples
python3 evals/test_handoff.py
python3 evals/test_chart_inputs.py
python3 skills/architech-readme-demos/scripts/check_readme_media.py README.md
```

All of these must pass. Open the pull request as a draft and describe what you tested and what you could not test.

## Licence

By contributing you agree that your contribution is released under the [MIT licence](LICENSE) of this repository.
