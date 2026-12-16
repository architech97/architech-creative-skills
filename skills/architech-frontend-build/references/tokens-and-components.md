# Tokens and components

## Token file

```json
{
  "color": {
    "paper": {"light": "#f3eee6", "dark": "#171311"},
    "ink": {"light": "#2a2420", "dark": "#f3eee6"},
    "muted": {"light": "#5b514a", "dark": "#cfc5b8"},
    "accent": {"light": "#795333", "dark": "#b98d5c"}
  },
  "font": {"display": "'Cormorant Garamond', Georgia, serif", "text": "Jost, system-ui, sans-serif"},
  "size": {"step--1": "clamp(0.83rem, 0.8rem + 0.15vw, 0.9rem)", "step-0": "clamp(1rem, 0.95rem + 0.25vw, 1.125rem)", "step-3": "clamp(2rem, 1.6rem + 2vw, 3.25rem)"},
  "space": {"1": "0.25rem", "2": "0.5rem", "4": "1rem", "8": "2rem", "16": "4rem"},
  "radius": {"sm": "4px", "md": "8px"},
  "motion": {"fast": "150ms", "base": "250ms", "ease-out": "cubic-bezier(0.2, 0.7, 0.2, 1)"},
  "pairs": [["ink", "paper"], ["muted", "paper"], ["accent", "paper"]]
}
```

- Colours carry a light and a dark value; everything else is theme-independent.
- `pairs` lists every foreground and background that carries text; the generator checks each in both themes.
- Name tokens by role (ink, paper, accent), not by hue (brown, cream), so a rebrand changes values, not code.

```bash
python3 scripts/tokens_to_css.py tokens.json --out tokens.css [--tailwind tailwind-theme.css]
```

The CSS sets `:root` for light, `[data-theme="dark"]` and `prefers-color-scheme: dark` for dark, so a theme switch and the system setting both work. With `--tailwind`, the variables get a `--tk-` prefix and the generated `@theme inline` block maps Tailwind utilities onto them without a circular reference.

## Build order

1. Reset, base type and links, focus style (a visible 2 px outline in the focus token, offset 2 px).
2. Layout primitives: stack, cluster, grid, container with max-width and side padding.
3. Buttons (primary, secondary, text) with every state; inputs with label, hint and error.
4. Navigation (with skip link and current-page mark), cards, media with caption.
5. Sections and pages, composed only from the above.

## Component states checklist

| State | Must show |
|---|---|
| Default | As designed |
| Hover | Subtle change (colour or underline), never the only signal |
| Focus-visible | Clear outline, never removed without a replacement |
| Active | Pressed feedback |
| Disabled | Lower contrast plus `disabled` or `aria-disabled`, not colour alone |
| Loading | Busy indicator, `aria-busy`, width kept steady |
| Error | Message in words linked by `aria-describedby` |

## Framework notes

- **React and Next.js:** components take tokens through CSS variables, not props for colours; images with the framework's image component and explicit sizes.
- **Tailwind:** map tokens into the theme (the `--tailwind` output) and use those utilities only; no arbitrary hex values.
- **Astro, Svelte, Vue:** scoped styles reading the same custom properties.
