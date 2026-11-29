# A-Square visual review and production reset - 29 November 2026

## Decision

**There is no final MP4 yet.** GitHub Actions run [#88](https://github.com/titasdev1/WorldSandboxBangladesh/actions/runs/46230626178) completed successfully and generated login and lobby candidates as Blender scenes, GLBs and still previews. It did not render or assemble a final video.

## Visual review status

The structural GLB verifier passed, but explicitly did not grant visual approval.

| Candidate | Structural evidence | Visual decision |
|---|---|---|
| Shariatpur login | 710,079 triangles; 426 mesh batches; 44 materials; 63 textures; 26 animation actions; five cameras | REJECTED: badly framed; does not establish the riverfront or communicate the intended composition |
| Delta Command lobby | 91,792 triangles; 25 mesh batches; 16 materials; 24 textures; three exported animation actions | REJECTED: T-pose operators and a sparse hall; does not meet character art or lobby hierarchy standards |

A successful export proves file structure, not artistic quality. Do not call these final art, an approved lobby or an AAA-quality cinematic.

## Production reset

The next pass must be art-first and editorial-first:

1. **Visual development before Blender scripting.** Approve a painted or paint-over key-art frame per shot, including phone crop, value grouping, focal path, palette and UI-safe areas.
2. **Hero assets before filler.** Develop the Shariatpur hero shop, local CNG, launch, ghat/water, foliage and one convincing operator to a reviewed standard before populating background blocks.
3. **High-detail source, measured runtime representation.** Preserve dense offline hero masters. Use sculpt/photogrammetry where useful; bake normal, displacement, roughness and AO when these preserve visible detail. Create LOD/HLOD versions for Godot and profile them on target Android hardware. Do not equate billions of raw triangles with visual quality.
4. **Character performance, not imported clip counts.** Build individual acting briefs, active-idle loops, eye/head/shoulder/weapon/gear timing, facial/gaze work, foot contact, selection transitions and interrupt rules. Three operators must differ in silhouette, face, clothing, gear, palette, posture and behavior.
5. **Lighting/material review before camera polish.** Approve neutral-light material turntables, key/fill/rim relationships, reflections and phone-size legibility before adding camera shake or heavy grading.
6. **Render stills before film.** Review every camera cut. Only after key frames pass should the project render a preview sequence, edit transitions, encode MP4 and inspect playback. A failed film render must not block saving .blend, GLB and PNG evidence.

## Separate responsibilities

- **Login:** cinematic arrival at a specific Bangladesh-rooted place, followed by an operator portrait and original A-Square mark.
- **Loading:** mode-specific key art and a truthful live state machine. JibonJatra, Strike Front, Last Stand, Greenwake and MOBA require distinct visual promises; no mode is artificially constrained to a BR-like map format.
- **Lobby:** real command-hall production design, three distinct operator performances and a working product hierarchy for profile/rank, Play, modes, map/district, party, loadout, events, store, social and progression.

## Triangle and detail policy

Do not build the whole environment as one merged object or spend geometry uniformly. Detail has multiple frequencies: silhouette and large forms, medium construction shapes, micro-surface response, decals, lighting, reflections and motion. Use high-density geometry where it changes silhouette, deformation, contact or visible parallax. Use textures and shading for smaller surface detail. Keep cinematic source assets separate from optimized runtime LODs.

## Research references

- Rockstar Games [GTA VI media](https://www.rockstargames.com/VI/media) and [credits](https://www.rockstargames.com/VI/credits) show separate cinematic-animation, performance-capture and environment-art disciplines.
- Activision's [Modern Warfare animation notes](https://blog.activision.com/call-of-duty/2019-07/Modern-Warfare-Initial-Intel-Detailing-Advancements-in-Animation-and-Authenticity) discuss active idle and head-led motion.
- Epic's [Black Myth: Wukong / UE5 interview](https://www.unrealengine.com/developer-interviews/black-myth-wukong-wows-with-ue5-early-access-visuals?lang=en-US) discusses Nanite and Lumen as specialized visual/workflow systems.
- Riot's [League login animation breakdown](https://www.riotgames.com/es-419/work-with-us/disciplines/art/illustrations-come-to-life-in-leagues-login-screens) explains an illustration-first layered-motion approach.
- [Blender Studio's production pipeline](https://studio.blender.org/tools/pipeline-overview/introduction) separates editorial, concept, modelling, shading, rigging, animation, lighting, rendering, review and colour.
- Godot documents [mesh LOD](https://docs.godotengine.org/en/latest/tutorials/3d/mesh_lod.html) and [visibility-range/HLOD workflows](https://docs.godotengine.org/en/4.5/tutorials/3d/visibility_ranges.html).

These are transferable craft references, not assets or shot designs to copy.
