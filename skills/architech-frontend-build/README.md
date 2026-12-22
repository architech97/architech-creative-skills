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

Original writing and code. The idea of an automated anti-generic design check was inspired by [Nutlope/hallmark](https://github.com/Nutlope/hallmark) and [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill); the checks and code here are our own. The token format follows the spirit of the [Design Tokens Community Group](https://www.designtokens.org/) draft; the accessibility checks follow [WCAG 2.2](https://www.w3.org/TR/WCAG22/). Browser 3D notes are rewritten for architectural presentation. Loading and lighting cautions were informed by [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) (Apache-2.0); the notes here are modified and skip game mechanics. The WebGPU splat caution is informed by [3merillon/mote](https://github.com/3merillon/mote) (MIT). No upstream skill text or engine code is reused.
