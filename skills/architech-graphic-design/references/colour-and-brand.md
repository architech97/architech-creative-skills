# Colour and brand

## Colour roles

Give every colour a job before using it: **ground** (background), **ink** (text and lines), **accent** (one highlight), and optionally **support** (a quiet second tone for panels). One accent, used small. Check every pair:

```bash
python3 scripts/palette_check.py --pair ink=#2a2420:paper=#f3eee6 --pair accent=#b98d5c:paper=#f3eee6 --pair accent-text=#795333:paper=#f3eee6 --pair on-dark=#f3eee6:night=#171311
```

Text needs 4.5:1 (AA) and large text (24 px, or 19 px bold) 3:1. The checker prints the nearest shade of the foreground that passes when a pair fails, so you can keep the hue. In the example, the house brass fails on paper (about 2.6:1) and the checker proposes a darker shade; that is why the house rules keep a separate, darker accent for text on light.

## Building a palette

1. Start from the owner's existing colours or one photograph of the subject.
2. Pick the accent first, then a near-neutral ground and ink tinted towards it, so the set feels related.
3. Make a dark variant by swapping ground and ink, then re-check the accent on the dark ground; it usually needs a lighter shade.
4. Test for colour-blind readers: never rely on red versus green alone; add a label, a shape or a pattern.

## Logos and brand marks

- **Brief:** what the name means, who sees it, where it lives (favicon, signage, embroidery), and three words for the character.
- **Sketch many, keep few.** Word mark, letter mark, symbol plus word. Judge in black on white first; colour comes last.
- **The 16 px test.** The mark must survive as a favicon. If it doesn't, make a simplified small version and say when to use each.
- **Clear space:** at least the height of one letter of the word mark on every side. **Minimum size:** stated in px and mm.
- **Lockups:** horizontal, stacked, symbol only. Each on light and dark.
- **Originality:** search for similar marks in the same field before presenting; never trace or remix another brand's mark.

## Brand sheet (one page)

Logo lockups with clear space, minimum sizes, colour roles with hex, RGB and CMYK values and their contrast results, the two type families with sizes from the scale, one do and one don't for logo use, and an example application (a post or a business card).
