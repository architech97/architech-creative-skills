# Performance and realism terms

Use this reference when a brief names one of these 22 exact terms, or when choosing a technique for a real-time, rendered or filmed scene. It maps each term to eight domains and gives one paste-ready prompt per term. A term is a tool, not a look: apply it only where the domain map says it earns its place, and prove the result with measurements and screenshots.

## Non-negotiable guardrails

- Preserve the approved geometry, site, camera and materials. Change only what the named technique must change, and say what changed.
- Measure before and after, on the same device, scene, camera path and settings: FPS, draw calls, triangles and screenshots. Record the actual numbers; never invent, estimate or round a metric into existence.
- If a value cannot be measured in the current tool, write `not measured` and why. An unmeasured improvement is a hypothesis, not a result.
- Keep bloom, fog and reflection restrained per ArchiTECH standards: they support the subject and the daylight story; they never wash out edges, hide missing geometry or turn an honest render into a glow effect.
- Compare before/after screenshots at the same camera. If the image got worse, revert the technique even if a counter improved.

### Measurement record (copy per change)

| Field | Before | After |
|---|---|---|
| Device / GPU / browser or engine version |  |  |
| Scene, camera and settings |  |  |
| FPS (state average or range, and how sampled) |  |  |
| Draw calls |  |  |
| Triangles |  |  |
| Screenshot files |  |  |
| Visible regressions |  |  |

## Domain map

Domains: **game dev**, **architecture modelling**, **rendering**, **interior**, **content creation**, **UGC ads**, **product**, **character sheet**.

`●` primary fit · `○` useful in the right case · `–` rarely relevant; do not force it.

| Term | game dev | architecture modelling | rendering | interior | content creation | UGC ads | product | character sheet |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| frustum culling | ● | ○ | ● | ● | ○ | ○ | ○ | – |
| occlusion culling | ● | ○ | ● | ● | ○ | ○ | ○ | – |
| draw call batching | ● | ○ | ● | ● | ○ | ○ | ● | – |
| LOD | ● | ● | ● | ● | ○ | ○ | ● | ○ |
| billboard impostors | ● | ● | ● | ○ | ○ | ○ | – | ○ |
| light baking | ○ | ● | ● | ● | ○ | ○ | ○ | – |
| object pooling | ● | – | ○ | – | ○ | ○ | – | – |
| mesh quantization | ● | ● | ● | ○ | ○ | ○ | ● | ○ |
| trim sheets | ● | ● | ● | ● | ○ | ○ | ● | ○ |
| tree shaking | ● | – | ○ | – | ● | ○ | ● | – |
| audio synthesis | ● | – | – | ○ | ● | ● | ○ | – |
| procedural generation | ● | ● | ● | ● | ● | ○ | ● | ● |
| procedural modeling | ● | ● | ● | ● | ○ | ○ | ● | ● |
| procedural textures | ● | ● | ● | ● | ○ | ○ | ● | ● |
| emissive materials | ● | ● | ● | ● | ○ | ○ | ● | ○ |
| baked lighting | ○ | ● | ● | ● | ○ | ○ | ○ | – |
| exponential fog | ● | ● | ● | ○ | ○ | ○ | ○ | – |
| planar reflection | ● | ● | ● | ● | ○ | ○ | ● | – |
| GPU instancing | ● | ● | ● | ● | ○ | ○ | ● | ○ |
| bloom | ● | ● | ● | ● | ● | ● | ● | ○ |
| motion blur | ● | ○ | ● | ○ | ● | ● | ● | ○ |
| color grade | ○ | ○ | ● | ○ | ● | ● | ● | ● |

## Paste-ready prompts: performance (12)

Each prompt is self-contained. Paste it as-is, then fill the bracketed parts.

### 1. frustum culling

```text
Apply frustum culling to [scene]: skip rendering objects fully outside the camera frustum, with correct bounds so nothing visible pops in or out at the frame edges. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots from the same camera path; report only measured values.
```

### 2. occlusion culling

```text
Apply occlusion culling to [scene]: do not render objects fully hidden behind walls, floors or other occluders, and verify no visible object disappears through doorways, glazing or reflections. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 3. draw call batching

```text
Reduce draw calls in [scene] by batching static objects that share a material, without merging anything that must move, hide or be selected separately. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 4. LOD

