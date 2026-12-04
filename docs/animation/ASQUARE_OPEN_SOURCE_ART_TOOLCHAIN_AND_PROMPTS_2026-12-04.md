# A-Square Open-Source Art Toolchain and Production Prompts

**Date:** 2026-12-04  
**Status:** Tool roles evaluated; only tools actually installed/connected may be marked active.

## 1. Match the tool to the job

### TextureCraft — PBR surface painting and mesh-map baking

Repository: https://github.com/storytold/texturecraft  
Official app: https://getartcraft.com/apps/texturecraft  
Documentation: https://github.com/storytold/texturecraft/tree/main/docs

Use after semantic body/garment zones, retopology and UVs are stable. Its upstream project documents layer-based PBR painting, masks, mesh-map baking, material authoring and import/export for common 3D formats including GLB/glTF. Use distinct texture sets/layers for skin, hair, underlayer cloth, outer robe, silk trim, leather, armour and steel.

The upstream CLI documents an MCP mode with explicit read/write permissions:
    texturecraft-cli mcp --read-root /approved/input --write-root /approved/output

The project also documents bridge mode for connecting to a running application. Only the specified roots should be exposed; do not grant an automation process unrestricted machine access.

**Current session truth:** TextureCraft is not installed or connected to this session. No TextureCraft repaint, bake or project has been produced for the cousin's GLB. The neutral inspection file remains a diagnostic copy.

### MaterialCraft — procedural material graphs

Repository: https://github.com/storytold/materialcraft  
Documentation: https://github.com/storytold/materialcraft/tree/main/docs

Use for repeatable surface families: woven cloth, silk-like sheen, leather grain, lacquered armour, worn steel, bronze and wet stone. Its node graphs export Base Color, Normal, Roughness, Metallic, Height and AO maps and can be transferred to TextureCraft as a portable material graph. Preserve graph source files and tool version.

MaterialCraft is not a sculptor, retopology tool or rigging system. It is under active development with documented node compatibility gaps; review every output.

### Construct — measured modular props and assembly scenes

Repository: https://github.com/rtmandreyev/construct  
Skill: https://github.com/rtmandreyev/construct/tree/main/skills/construct

Use for named, editable, dimensioned props and modules: roof railings, ghat hardware, gates, hinges, weapon racks, shrine mechanisms and build/assembly reveals. Export original pieces into Blender for final staging.

Do not use it for the human hero, cloth, face, hair, organic skinning or a finished photoreal scene. Its artist skill is parametric structured modelling, not a substitute for sculpting.

### Craft Anything — user-visible reference study and UI behaviour

Repository: https://github.com/storytold/craft-anything

Its Clean Room workflow is suited to studying observable app/game interfaces from user-provided captures or permitted public views. Use it to document page hierarchy, transitions, input states, responsive changes and navigation behavior, then create a new A-Square design. Do not extract proprietary source/game files or copy logos, icons, characters, fonts, animation, music, textures or exact screen layouts.

Craft Anything is not a Blender scene builder, character sculptor, PBR painter, rigging system or 3D animation package. It must not be placed in the character-art pipeline just because its name sounds general-purpose.

## 2. Blender authoring side

Keep Blender as the canonical DCC. Verify the exact version against the selected repository's pinned CI installer before authoring; existing project records mention Blender 5.2.4 and 5.2.5, so do not mix versions without a deliberate choice.

Use built-in Blender features:
- **Rigify** for a human control rig, then define a named deform/export skeleton deliberately.
- **Weight Paint / vertex groups / constraints / corrective shape keys** for deformation repair.
- **Cloth, pin groups, collision objects and baked caches** for free robe panels and sash ends.
- **NLA Editor and Action datablocks** for reusable clips and non-destructive timing.
- **Geometry Nodes** for controlled repeated set dressing, not as a shortcut for hero anatomy.
- **Shader Editor / Principled BSDF** for inspectable material response.
- **Compositor and Video Sequence Editor** for grade, title compositing and final cut.

Rigify stays on the authoring side; do not ship Blender/Rigify as game runtime dependencies. Mixamo is only an optional first-pass auto-rig/motion test and requires explicit permission before the cousin's mesh is uploaded to Adobe. Local Rigify avoids that upload.

## 3. How to extract and use upstream skills responsibly

- Read the TextureCraft AI-agent/control-protocol docs, then use the official CLI/MCP interface with explicit read/write roots.
- Read MaterialCraft's atomic workflow and compatibility/gap notes before designing a reusable graph.
- Read Construct's own skills/construct/SKILL.md before asking it for a modular prop; store only the generated A-Square prop and its provenance.
- Use Craft Anything in Clean Room mode for user-visible UI studies; work from our own captures and create an original hierarchy.
- Extract useful workflow knowledge and code references, not rival game assets or full proprietary content.
- Do not copy entire third-party repositories into WorldSandboxBangladesh solely to claim a skill was installed.
- Record source URL, commit/release, licence, local changes, and asset source/creator in the project manifest.

## 4. Reusable prompt pack

### A. Craft Anything — reference UI and lobby study

