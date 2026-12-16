# Platform patterns

## Navigation

| Need | iOS | Android (Material 3) |
|---|---|---|
| 3-5 top destinations | Tab bar at the bottom | Navigation bar at the bottom |
| More than 5 | Tab bar plus a "More" list, or a sidebar on iPad | Navigation drawer or rail on large screens |
| Drill-down | Navigation stack with a back button top left and swipe-from-edge back | Top app bar with up arrow; system back gesture |
| Short focused task | Sheet (medium or large detent) | Bottom sheet or full-screen dialog |
| Destructive confirm | Action sheet or alert with the destructive button in red | Dialog with a text button; snackbar with undo for reversible actions |

Never hide the only way back. Don't put a hamburger menu on a phone app with four destinations.

## Sizes

| Item | iOS | Android |
|---|---|---|
| Minimum touch target | 44x44 pt | 48x48 dp |
| Body text | 17 pt (supports Dynamic Type) | 16 sp (supports font scaling) |
| Smallest readable label | 11 pt | 12 sp |
| Screen side margin | 16-20 pt | 16 dp (24 on tablets) |
| Spacing unit | 8 pt grid, 4 for tight | 8 dp grid, 4 for tight |

Test at the largest accessibility text size: nothing truncates that matters, layouts reflow vertically.

## Controls

- Use system controls (switches, pickers, date selectors, share sheets) unless there is a real reason not to; they come with accessibility built in.
- Primary action: one filled button, at the bottom within thumb reach on phones, or in the top bar on iOS for "Done" and "Save".
- Inputs: the right keyboard type (email, number, phone), autofill hints, visible labels (not only placeholders), and errors next to the field in words.
- Gestures always have a visible alternative.

## Tablets and foldables

Use split views (list and detail) above about 700 pt / 600 dp wide, keep line lengths readable, and never just stretch the phone layout.

## Web apps that feel like apps

Same rules: bottom navigation on small screens, 44 px targets, visible focus, offline-friendly states, install prompt only after the user has done something useful.
