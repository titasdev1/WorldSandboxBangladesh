# A-Square cinematic shot design

## Sequence 01 — Riverlight / access / world sync / command deck

**Delivery target:** 12 seconds, **60 fps**, 720 frames, 16:9, **4K (3840×2160)** master. Optional 8K export after 4K visual and memory review. The authoring blocking is created at 24 fps / 288 frames and retimed to 60 fps without compressing the performance. CI review stills are 1280×720 and do not represent the final master.

The objective is a coherent short film, not a menu pasted onto a still. The river-market world stays present across the beats; the operator acts within it; the editorial cut changes point of view; UI hierarchy is layered over the world only when story flow requires it.

## Camera edit and story beats

| Authoring frames | Delivery frames (60 fps) | Shot / beat | Editorial direction |
|---|---:|---|---|
| 1–41 | 1–102 | **01 — River establish** | 32 mm wide view from low river-street height. Reveal wet lane, power lines, river/jetty, market frontage, tree masses and rain. Camera travels toward the operator rather than orbiting a static set. |
| 42–81 | 103–202 | **02 — Hero / A-SQUARE title** | Move into a deliberate hero portrait. Title extrudes and resolves over the world. Key is face, silhouette and the operator's intention; title is secondary to the character. |
| 82–93 | 203–232 | **03 — Hand / weapon insert** | 78 mm close shot with shallow depth of field. Show believable glove-to-prop contact, articulated finger closure and surface response. This cut is a short insert, not a replacement lobby camera. |
| 94–138 | 233–344 | **04 — Login / access** | Return to the main UI camera. The hero and environment remain visible behind the glass access panel. Player identity and continue action are readable in a measured hierarchy. |
| 142–192 | 353–480 | **05 — World synchronisation** | Loading panel introduces terrain, urban, interiors and traffic. A 64% progress display is still a cinematic placeholder, not a live download-manager value. |
| 200–288 | 498–720 | **06 — Lobby command deck** | Pull back to a stable command-deck composition. Profile/rank first; primary PLAY; separate LAST STAND (solo) and STRIKE FRONT (squad or solo); world-data state; loadout, operators, events, map, social and settings. Final hierarchy holds. |

The frame positions above describe authored beats. Blender's camera timeline markers choose the corresponding camera at the cut; all authored animation is then retimed for 60 fps delivery.

## Story and UI hierarchy

1. **Identity:** A-SQUARE mark and player identity with a clear visual focal point.
2. **Access:** secure login, selected player/profile and continue action.
3. **World synchronisation:** district/world data stages and status.
4. **Command deck:** profile/rank; PLAY; LAST STAND (solo survival); STRIKE FRONT (squad or solo); world download; loadout/operators/events; world map/social/settings.

The 64% bar is an illustrative cinematic value until bound to the actual chunk/download manager. Do not present it as real progress.

## Art direction — benchmark traits, original A-Square assets

### World density and lived-in camera language (GTA VI benchmark)
- The set should imply a larger functioning place beyond frame: cables, shop interiors glimpsed through glass, varied roofs, imperfect plaster, signage, road clutter, wet edges, local vehicles, people and distant silhouettes.
- Use camera height, lens and movement to reveal geography and relationships. Avoid a single generic orbit around a centered character.
- Every hero and midground asset should have a specific use, history and material response. Repeated façade patterns must be broken up.

### Character grounding and tactical staging (Modern Warfare 4 benchmark)
- The operator needs mass, planted feet, hip/shoulder counter-rotation, readable gaze and an intentional action.
- Hand-to-prop contact must be physically convincing in the close insert. Wrist, elbow, support hand and each finger must agree with the prop.
- Face, eyebrows, eyelids, mouth and head response should carry intent. Cloth hems, loose straps and pack tails need restrained follow-through, not random movement.

### Organic forms and atmosphere (Black Myth: Wukong benchmark)
- Trees, banana plants, palms, bamboo, reeds and ground cover need distinct silhouettes and layered depth.
- Bark, leaf surfaces, wet soil, moss, water and weathered timber must not collapse into one flat green/brown material.
- Atmosphere reveals distance and light direction. Fog, rain and emissives must never bury the hero or wash the entire frame.

## Handmade environment and surface work

The current authored pass includes custom mesh leaves, tapered trunks, branches, banana fronds, palm fronds, bamboo culms, reed beds, fallen foliage, silt shelves, water surface grid, hanging market textiles and sagging cable runs. These are original scene geometry, not imported prefab environment kits.

Materials use multi-frequency procedural variation for color, roughness and bump. This improves the shader structure but **does not replace scanned PBR maps, handcrafted decals or hero-specific texture atlases**. Those remain a required surface-finishing pass when the render has shown which pixels need them.

Manually typeset Bangla signs from verified text. Never rely on generated pseudo-Bangla lettering. Any external scan, HDRI or model must have a compatible licence and must be edited/placed for the Bangladesh setting rather than copied as a finished environment.

## Production gates — no parity claims without evidence

1. **Scene build:** Blender 5.2.5 creates the MPFB anatomical character, rig, wardrobe, custom environment, camera edit and editable Blender scene without exceptions.
2. **Still-frame review:** inspect opening, hero/title, hand insert, login, loading and final lobby images at useful size. Check anatomy, contact, foliage, weather, material scale, lighting, UI safe margins and location read.
3. **Motion review:** inspect anticipation, body turn, hand/weapon insert, blinks, weight transfer, cloth response, camera cut continuity, transitions and final lobby hold.
4. **Art correction:** fix the largest visible silhouette, proportion, contact, framing, lighting, material and texture defects in that order. Do not bury weak assets under fog or bloom.
5. **Master render:** only after the proof frames pass, render the 4K/60 master. 8K is optional after the 4K scene/detail and available memory budget are proven.
6. **Editorial finishing:** tune cuts, focus, motion blur, grade, transitions and original/licensed sound after the picture edit is reviewed.
7. **Game integration:** adapt optimized assets and lobby UI to Godot only after the cinematic scene passes review. The film master is not the in-game lobby renderer.

## Acceptance

Do not call the scene “AAA”, “GTA-grade”, “MW4-grade” or “Black Myth-grade” merely because the script compiles or the object count rises. The actual rendered images and motion must pass review. The build check is not visual approval; three review stills are a first gate, not a finished animation.
