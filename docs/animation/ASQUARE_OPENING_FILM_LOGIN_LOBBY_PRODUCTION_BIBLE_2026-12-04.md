# A-Square Opening Film, Login, Loading and Lobby Production Bible

**Date:** 2026-12-04  
**Status:** Production bible / no final film or visual approval claimed  
**Engine baseline:** Godot 4.4.1  
**Authoring:** Blender using the exact version pinned by the selected repository workflow

## 1. Creative objective

The opening is a short, authored game-trailer experience introducing A-Square. The identity reveal is part of the film, and the film transitions naturally into local login, loading when genuinely needed, and a real interactive lobby. It must not feel like unrelated demos stitched together or a generic logo effect.

The hero is an original martial artist / riverblade with layered flowing garments, a blade, weighty action and restrained supernatural movement. Shariatpur / the Meghna riverfront provides the world's identity through location, architecture, water, weather, street life and sound. All character, costume, UI, effect and sound design must be original or properly licensed.

## 2. Current evidence and boundaries

| Existing work | Verified boundary |
|---|---|
| Cousin's supplied GLB | 128,499 vertices, 237,228 triangles, UVs/normals and three 4K maps; no skeleton, skin weights, animation or morphs |
| Main intro script | Still has an MPFB character-generation path; it does not yet use the cousin's model |
| PR #95 | MPFB isolation review failed visually; do not revive as the hero |
| PR #96 | Projected UV helper for hand-authored meshes; not hero texture approval |
| PR #97 | Weapon props attached to another rig's WeaponR socket; no contact proof on cousin GLB |
| PR #98 | Riverfront camera and far-bank staging change; still needs rendered frame review |
| PR #99 | Source mesh and toolchain audit documentation only |
| PR #90 | Broader lobby/map/animation branch; open, draft, unmerged |
| Existing Ara candidate | 69-joint / 216-clip technical runtime candidate, but a different character and not proven compatible with the cousin GLB |

**Do not animate the unfinished GLB for final shots. Do not replace it with the failed MPFB model.** Work may proceed in parallel on title, environment staging, UI architecture and costume planning, but the hero's long performance starts only after the dressed/rigged character passes the approval gates.

## 3. Forty-second opening sequence

Author timing at 24 fps, with low-resolution review proxies first. The target master is 4K/60 after approval; 8K is optional later. Do not render a master before the continuous proxy edit passes review.

| Time | Shot | Performance and visual beat | Camera / edit intent |
|---|---|---|---|
| 00:00–00:03 | **Black water / first signal** | Extreme detail: a rain or river droplet on the blade, cloth seam reacting to a breath of wind, a hand entering frame | Macro lens, shallow depth, one precise sound cue. Keep the name hidden |
| 00:03–00:08 | **World wakes** | Shariatpur riverfront, ghat, market roofs and opposite bank emerge in dawn / storm-clearing haze; launch craft crosses open water; foliage and textiles move gently | High crane/drone reveal that clears the roofline and establishes water, settlement and far bank. Match water highlights into the next shot |
| 00:08–00:12 | **The silhouette** | Hero on a roof or elevated riverfront edge. Coat tails lag in the crosswind; breath and head angle establish intent | Low three-quarter silhouette; readable blade/sheath. Focus pull from foreground cloth to face |
| 00:12–00:17 | **The draw** | Eye focus/blink, hand to sheath, shoulder and wrist alignment, smooth draw and guard settle. Robe/sash react to acceleration | Close-ups only after grip and blade contact are correct. Let the draw sound and music transient motivate the cut |
| 00:17–00:24 | **One complete fight phrase** | Anticipation, step-in, parry, concise counter, one readable impact, recovery and guard | One motivated orbit or lateral move. Optional brief speed ramp at contact, then return to real-time weight. Show foot plant and weapon contact |
| 00:24–00:30 | **Roof leap / spirit echo** | Crouch compression, push-off, airborne tuck/extension, one controlled magical dash/afterimage, landing compression and recovery | Lateral tracking with background parallax. Preserve silhouette; avoid particle noise |
| 00:30–00:35 | **Name reveal** | Blade arc, water ripple or controlled cloth motion resolves into original A-Square emblem and title | Typography is the hero. "A-SQUARE" must read instantly on a phone; light/material treatment stays restrained |
| 00:35–00:40 | **Film-to-login handoff** | Hero settles into calm idle; riverfront remains gently alive | Camera eases to stable lobby angle; real login UI enters. Let the film replay or skip |

