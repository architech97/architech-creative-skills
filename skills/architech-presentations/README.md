# ArchiTECH Presentations

Decks that make one argument: storyline first, headline-led slides, and a builder that turns a JSON outline into an editable 16:9 PPTX. Start with [SKILL.md](SKILL.md).

## Requirements

- Python 3.9+ with python-pptx (`pip install python-pptx`) for `scripts/build_deck.py`.
- Optional: LibreOffice to export a PDF or check the deck headless (`soffice --headless --convert-to pdf deck.pptx`).

## Example prompt

```text
Use the ArchiTECH Presentations skill. Turn these notes into a 12-slide design review for the
client: argument first, headline list for my approval, then build the PPTX with speaker notes
using the renders in renders/. Don't send it to anyone.
```

## Credits

Original writing and code, built on [python-pptx](https://github.com/scanny/python-pptx) (MIT). Slide-deck skills such as [frontend-slides](https://github.com/zarazhangrui/frontend-slides) (MIT) showed how much a gallery of real decks helps people choose a style.
