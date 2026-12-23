# ArchiTECH Frontend Build

Approved designs built as accessible, fast frontend code, with design tokens as the single source, a tokens-to-CSS generator that checks contrast, and notes for presenting a model in the browser. Start with [SKILL.md](SKILL.md).

## Requirements

- Python 3.9+ (standard library only) for `scripts/tokens_to_css.py`.
- Node 18+ and Playwright for `scripts/design_qa.mjs` (`npm i -D playwright && npx playwright install chromium`, or pass `--chrome /path/to/chrome` to use an installed Chrome with `playwright-core`).
- Your frontend stack of choice; examples use plain CSS custom properties, which work with any framework and with Tailwind.

## Example prompt

```text
Use the ArchiTECH Frontend Build skill. Build the case-study page from design/case-study.png in
our Astro site: write the tokens first and generate the CSS, then the components with every state,
check at 375, 768 and 1280 px, and open a draft pull request with screenshots. Don't merge.
```

## Credits

Original writing and code. The idea of an automated anti-generic design check was inspired by [Nutlope/hallmark](https://github.com/Nutlope/hallmark) (MIT) and [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) (MIT); the checks and code here are our own. Thin slices and browser proof with the project's own tools are informed by [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (MIT). Minimal helper code, without dropping validation or accessibility, is informed by [Ponytail](https://github.com/DietrichGebert/ponytail) (MIT). The token format follows the spirit of the [Design Tokens Community Group](https://www.designtokens.org/) draft; the accessibility checks follow [WCAG 2.2](https://www.w3.org/TR/WCAG22/).

The interactive viewer notes were informed by [ElevenCreative](https://x.com/ElevenCreative); no connector or source code is required.

Browser model-loading notes draw on [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) (Apache-2.0) and [mote](https://github.com/3merillon/mote) (MIT); no runtime is bundled.