```text
Add LOD (level of detail) to [objects] in [scene]: full detail near the camera, simpler versions at distance, with switch distances chosen so silhouettes and key edges do not visibly pop. Preserve geometry, site, camera and materials at the hero distance. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 5. billboard impostors

```text
Replace distant [trees / crowd / background objects] in [scene] with billboard impostors that face the camera and match the original colour, scale and lighting. Keep full geometry wherever the camera comes close. Preserve geometry, site, camera and materials elsewhere. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 6. light baking

```text
Use light baking for the static lighting in [scene]: bake indirect light and soft shadows into lightmaps at a resolution that keeps contact shadows clean, and keep dynamic lights only where something moves. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 7. object pooling

```text
Use object pooling for repeatedly spawned [particles / props / projectiles] in [scene]: reuse a fixed pool instead of creating and destroying objects at runtime, and reset state fully on reuse. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 8. mesh quantization

```text
Apply mesh quantization to [models] in [scene]: reduce vertex precision only as far as silhouettes, seams and thin details stay clean at the closest camera. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots, plus file size if the tool reports it; report only measured values.
```

### 9. trim sheets

```text
Rework [architectural / prop] textures in [scene] onto trim sheets: shared, tileable trim strips for edges, frames and repeated detail instead of unique textures per object. Preserve geometry, site, camera and material appearance. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 10. tree shaking

```text
Apply tree shaking to the [web / interactive] build for [scene]: remove unused code and assets from the shipped bundle, then verify every feature still loads and runs. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots, plus bundle size if the tool reports it; report only measured values.
```

### 11. audio synthesis

```text
Use audio synthesis for [ambient / UI / environmental] sound in [scene]: generate the sound procedurally at a restrained level that supports the visuals, with no clipping and a mute control. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots to confirm no visual or performance regression; report only measured values.
```

### 12. procedural generation

```text
Use procedural generation for [layout / vegetation / variation] in [scene] with a fixed, recorded seed, and hand-check the result against the brief so nothing generated contradicts the approved design. Preserve geometry, site, camera and materials outside the generated set. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

## Paste-ready prompts: realism (10)

### 13. procedural modeling

```text
Use procedural modeling for [repeated / parametric elements] in [scene]: drive them from clear parameters (count, spacing, size) so the design stays editable, and match the approved proportions exactly. Preserve geometry, site, camera and materials elsewhere. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 14. procedural textures

```text
Use procedural textures for [surfaces] in [scene]: generate tileable, physically plausible maps (colour, roughness, normal) at a scale true to the real material, with no visible tiling from the hero camera. Preserve geometry, site, camera and material intent. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 15. emissive materials

```text
Add emissive materials only to genuinely light-emitting surfaces in [scene] (lamps, screens, signage), at restrained intensity matched to the exposure, so they read as sources without blooming over detail. Preserve geometry, site, camera and other materials. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 16. baked lighting

```text
Present [scene] with baked lighting for the static architecture: soft, directional daylight with believable contact shadows and no light leaks at wall and floor junctions. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 17. exponential fog

```text
Add exponential fog to [exterior scene] at a restrained density that separates depth planes and softens the far background without greying the subject or hiding site context. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 18. planar reflection

```text
Add planar reflection to [floor / water / glazing] in [scene] at a restrained strength and roughness matched to the real surface, reflecting the actual geometry. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 19. GPU instancing

```text
Use GPU instancing for repeated [trees / chairs / balusters / units] in [scene]: one geometry, many instances, with per-instance variation only where the design allows it. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 20. bloom

```text
Add bloom to [scene] at a restrained threshold and strength per ArchiTECH standards: only true highlights and emissive sources glow, edges and text stay crisp, and daylight areas do not haze. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

### 21. motion blur

```text
Add motion blur to [moving subject / camera move] in [scene] matched to the shutter and movement speed, keeping the subject readable and static architecture sharp. Preserve geometry, site, camera path and materials. Measure before/after FPS, draw calls, triangles and screenshots (or frames); report only measured values.
```

### 22. color grade

```text
Apply a color grade to [scene / film] that keeps whites neutral, skin and material colours true, and contrast calm per ArchiTECH standards; grade for consistency across shots, not for a filter look. Preserve geometry, site, camera and materials. Measure before/after FPS, draw calls, triangles and screenshots; report only measured values.
```

## Choosing between near-synonyms

- **light baking** is the process; **baked lighting** is the resulting look. Use the first in performance briefs, the second when judging the image.
- **procedural generation** creates content or layout; **procedural modeling** builds geometry from parameters; **procedural textures** generate surface maps. Name the one you mean.
- **draw call batching** merges compatible static objects; **GPU instancing** repeats one geometry many times. Prefer instancing when the same object repeats, batching when different objects share a material.
