# A-Square cinematic production

The current Android humanoid is a primitive capsule/box gameplay fallback. It is not suitable as the finished cinematic character. This track builds a separate, editable Blender scene so the intro, title reveal and lobby hierarchy can be developed as authored shots before runtime integration.

## First authored vertical slice

**8 seconds · 24 fps · 192 frames · 960×540 review render.**

1. **Establishing (frames 1–64):** rain-dark Shariatpur-inspired riverside market and jetty at blue hour, slow low camera push, wet asphalt and water, layered shopfronts, electrical lines, warm practicals and rickshaw silhouette. Fictionalized atmosphere, not a surveyed 1:1 replica.
2. **Character performance (frames 65–127):** close camera on an anatomical human generated from MPFB's base mesh, using its Mixamo-compatible deform rig. Head and spine have authored keys; both arms use two-bone IK targets to move from the MPFB rest pose into a defined prop grip. Original field jacket/vest, belt, pouches, pack, radio, boots, gloves and prop are built in the script.
3. **Name reveal (frames 128–158):** camera opens the composition; extruded A-SQUARE title arrives with a metallic accent.
4. **Lobby identity plate (frames 142–192):** profile/rank, primary PLAY, distinct LAST STAND (solo) and STRIKE FRONT (squad or solo), world-data/download state, and secondary navigation enter in sequence.

## Rendering

Use kaggle/asquare_cinematic_production.ipynb with Internet ON and GPU T4 x2. The notebook downloads official Blender 5.2.5 LTS and verifies its SHA-256; it fetches MPFB 2.0.18 source at its release tag; it runs cinematics/blender/build_asquare_intro.py in background Blender; and writes an editable Blender scene, PNG frames, MP4 review render, contact sheet and diagnostics to /kaggle/working/A-Square-Cinematic.

Cycles uses both T4 devices separately when exposed. Their VRAM is not pooled. Default is 192 frames and 24 samples. For a faster proof, set ASQ_SAMPLES=12 or 16; only raise samples after reviewing test frames. The .blend is saved before rendering starts.

## Production boundaries

- This is an authored cinematic vertical slice, not a claim of AAA parity, final character likeness, final facial acting, full cloth simulation, final audio, a working multiplayer lobby, or in-game integration.
- MPFB supplies the anatomical base and deform rig; it is not the completed hero. Review face, anatomy, costume fit, prop grip, posing, lighting and camera before approving.
- All costume/set pieces, scene props, materials, camera choreography and typography are original procedural scene work. No ripped GTA, COD, Black Myth: Wukong or other commercial-game assets are included.
- No music or sound is included in the first preview.
- The riverside set is Bangladesh-rooted original art, not a verified replica of a specific real shop/building/road.
- Do not replace Main.tscn, the existing Android boot path, or canonical Android build. Runtime integration comes only after asset review and regression tests.

See ASSET_PROVENANCE.json for software/data provenance and licence notes.
