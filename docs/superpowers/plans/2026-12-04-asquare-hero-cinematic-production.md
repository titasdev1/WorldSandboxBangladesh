# A-Square Hero and Opening Cinematic Production Plan

> **For agentic workers:** Use superpowers:executing-plans for native implementation or superpowers:subagent-driven-development for independent reviewed tasks. Do not begin final hero animation until the source, wardrobe and rig gates below pass.

**Goal:** Replace the rejected/legacy hero path with the cousin's approved character, then deliver a coherent trailer-style opening that hands off to login, loading and a fully navigable lobby.

**Architecture:** Blender is the canonical character and cinematic authoring tool. A Rigify control rig drives a deliberately named deform/export skeleton; garments use skinned attachment zones plus cached simulation for free panels. TextureCraft/MaterialCraft author PBR after topology and UV approval. Godot 4.4.1 owns the interactive login/lobby and runtime states. The cinematic master and mobile runtime assets remain separate.

**Tech Stack:** Blender (exact version from the pinned repository installer), Rigify, TextureCraft, MaterialCraft, Construct for modular props only, Godot 4.4.1 and GitHub Actions.

**Specs:**
- docs/animation/ASQUARE_HERO_CHARACTER_AND_COUSIN_HANDOFF_2026-12-04.md
- docs/animation/ASQUARE_OPENING_FILM_LOGIN_LOBBY_PRODUCTION_BIBLE_2026-12-04.md
- docs/animation/ASQUARE_OPEN_SOURCE_ART_TOOLCHAIN_AND_PROMPTS_2026-12-04.md

## Global Constraints

- Preserve the cousin's original high-poly GLB; never overwrite it.
- Do not upload the GLB to Mixamo, cloud texturing or another external service without explicit approval.
- Do not use the rejected MPFB hero as a substitute.
- The 226 source connectivity islands are not semantic labels.
- Use original A-Square characters, costume, UI, animation, effects, sound and environment art.
- Keep Godot at 4.4.1; do not change the engine version during the art pass.
- Do not assume the existing 69-joint Ara rig or 216 clips are compatible with the cousin GLB.
- No paid credits/trials without explicit cost approval.
- Do not claim AAA parity from structural tests or CI; visual review and target-device evidence are required.

## Review Focus

- Mesh shells may not correspond to body parts or garment pieces; manually classify before assigning weights/materials.
- Long robe tails may intersect legs, weapon, sheath or each other during crouches and landings.
- Retargeting from a Rigify control rig to the runtime skeleton may change joint axes, root motion, scale and foot contacts.
- Face/hands may not have topology suitable for close-up deformation; inspect rather than assume.
- Blender and Godot shading/tonemapping may differ; test material response in-engine.

---

### Task 1: Freeze source and send cousin handoff

**Files:**
- Read: docs/animation/ASQUARE_HERO_CHARACTER_AND_COUSIN_HANDOFF_2026-12-04.md
- Read: docs/animation/ASQUARE_OPERATOR_SOURCE_ASSET_AUDIT_2026-12-04.md on PR #99
- Preserve: original user-supplied GLB outside public repo unless user approves another storage location.

- [ ] Record source hash, dimensions, vertex/triangle counts, maps and neutral contact sheet.
- [ ] Make a human-reviewed semantic surface map; never infer parts from island numbering.
- [ ] Obtain cousin's editable high-poly and any deformation mesh; version both separately.
- [ ] Freeze lead hero silhouette, face and proportions before retopology.

**Gate:** The user/cousin confirms the lead silhouette. Do not rig or animate a disputed source.

### Task 2: Deformation mesh and wardrobe

**Files:**
- Create: versioned Blender character source and separate garment objects.
- Create: material-ID and semantic surface manifest.
- Test: front/side/back and extreme-pose deformation contact sheet.

- [ ] Retopologise shoulder, elbow, wrist, hip, knee, ankle, neck and facial deformation loops.
- [ ] Build fitted underlayer, tapered trousers, open-front robe, separate front/back tails, sleeves, sash, armour and accessories.
- [ ] Check body/weapon clearance over draw, crouch, sprint, parry, jump and landing poses.
- [ ] UV unwrap and validate bake cage; preserve high-poly sculpt for normal/displacement baking.
- [ ] Assign independent surface/material IDs for skin, hair, cloth, silk trim, leather, lacquer, steel, bronze and footwear.

**Gate:** No unresolved geometry shells, broken silhouette, UV seams, or garment/body collisions in review poses.

### Task 3: Rig, weights and face controls

**Files:**
- Create: Rigify control rig and named A-Square deform/export skeleton.
- Create: weight-paint report, corrective shape keys and retarget mapping.
- Test: major-joint deformation suite.