> Study the login, loading and lobby behavior only from the reference screenshots, clips or public views I provide. Use Clean Room mode and behave like a normal user. Do not inspect hidden game files, decompile code, extract resources or copy logos, fonts, icons, images, sounds, characters, animations or exact screen layouts. Produce a structured report of page hierarchy, navigation paths, transition timing, focus/selection/loading/disabled states, operator showcase behavior, touch target sizing, back navigation and differences between phone and PC layouts. Then propose a distinctly original A-Square system with Home, Play, Operators, Loadout, Events, Store, Clan and Downloads. Preserve JibonJatra, Strikefront and Greenwake as the three experience families. Output a screen inventory, navigation/state diagram, motion rules, responsive behavior and unresolved questions. Mark anything that cannot be observed instead of inventing it.

### B. Cousin — new human base model

> Use the current cousin-created character as the source reference. Do not replace it with an unrelated generated human. Preserve a high-poly original, and focus on clean anatomical shapes rather than costumes or textures. Make a relaxed A-pose: arms slightly lowered from the shoulders, elbows not locked, open hands with all five fingers separated, legs slightly apart and feet parallel. Keep body, eyes, teeth/tongue and hair/scalp as separate named objects where practical. Avoid fused clothes, armour, straps, weapons or background geometry. If possible, keep clean edge loops around shoulders, elbows, wrists, hips, knees, ankles, neck and eyelids. Preserve the sculpt untouched; a separate lower-density deform mesh is useful if you know how to build it. Deliver editable .blend, GLB/FBX and neutral front/side/back/three-quarter views. We need four distinct human silhouettes plus optionally one statue, not five recolours.

### C. Blender — costume construction

> Design an original A-Square riverblade wardrobe, inspired by broad martial-fantasy principles but not copying an existing game's character. Start with a fitted movement underlayer and tapered trousers. Add a separate open-front long robe with fitted shoulder yoke, left/right front panels, two or more split back tails, sleeve panels, weighted waist sash and restrained articulated armour. Every garment piece must have plausible thickness, seams, overlap, separate material identity and clear attachment points. Keep pinned seams connected to the rig and free panels cloth-ready. Check clearance in draw, crouch, sprint, jump, parry and landing poses. Deliver a neutral-clay fit test and surface/material ID manifest before decorative details.

### D. TextureCraft + MaterialCraft — distinct PBR material sets

> Create independent physically plausible materials for skin, hair, woven underlayer, outer robe, silk trim, leather, lacquer armour, worn steel, bronze fittings and footwear. Each material must have its own base colour and roughness response. Use procedural graphs for weave, leather grain, lacquer wear and steel variation where useful; then paint local masks/details on the actual UV layout. Bake AO, curvature, thickness and normal only after topology and bake cage approval. Keep skin natural, woven cloth rough, silk selectively sheened, leather grained, armour roughness varied and steel metallic. Export separate Base Color, Roughness, Metallic, Normal and AO maps, preserving editable project files. Do not bake final film colour grading into base colour.

### E. Construct — cinematic props and mechanisms

> Build only original, named, measured A-Square set pieces: roof rail, ghat railing, shrine gate, sheath stand, engraved stone marker, gate hinge, weapon rack or a mechanical assembly. Keep components editable and dimensioned. Export GLB/OBJ to Blender with the editable Construct project and provenance. Do not generate a human, robe, face, hair, skinned character or claim photorealism from parametric starting geometry.

### F. Blender — 40-second opening film

> Build an original 40-second A-Square opening film on a Shariatpur/Meghna-inspired riverfront. Use the approved final hero only after costume, rig and deformation tests pass. Sequence: macro blade/cloth/water detail; crane reveal across riverfront; rooftop hero silhouette; eye and weapon-draw close-ups; one readable parry/counter phrase with foot and weapon contact; roof leap with one controlled spirit-echo dash; original A-SQUARE title; smooth login handoff. Use motivated camera paths, lens/focus changes, key/fill/rim lighting, atmospheric depth, cloth follow-through, effects tied to contact and a restrained grade. Keep the title readable on phone. Deliver editable .blend, shot markers, continuous low-resolution preview, render frames, lighting notes and asset manifest. Never render an unfinished placeholder human as the final hero.

### G. Godot lobby — behavior implementation brief

> Implement the approved original A-Square lobby design in the existing Godot 4.4.1 project. Keep the local guest login path and do not claim online authentication or real multiplayer without providers/services. Add Home, Play, Operators, Loadout, Events, Store, Clan and Downloads as actual navigable pages. Keep JibonJatra, Strikefront and Greenwake; Roadline and Pitchbound stay within JibonJatra; Last Stand is distinct from the open Strikefront path; Greenwake stays marked in-development until playable. Downloads remain accessible from within the lobby. Use real button callbacks and honest loading/disabled states; never invent balances, player counts or download percentages. Preserve phone safe areas, thumb reach, keyboard/mouse focus and a clear back path.

## 5. Asset review checklist

A prompt is not a finished asset. Review:
- Front / back / side / three-quarter silhouette.
- Face, fingers, cloth and weapon close-ups.
- Wireframe, UVs, normals, surface zones and topology.
- Weight deformation at every major joint.
- Weapon grip/contact and sheath clearance.
- Cloth pinning, collision, wind response and settle.
- Neutral-light and final-grade material response.
- Title readability on a phone-sized frame.
- Import and playback in Godot 4.4.1.

Maintain per-asset provenance: creator, source URL, licence, version/commit, original file hash, export format, LOD, texture dimensions, skeleton, animation clips and A-Square destination.
