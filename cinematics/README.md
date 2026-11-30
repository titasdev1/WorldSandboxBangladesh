# A-Square cinematic production

The cinematic track is an editable **Blender** production, kept separate from the canonical Android boot scene until its assets and review render pass acceptance. Blender is the creative tool. Remote compute only runs the same Blender project; it does not create art by itself.

## Delivery target

**12 seconds · 60 fps · 720 frames · 16:9 · 4K (3840×2160)** master by default. An optional 8K export is available after 4K visual review and memory budgeting. Source blocking is authored at 24 fps / 288 frames and retimed to 60 fps, preserving the performance duration.

The CI build-check workflow uses Blender 5.2.5 on CPU and renders three **1280×720 review stills**. These stills prove the scene can build and give an initial art gate; they are not the final master or proof of AAA parity.

## Story and camera edit

1. **River establish (authoring frames 1–41):** low, wide 32 mm river-market shot with rain-dark street, water, jetty, market frontage, overhead cables and foliage.
2. **Hero/title (42–81):** measured move toward the field operative; A-SQUARE mark arrives and resolves.
3. **Hand/weapon insert (82–93):** 78 mm close detail shot for glove/prop contact, finger articulation and material response.
4. **Login (94–138):** return to main camera; player identity, secure access and continue hierarchy over the live 3D environment.
5. **World loading (142–192):** Shariatpur world-data stages for terrain, urban, interiors and traffic.
6. **Lobby (200–288):** profile/rank, primary PLAY, separate LAST STAND (solo) and STRIKE FRONT (squad or solo), world-data state and secondary navigation. The final layout holds.

The source timeline is 24 fps and is retimed to 60 fps. Each authoring frame maps to approximately 2.5 delivery frames. The UI loading value is a cinematic placeholder until connected to the actual download manager.

## Character and environment

- MPFB 2.0.18 generates an anatomical base and Mixamo-compatible deform rig, loaded as a Blender extension.
- The scene adds an original tactical wardrobe, carrier, webbing, pack, radio, boots, headset, hand/prop details and authored character animation.
- The operator's movement includes torso/head acting, stance counterbalance, two-bone arm IK, separate finger/thumb keys, eyelid blinks, small brow/lip response and restrained cloth-tail motion.
- The river-market set includes original façades, signboards, rickshaw, sampan, jetty, tea stall, cable runs, custom foliage species, leaf meshes, reeds, silt and a displaced water surface.
- Materials use multi-frequency procedural color, roughness and bump variation. Scanned PBR textures, handcrafted decals and hero-specific atlases are still needed where the final camera resolves them.

## Current technical pipeline

Canonical script: cinematics/blender/build_asquare_intro.py  
Build-check workflow: .github/workflows/asquare-cinematic-build-check.yml  
High-compute master notebook: kaggle/asquare_cinematic_production.ipynb

The build-check workflow:
- downloads Blender 5.2.5 from mirrors and verifies SHA-256;
- installs MPFB 2.0.18 into Blender's user_default extension repository;
- enables MPFB through Blender's add-on manager;
- builds and saves the editable Blender scene;
- renders opening, midpoint and final lobby stills using CPU Cycles;
- uploads the editable scene, stills, report and logs as a GitHub Actions artifact.

The Kaggle notebook is the later high-compute route for the 4K/60 Cycles render using T4 x2. The two T4 cards are separate devices; their VRAM is not pooled. **Do not spend the Kaggle quota until the CPU build-check and review stills pass.**

## Quality boundary

The current source includes substantial manually authored geometry and animation, but it is **not yet an approved final cinematic**. The first three-still proof must be inspected for anatomy, hand/weapon contact, leaf/foliage realism, building variation, camera composition, UI legibility and lighting. Motion review, surface atlases/decals, additional facial/cloth refinement, editorial grade, sound and Godot integration remain separate gates.

This is a Bangladesh-rooted original scene, not a surveyed 1:1 Shariatpur reconstruction. No commercial-game assets, models, textures, logos, animations, music or sounds are copied. The current film master is separate from the interactive Android lobby.
