# Interactive 3D showcase pages

Use this when a portfolio or project page lets a visitor enter a building in the browser. The 3D Animation skill owns the scene, cutaway and camera. This note covers the page around that canvas.

## Page job

The work is the building. Chrome stays quiet. One primary action: inquire or book a viewing.

The page should let a visitor complete this sequence without leaving the project:

1. A drawn elevation holds the wait while the scene loads.
2. The approved model can be turned in the open.
3. Hour labels switch Morning, Afternoon, Dusk and Night.
4. A floor control opens a cutaway by lifting the storeys above.
5. A room or zone can be inspected, with the same space marked on a linked 2D plan.
6. The inquiry sheet opens with that floor or room already filled in.

## Interface rules

- Load on demand: poster still, one button, text fallback if WebGL fails.
- Named views as plain buttons, plus keyboard orbit and a visible focus ring.
- Floor and room facts come from the project data, not from the picture.
- A drag must not fire a click. Hover cards stay on screen.
- Inquiry sheet: labelled fields, kind errors, focus trap, Escape to close. Say if the form does not send.
- Phone: panels sit at the bottom, within thumb reach; the same journey, not a reduced brochure.
- Reduced motion: skip the lift animation and cut to the open floor.
- Review the open floor on laptop and phone. The scene checks for a readable cutaway live in the 3D Animation showcase playbook.

## Build method on the page

Change one feature at a time. Attach a screenshot of the broken state. Check laptop and phone after each change. Keep a public playbook of prompts, pseudocode and screenshots only when the owner wants the method published; keep client source private.

Do not invent rooms, hide a missing model behind a stock interior, or treat a 360 picture as a measured drawing.