- [ ] Generate local Rigify control rig.
- [ ] Bind deformation mesh and hand-paint/repair weights; auto weights are only an initial pass.
- [ ] Add helper bones or corrective shapes for shoulder, elbow, wrist, hip and knee.
- [ ] Add eye, blink, gaze and jaw controls where topology allows.
- [ ] Map to the selected A-Square runtime skeleton; test root/facing axes, scale, hierarchy and weapon sockets.
- [ ] Bake a short retargeted test clip and compare source and target skeletons.

**Gate:** Arms overhead, cross-body reach, crouch, squat, knee lift, sprint pose, weapon grip, jump and landing all deform cleanly.

### Task 4: PBR and look development

**Files:**
- Create: TextureCraft project, MaterialCraft graphs and exported PBR sets.
- Create: neutral turntable, face/cloth/armour close-ups and final-light review.

- [ ] Build reusable weave, silk, leather, lacquer, steel, bronze and skin material families.
- [ ] Paint masks and local details on the approved UV layout.
- [ ] Bake AO/curvature/thickness/normal only after topology and bake-cage validation.
- [ ] Review neutral studio light, face close-up, fabric close-up, armour close-up and final riverfront light.
- [ ] Match materials in Godot 4.4.1.

**Gate:** No waxy skin, flat normal maps, shared roughness response, unintentional black crush or bloom hiding poor surfaces.

### Task 5: Animation proof library

**Files:**
- Create: body-mechanics clips, weapon-contact tests, cloth caches and animation-review reel.
- Test: normal-speed and slow-motion renders.

- [ ] Author idle/breath/gaze/turn, locomotion start/stop, draw/sheath, guard, parry, counter, three-hit combo and recovery.
- [ ] Author jump preparation, take-off, fall, air-dash, roof landing and recovery.
- [ ] Add original spirit echo, blade trail, local distortion, contact sparks and landing response.
- [ ] Simulate only free cloth panels; pin garment attachments and collision-test full move set.
- [ ] Review foot planting, centre of mass, weapon grip, contacts, recovery, facial acting and secondary motion.

**Gate:** Motion reads at normal speed and slow motion with no foot sliding, floating, pose snapping, clipping, broken grip or implausible recovery.

### Task 6: Forty-second opening film

**Files:**
- Create: Blender opening scene, camera/edit markers, title animation, sound cue sheet and render review package.
- Test: continuous proxy edit and phone-aspect title readability.

- [ ] Build macro blade/cloth/water, riverfront crane reveal, hero silhouette, draw, fight phrase, roof leap, title reveal and login handoff.
- [ ] Animate motivated focus, lens, dolly, crane, lateral tracking and cut timing.
- [ ] Add final grade only after set, materials and lighting pass.
- [ ] Render low-resolution 24 fps timing proxies and inspect the complete edit.
- [ ] Render the approved 4K/60 master only after proxy approval; 8K is optional later.

**Gate:** Every shot has a readable subject, continuity, action clarity and legible title at phone sizes.

### Task 7: Login, loading and lobby shell

**Files:**
- Modify only after auditing the selected current branch's login, lobby, profile and navigation scenes/scripts.
- Test: UI state/navigation and responsive layout tests.

- [ ] Keep local guest login; label online sign-in honestly until an identity provider exists.
- [ ] Provide Home, Play, Operators, Loadout, Events, Store, Clan and Downloads.
- [ ] Preserve JibonJatra, Strikefront and Greenwake; Roadline/Pitchbound stay in JibonJatra; Last Stand is distinct from open Strikefront.
- [ ] Make Downloads a permanent lobby destination, not a compulsory pre-lobby gate.
- [ ] Animate panel transitions, selection states, operator idle and camera inspect without obstructing controls.
- [ ] Verify every control, loading state, disabled state, back action and keyboard/mouse/touch behavior.

**Gate:** No dead buttons, fake loading percentages, fake players, duplicated Battle Royale labels or unreadable phone layout.

### Task 8: Runtime integration and device proof

**Files:**
- Export: optimized GLB, PBR maps, baked action clips and VFX variants.
- Test: Godot 4.4.1 import, retarget, startup, UI, Android package and target phone.

- [ ] Import character, wardrobe, skeleton, animations and materials into Godot 4.4.1.
- [ ] Confirm runtime locomotion does not fight root motion or a second movement owner.
- [ ] Confirm graphics tiers, memory budgets and VFX fallbacks.
- [ ] Capture actual phone footage and measure frame pacing, memory and thermal behavior.
- [ ] Keep cinematic 4K/60 master out of the mobile base APK unless specifically justified.

**Gate:** A running Android build on the Redmi target is required before shipping or claiming mobile quality.
