# ArchiTECH App Design

Mobile and app-like interfaces that feel native and cover every state, with a checker for target sizes, text sizes, contrast and missing states. Start with [SKILL.md](SKILL.md).

## Requirements

- Python 3.9+ (standard library only) for `scripts/screen_spec_check.py`.
- Any design or prototyping tool; the skill is tool-agnostic.

## Example prompt

```text
Use the ArchiTECH App Design skill. Design an iOS app for logging site visits: photos, notes and
a weather stamp, usable offline. Start with the flows and tap counts, then the screens with all
states, write the screen spec and run the checker. Show me before building a prototype.
```

## Credits

Original writing and code. Platform guidance paraphrases Apple's [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) and Google's [Material Design 3](https://m3.material.io/); check both for current details. Prompt-to-screen briefs are informed by [Stitch Skills](https://github.com/google-labs-code/stitch-skills) (Apache-2.0); Stitch MCP is not required.