## 4. Animation direction

Every action must read as five connected phases:

1. **Anticipation:** weight shift, foot placement, breath, gaze and preparation.
2. **Action:** clear path, joint sequencing, changing centre of mass and readable silhouette.
3. **Contact:** blade/prop/ground contact aligned with hands, body recoil and sound.
4. **Recovery:** counterbalance, follow-through and return to a controllable pose.
5. **Settle:** cloth, hair, straps, weapon and loose objects finish moving after the body stops.

Never key every joint at once. The torso should lead or counter-rotate for a reason. Review every clip at normal speed and slow motion.

### Original hero clips

**Foundation:** breathing idle, relaxed look, guarded idle, turn-in-place, walk, jog, sprint start/stop, strafe, crouch, pivot, draw, sheath, weapon-ready and weapon-inspect.

**Combat:** guard, parry, deflect, one-hit counter, three-hit combo, charged strike, miss/recovery, hit reaction, stagger, knockback, dodge, roll and floor recovery. Every attack needs a valid return-to-locomotion path and interruption behavior.

**Traversal:** jump preparation, take-off, tuck, fall, controlled air-dash, ledge grab, vault, roof landing, hard landing, roll-out and recovery. A roof leap needs real push-off, a readable arc and landing compression—not a character translated vertically with flapping arms.

**Face and secondary motion:** blink, eye focus, gaze target, head scan, jaw tension, breath, ponytail follow-through, sleeve lag, coat-tail settle, sash drag and armour collision.

### Magic language

Build an original "spirit echo" identity:
- Short-lived pose afterimage offset behind the live actor.
- Tapered blade trail following the actual weapon path.
- Brief local distortion / directional streak at acceleration.
- Contact sparks only at the contact point.
- Landing dust/water response and a ground-scale shockwave ring.

One dominant power accent per shot. Effects must have a clear onset, path, duration and stop. Do not copy a rival game's signature VFX.

## 5. Cloth, rig and contact

Use a hybrid setup:
- Body and fitted underlayers are armature-deformed.
- Collar, shoulder yoke, waist seam and sewn attachment zones are pinned to the skeleton.
- Free robe tails, open sleeve edges and sash ends are separate cloth-ready surfaces with pin groups.
- Armour remains rigid, bone/constraint attached, with clearance at shoulder, elbow, hip and knee.
- Cloth collides with body and armour, responds to acceleration and controlled wind, and settles after movement.
- Cinematic cloth can be simulated and baked; mobile gameplay should use simplified bone-driven or reduced simulation rather than full expensive cloth everywhere.

Required cloth proof: idle → sharp turn → stop → jump → land → settle. Reject floating panels, thigh clipping, exploding folds, excessive flutter or cloth moving before the body.

Required hand/contact proof: reach to sheath → grip → draw → guard → parry → impact → return. Finger intersections or a blade that floats through the hand fail the shot.

## 6. Shading, lighting and grading

Default look proposal: dawn / storm-clearing blue hour, warm horizon, cool river-side shadows. Use motivated key, soft fill and a rim that separates the dark costume from the background. Add local practicals only where they belong.

Keep independent response for skin, hair, woven cloth, silk trim, leather, lacquer, steel, bronze, wood, wet stone and water. Natural skin and readable dark fabric are essential. Do not make all cloth glossy, all metal identical, or all materials use one roughness.

The grade is a final scene-level operation:
- Deep but readable blacks.
- Controlled warm highlights and cool environmental shadows.
- Natural skin hue.
- Highlight roll-off before bloom.
- Atmospheric perspective only where motivated.
- Optional restrained bloom, vignette and grain after the base image is correct.

