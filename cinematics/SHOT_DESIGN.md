# A-Square cinematic shot design

## Sequence 01 — Riverlight / identity / command deck

**Deliverable:** 8.0 s, 24 fps, 192 frames, 16:9, 960×540 review master plus editable Blender scene.

The objective is a coherent miniature film, not a lobby screen pasted over a still. The background remains a live 3D set and the camera continues to move while the character and interface enter.

| Frames | Duration | Direction | Animation |
|---|---:|---|---|
| 1–48 | 2.0 s | Establish a wet Shariatpur-inspired river-market street at blue hour. Low 42 mm camera moves forward through rain haze. The river, jetty, shop lights, utility wires, puddles and rickshaw silhouette create parallax. | Slow dolly and target drift; rain layer travels through frame; reflective practical lights carry the eye toward the figure. |
| 49–72 | 1.0 s | Move from location to a tighter hero composition. Keep the environment visible in soft focus rather than cutting to an empty studio. | 42→52 mm lens move, camera eases closer, focus resolves on face/upper torso. |
| 73–127 | 2.3 s | Character reveal. The MPFB anatomical mesh is the base, but the field jacket, vest, webbing, pouches, radio, pack, boots, gloves, prop and facial accents are authored in the project scene. | Head check and subtle spinal counter-rotation; two-bone IK targets bring both hands from the MPFB rest pose onto the receiver and forward handguard while the prop follows the chest. |
| 128–157 | 1.25 s | A-SQUARE title reveal. Widen the lens and allow the river-market lights to remain behind the mark. | Extruded title scales in; camera pulls back; the amber line gives a restrained light accent. |
| 142–192 | 2.1 s | Command-deck/lobby hierarchy enters over the live environment. Profile and rank first; primary PLAY next; distinct LAST STAND (solo) and STRIKE FRONT (squad or solo); world-data state and secondary navigation last. | UI labels slide and scale in sequentially; the data bar fills to 64%; no duplicated Battle Royale buttons. |

## Art direction

- **Palette:** blue-black monsoon ambience, wet asphalt teal, sodium-amber shop practicals, controlled champagne metal accents. Keep skin and local materials believable; do not wash the whole image in cyan/orange.
- **Lighting:** broad cool river-side key, warm shop bounce, restrained cyan rim, soft face key and low wet-street bounce. The face must remain readable inside the atmospheric contrast.
- **Lens language:** low tracking establish, gradual push-in, subtle focal-length change, portrait focus target, then a measured pull-back for the title and interface.
- **Atmosphere:** rain streaks, low humid volume, road puddles, river ripples, emissive windows and the rickshaw's small metal/glass details. Effects must support scale and depth, not become glowing decoration.
- **Materials:** procedural roughness/normal breakup for brick, zinc, road, concrete, leather, cloth, rubber, metal and water. The next art pass should replace generic procedural breakup with authored texture atlases and decal sheets where camera distance justifies it.
- **Character:** preserve the real anatomical topology and deform rig. Clothing is layered, with stitching, folds, strap thickness, fasteners and separate hard-surface kit. Head-mounted details follow the head bone. A later pass must add authored facial acting, better hair, hand-to-prop contact, cloth simulation and detailed material maps.
- **Typography:** manually written Bangla shop signage uses Noto Sans Bengali (SIL OFL 1.1). Shop names/posters should be curated by hand; no generated pseudo-Bangla labels.

## Production passes still required

1. **Image review:** inspect the MP4 and contact sheet on a phone; check face scale, body/wardrobe fit, weapon orientation, UI safe margins and whether the camera reveals the intended local environment.
2. **Animation pass:** correct arm/hand contacts against the prop, add breathing weight shift, head/eye tracking, secondary strap/cloth follow-through, and stronger transition easing from the hero pose to title.
3. **Environment pass:** replace block-only facade portions with modeled doors/shutters, balconies, signage, drains, shop clutter, vegetation, tarp, cables, boats and locally grounded surface decals.
4. **Surface pass:** author texture atlases and decal sheets for weathered paint, rust, concrete, timber, zinc, wet ground and Bangla posters. Add close-up detail only where the lens can resolve it.
5. **Login/loading pass:** build independent animated login and world-download sequences using the same visual language. The current 8-second cut is an intro/title/lobby vertical slice; its 64% bar is a visual state, not a functioning download system.
6. **Runtime pass:** export optimized character/prop/environment assets and integrate with Godot only after the editable source and review render pass inspection. Do not replace the Android boot path as part of this preview.

## Review gate — do not call it finished until

- All 192 frames exist and decode; no black, missing, or repeated frames caused by an interrupted render.
- No head/eye/hair drift; wardrobe remains attached through the pose; hands and prop stay visually coherent.
- Bangla signs render correctly or cleanly fall back to English if the font failed to download.
- Text stays inside a 16:9 mobile safe area and Last Stand / Strike Front are clearly distinct.
- No giant fog noise, over-bright rain, blown emissives, or unreadable face exposure.
- The editable .blend, render report, MP4, contact sheet and PNG frames are included in the review bundle.
