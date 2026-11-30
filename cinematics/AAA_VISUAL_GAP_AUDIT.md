# A-Square cinematic — benchmark gap audit and production rules

Date: 2026-11-30  
Canonical authoring file: `cinematics/blender/build_asquare_intro.py`  
Primary authoring / lighting / animation tool: **Blender**  
Remote final-render option: Kaggle T4 x2 (not required for the build-check workflow)

## Why the earlier scene did not meet the brief

The previous scene was an early procedural blockout presented with too much confidence. Its visual language was still based on repeated box and sphere parts, four broad building shells, a handful of stylized plants, and a single camera path with floating text panels. It could communicate the sequence, but not the material richness, scale, performance or cinematography expected from a premium game intro.

The earlier source was also set up for a 960×540 review render at 24 fps. More importantly, its camera-curve polishing code used `Action.fcurves`, which no longer exists in Blender 5.x. A Blender 5.2 inspection hit that exact API exception. This was a real render-blocking defect, not merely an artistic limitation.

## Reference standards — use their strengths, not their assets

### Grand Theft Auto VI
Use the lived-in world as the standard: every shot should suggest a larger functioning place beyond the frame. Street clutter, weathering, signage, shop interiors visible through glass, cable runs, layered traffic, water, people, and imperfect surface transitions all contribute. Camera language should feel like a filmed moment, not a turntable around a game prop. Official Rockstar footage is captured in-game, so the benchmark is the coherence of the whole world, not one isolated 3D model.

Reference: https://www.rockstargames.com/VI/media/videos

### Call of Duty: Modern Warfare 4
Use the campaign's grounded tactical presentation as the standard for the operator: credible weight transfer, stable foot contact, readable hand-to-weapon contact, believable gear construction, subtle facial response, cloth/strap inertia, controlled key and rim lighting, and deliberate close-up framing. The weapon must not look like separate boxes attached to a hand. The character needs a clear action intention in every close shot.

Reference: https://www.callofduty.com/blog/2026/05/call-of-duty-modern-warfare-4-announcement

### Black Myth: Wukong
Use the organic environment and material craft as the standard: layered vegetation with different species and silhouettes, believable bark and leaf response, moss and wet ground, irregular terrain, atmospheric depth, sculpted forms, motivated shafts of light, and creatures/characters that feel integrated with the ground and air around them. A fantasy/anime-inspired sequence may be used for a special A-Square mode, but it must receive equally deliberate anatomy, surface design and animation.

Reference: https://www.blackmythwukong.com/

## Current production upgrade committed

The canonical Blender script now:
- Uses a 24 fps authoring block that is retimed to a **60 fps delivery timeline** without compressing the action.
- Targets **4K (3840×2160) at 60 fps** by default, with 1080p and 8K selectable through environment settings.
- Uses Blender 5.x slotted Action channel-bags for F-curve access instead of the removed `Action.fcurves` API.
- Builds additional original meshes for layered rain-tree canopies, curved banana leaves, ringed palms, tapered bamboo culms, bamboo sprays, river reeds, leaf litter, ferns, riverbank silt and a displaced river skin.
- Adds secondary cloth motion, authored stance/weight-transfer keys, eyelid blink keys, small brow/lip response and layered multi-frequency procedural material/roughness/normal variation.
- Includes a build-only mode and three review stills (opening, midpoint and final lobby) that can be generated without rendering the full video.

These are **source-level changes**, not yet a claim that the final render has passed visual QA.

## Production gates that remain mandatory

1. **Scene build gate:** Blender 5.2.5 must create the MPFB anatomical character, rig, set and editable `.blend` without exceptions.
2. **Still-frame gate:** inspect opening, midpoint and final lobby frames for silhouette, material response, tree/leaf quality, character anatomy, face, hands, gear contact, light motivation, composition and UI readability.
3. **Motion gate:** inspect anticipation, operator turn, weight transfer, weapon raise, blinks, cloth response, camera focus, transitions and final hold. A still image cannot approve animation.
4. **Cinematic edit gate:** refine cuts, lens changes, focus pulls, speed ramps, motion blur, sound and final grade in Blender's camera / compositor / video-sequencer workflow. The current sequence is not yet a finished film edit.
5. **Master gate:** render the 4K/60 master; consider 8K only after the 4K scene, detail and framing are approved and the compute/memory budget is known.
6. **Game integration gate:** only after the separate cinematic master and editable source pass review should its assets, animation and UI be adapted for Godot. The 4K film master is not the in-game lobby renderer.

## Asset policy

The hero character, weapon, wardrobe, river-market architecture, local props, foliage silhouettes and camera choreography should be authored and edited for A-Square. Use scanned materials, HDRIs and selected surface textures to improve physical response; do not substitute a ready-made environment or character kit for our scene. Any reused source must have a clear licence and be modified to fit the Bangladesh setting. Manually typeset Bangla signs from verified text rather than asking a texture generator to invent Bangla lettering.

## Acceptance rule

Do not call this “AAA”, “GTA-grade”, “MW4-grade” or “Black Myth-grade” merely because the script compiles or the scene has many objects. Those comparisons are goals for visual review, and all failed gates must be repaired before the next production render.