Review a neutral material turntable, face close-up, cloth close-up, weapon-contact crop and final riverfront shot. Re-check materials in Godot 4.4.1; Blender and runtime tonemapping will not automatically match.

## 7. Login, loading and lobby hierarchy

Cinematic footage must not replace interactive controls.

### Lobby shell

**Top header:** avatar/profile, player ID, level, earned rank, balances, notifications/messages and settings. Show actual local or server state only.

**Primary navigation:** Home, Play, Operators, Loadout, Events, Store, Clan and Downloads. Use original icons plus short readable labels, selected/disabled states and touch feedback.

**Hero stage:** the approved 3D operator with calm idle breathing, gaze and cloth/hair follow-through. Provide a deliberate inspect camera, but do not let the stage obstruct page controls.

**Featured panel:** one primary call-to-action and a small number of genuinely available experiences.

**Experience families:**
- **JibonJatra:** open-world life/story/sandbox; Roadline and Pitchbound are activities inside this family.
- **Strikefront:** combat family; Last Stand must be distinct from the open solo/squad Strikefront path. Do not offer multiple buttons that mean the same Battle Royale.
- **Greenwake:** adventure/exploration; label in development until a playable chapter exists.

**Downloads:** always accessible from the lobby; never a mandatory pre-lobby gate. Show true package size, bytes transferred, verification and activation state. Never fake loading percentages.

### Motion and interaction

- Standard page transition target: 160–260 ms.
- Major hero/page changes: 400–700 ms only when justified.
- Use one clear easing curve, controlled opacity/position/focus transitions, and preserve page selection/navigation context.
- Every button needs a real callback, selected/loading/disabled state and return path.
- Phone layouts must respect safe areas, thumb reach, readable labels and touch targets. Reflow the hero stage rather than shrinking a desktop composition.
- PC layout must support keyboard focus, mouse hover and back navigation while preserving the same information architecture.

## 8. Benchmark the right subsystem

- **Where Winds Meet:** broad reference for long-garment follow-through, acrobatic trajectories and clear martial movement.
- **Black Myth: Wukong:** weight transfer, readable silhouette through fast action, anticipation, impact, recovery and controlled supernatural effects.
- **Modern Warfare campaign:** weapon handling, grip/contact, tactical body mechanics, impact staging and sound-led edits.
- **GTA VI:** small character acting, eye focus, posture shifts, environment storytelling and colour scripting.
- **COD Mobile / AOV / MLBB:** responsive operator/hero showcase, fast mobile navigation, clear state hierarchy and touch-first composition.

These are analysis references only. All A-Square assets must be original or properly licensed.

## 9. Acceptance gates

1. **Grey-box animatic:** shot rhythm, camera composition and edit continuity; no fake final hero.
2. **Approved character:** silhouette, face, costume layers, material IDs and rig pass the character brief.
3. **Animation proof:** one complete draw/parry/counter/recovery phrase and one jump/land/power phrase, reviewed at normal and slow speed.
4. **Cloth proof:** turn-stop-jump-land-settle with no visible clipping or exploding folds.
5. **Look-dev proof:** neutral and final-light renders, face/cloth/armour/weapon close-ups and grade comparison.
6. **Opening film proof:** continuous proxy edit approved; title readable at phone aspect ratios.
7. **Interactive shell proof:** login, loading, all lobby pages, downloads and mode hierarchy work by mouse/keyboard and touch.
8. **Runtime proof:** Godot 4.4.1 import and retarget check, then actual Android capture and frame pacing/memory/thermal measurements on the target device.
9. Only after these gates, render the 4K/60 master. 8K is optional and later.

## 10. Honest completion rule

A script pass, bone count, clip count, successful import or single still is not visual approval. Keep Blender source, GLB/FBX exports, materials, clips, caches, render sequences, manifest and review notes together. Keep the cinematic master separate from mobile runtime assets. No paid generation credits or trials without explicit approval.
