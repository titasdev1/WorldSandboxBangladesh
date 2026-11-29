# A-Square cinematic production

The cinematic track is an editable Blender production, kept separate from the canonical Android boot scene until its assets and review render pass acceptance. The current Android humanoid remains a gameplay fallback; it is not the finished cinematic hero.

## Current authored vertical slice

**12 seconds · 24 fps · 288 frames · 16:9 · 960×540 review render, plus editable Blender source.**

The canonical source is `cinematics/blender/build_asquare_intro.py`; run it through `kaggle/asquare_cinematic_production.ipynb` with Internet ON and GPU T4 x2.

1. **River-market establish and name reveal (frames 1–88):** blue-hour monsoon atmosphere, wet Shariatpur-inspired riverside market, shopfronts, river, jetty, sampan, rickshaw, overhead wires, practical lights and rain. A low camera move resolves on the operator; the extruded A-SQUARE title enters and exits before the login card.
2. **Login (frames 89–138):** the same live 3D environment and operator stay behind a camera-space access panel. Player identity, secure link and continue prompt arrive in a measured hierarchy, then clear for loading.
3. **World loading (frames 139–192):** Shariatpur world-data panel, terrain/urban/interiors/traffic stages, status line and animated progress bar. The progress value is a cinematic placeholder, not a real download system.
4. **Lobby command deck (frames 193–288):** camera pulls back to the live environment. Player/rank first; primary PLAY; distinct LAST STAND (solo) and STRIKE FRONT (squad or solo); world-data state; then loadout/operators/events and secondary navigation. The final lobby layout holds through frame 288.

## Hero character and animation

- MPFB 2.0.18 generates the anatomical human base and Mixamo-compatible deform rig.
- The verified MPFB Mixamo rig definition contains 52 bones, including 30 separate finger/thumb phalange bones.
- The scene script adds a layered field jacket, ballistic carrier, MOLLE loops, belt, pack, radio, boots, headset, glove palms/phalanges, facial accents and an original fictional prop.
- Two-bone IK moves the arms from a relaxed low pose into a two-hand ready grip. Separate finger and thumb joints curl around the prop as the character settles.
- Head, spine, eyes, root turn and secondary costume/prop elements receive authored keys. The MPFB base is a strong anatomical starting point, not a finished AAA hero by itself; face, materials, silhouette, cloth and close-up contact still need image review and further sculpt/texture work.

## Rendering

The Kaggle notebook downloads official Blender 5.2.5 LTS and verifies its SHA-256; fetches MPFB 2.0.18 source at its release tag; runs the canonical script; saves the editable scene before rendering; writes PNG frames; then encodes an MP4, contact sheet and review ZIP.

- Engine: Cycles with denoising.
- Two T4 devices are enabled separately when detected; their VRAM is not pooled.
- Default proof render: 16 samples at 960×540 output. Review representative close-ups and the contact sheet before increasing samples or output resolution.
- Expected output folder: `/kaggle/working/A-Square-Cinematic`.

## Tool roles — fixed production path

- **Blender** is the actual modeling, rigging, shading, animation and rendering tool.
- **Kaggle T4 x2** is the main remote compute/render machine for the MPFB scene and full 288-frame Cycles output. It is not a creative replacement for Blender.
- **3D Jutsu** is a hosted Blender previsualization/editing workspace. Its current A-Square study is revision 14 and can be inspected, but the hosted runtime did not have MPFB installed during capability audit; it is not the canonical MPFB hero render.
- Paid AI video generation is not part of this production path.

## Production boundaries

- This is an authored vertical slice, not a claim of GTA/COD/Black Myth: Wukong parity, final facial acting, final cloth simulation, final audio, a working multiplayer lobby, or in-game integration.
- The riverside set is Bangladesh-rooted original art, not a verified 1:1 replica of a surveyed Shariatpur shop/building/road.
- No ripped commercial-game models, textures, animations, logos, music or sounds are included.
- Do not replace `Main.tscn`, the Android boot path or canonical Android pipeline. Runtime integration follows only after the .blend/MP4/contact sheet are reviewed and asset/performance budgets are approved.

See `SHOT_DESIGN.md` and `ASSET_PROVENANCE.json` for the shot plan and asset/software provenance.
