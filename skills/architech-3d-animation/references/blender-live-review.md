# Live Blender file, local edits and multi-angle review

Use this while a walkthrough, exploded sequence or turntable is being built in Blender. Camera craft stays in [camera-moves.md](camera-moves.md). Render settings stay in [blender-animation-pipeline.md](blender-animation-pipeline.md). Mesh measurement scripts live with the 2D/3D Render skill; this note covers how to edit and look at the open file.

Adapted in English from live-scene and review practice in [Somiona/OpenVibeModel](https://github.com/Somiona/OpenVibeModel) (MIT).

## One open file

Keep working in the `.blend` that is already open. Ordinary animation edits do not need a new numbered copy.

Check that the live filepath is the shot file. If the session is marked dirty, inspect the current scene and continue; dirty means unsaved live changes, including a camera the owner just nudged.

After each completed change, push one undo step so a single undo returns the previous state. Save in place before a preview render or a background check. Use a background Blender only to read the saved file, not to edit a second hidden copy of the same shot.

## Localized changes

Before moving a wall, a light or a prop, list what must stay: structure, openings, neighbouring shots, and any object already approved in an earlier frame. Edit the named items only. Then scrub the shot and look at the protected items on the frames around the change.

If a mesh in the scene still has to be remodelled, keep its vertex order when shape keys or custom normals exist. Hand a measurement audit to the 2D/3D Render skill rather than guessing from a viewport screenshot.

## Two reviews, several angles

Judge the shot twice, and write the results apart.

1. **Technical.** Scale against a door, clipping, flipped normals, missing textures, flicker, and frame count. A clean report does not prove the shot is clear.
2. **Visual.** Watch the move, then pause on the start, middle and end. Add a high view, a low view and the reverse angle of any junction the camera passes. Clay or workbench is enough to catch a popping wall or a broken silhouette.

Do not approve a fly-through from one beauty frame. Motion hides some errors and invents others.

Stop at a review clip. Full-quality finals wait for the owner's yes.
