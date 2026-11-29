# A-Square cinematic shot design

## Sequence 01 — Riverlight / access / world sync / command deck

**Deliverable:** 12.0 s, 24 fps, 288 frames, 16:9, 960×540 review master plus editable Blender scene.

The objective is a coherent miniature film, not a static lobby screen pasted over a still. The background stays a live 3D set, the character acts inside it, and the interface changes state with the camera rather than replacing the world.

| Frames | Duration | Direction | Animation |
|---|---:|---|---|
| 1–48 | 2.0 s | Establish a rain-dark Shariatpur-inspired river-market street at blue hour. Low 42 mm camera moves through rain haze; river, jetty, shop lights, wires, puddles and rickshaw establish local depth. | Slow dolly and target drift; rain layer travels through frame; practical lights and wet reflections lead toward the operator. |
| 49–88 | 1.7 s | Resolve the operator in a closer hero composition, then reveal the A-SQUARE identity mark while the environment remains visible. | Camera moves 42→52 mm; extruded title and amber line scale into view then clear. Character begins a natural head/upper-body turn. |
| 89–138 | 2.1 s | Login/access scene. The hero and live environment remain behind the glass identity panel. | Login panel enters with player identity, secure-link text and continue prompt; the title card exits before the next beat. |
| 139–192 | 2.25 s | World loading / Shariatpur data synchronisation. | World-data panel enters; Terrain, Urban, Interiors and Traffic labels sequence in; progress bar fills to a cinematic 64% placeholder; panel clears for lobby. |
| 193–288 | 4.0 s | Lobby command deck over the same world. Profile/rank first, primary PLAY next, distinct LAST STAND (solo) and STRIKE FRONT (squad or solo), world data, then secondary navigation. | Camera pulls back; panels slide/scale in sequentially; download-state bar settles; final lobby holds on screen through frame 288. |

## Story and UI hierarchy

The character is the visual anchor. Login and loading are transitions within the same 3D world; they are not separate blank backgrounds. The lobby is the final state, not another duplicate list of Battle Royale buttons.

1. **Identity:** A-SQUARE name reveal, player identity and a clear focal point.
2. **Access:** secure login, selected player/profile and continue action.
3. **World synchronisation:** district/world data stages and an honest progress placeholder.
4. **Command deck:** profile/rank; PLAY; LAST STAND (solo survival); STRIKE FRONT (squad or solo); world download state; loadout/operators/events; world map/social/settings.

The current 64% bar is illustrative. It must be bound to the actual chunk/download manager before runtime integration.

## Art direction

- **Palette:** blue-black monsoon ambience, wet asphalt teal, sodium-amber shop practicals, restrained champagne metal accents. Keep skin and local materials believable; avoid a generic cyan/orange wash.
- **Lighting:** broad cool river-side key, warm shop bounce, restrained cyan rim, readable face key and low wet-street bounce. The face and hand-to-prop contact must remain visible.
- **Lens language:** low tracking establish, gradual push-in, subtle focal-length change, portrait focus, then a measured pull-back for lobby hierarchy.
- **Atmosphere:** rain streaks, humid volume, irregular road puddles, river ripples, emissive windows, timber jetty, sampan and rickshaw. Effects must support scale and depth rather than become glowing decoration.
- **Architecture:** each market façade receives recessed windows, lintels, sills, security grilles, shutters, sign bands, angled awnings, balcony rails, roof tanks, AC units and exposed service runs. Local signs are manually typeset; never invent pseudo-Bangla text.
- **Materials:** procedural roughness/normal breakup for brick, zinc, road, concrete, leather, cloth, rubber, metal and water. The next surface pass must add authored texture atlases and decals where the lens can resolve them.
- **Character:** anatomical MPFB topology with 52-bone Mixamo rig, 30 digit phalanges, layered clothing, carrier webbing, pack, radio, headset, boots and prop. The new finger channels need image review for curl direction, glove intersection and trigger/support-hand contact.
- **Animation:** camera motion, character weight shift, head/eye-line acting, two-bone IK transition from relaxed arms to ready hold, independent finger curl, and UI entrance/exit timing. No static-camera menu swap.

## Production passes still required

1. **First render review:** inspect the MP4 and contact sheet on a phone. Check face scale, anatomy, hands/prop contact, UI safe margins, exposure, rain density and whether the camera reveals the intended local environment.
2. **Rig/pose correction:** validate both IK contacts and finger curl on the rendered character; adjust elbow poles, wrist rotation and finger flexion direction if the frame review shows clipping.
3. **Surface pass:** replace generic procedural breakup with authored atlases/decals for weathered paint, rust, concrete, timber, zinc, wet ground, cloth and Bangla posters.
4. **Character finish:** sculpt/fit costume layers, improve hair/face details, add cloth/strap follow-through and authored facial acting. The MPFB base and procedural wardrobe are not the final hero.
5. **Audio pass:** add original/licensed market ambience, rain, river, UI transitions and music only after the picture edit is approved.
6. **Runtime pass:** export optimized character/prop/environment assets and integrate with Godot only after the editable source and review render pass inspection. Do not replace the Android boot path as part of the cinematic preview.

## Review gate — do not call it finished until

- All 288 frames exist and decode; no black, missing or repeated frames from interrupted rendering.
- No head/eye/hair drift; wardrobe stays attached; both hands visibly contact the prop; fingers curl in the correct direction.
- Login exits before loading; loading exits before the lobby; no UI shrinks away during the final hold.
- Bangla signs render correctly or cleanly fall back to manually authored English if the font fails to download.
- Text remains inside a 16:9 mobile safe area; LAST STAND and STRIKE FRONT are clearly distinct.
- No giant fog noise, over-bright rain, blown emissives or unreadable face exposure.
- Editable .blend, complete MP4, contact sheet, render report and PNG frame sequence are included in the review bundle.
