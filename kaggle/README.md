# A-Square Kaggle notebooks

This folder now contains two separate jobs. Keep the validation notebook separate from cinematic rendering so a failed GitHub clone or a long Blender render does not block the other work.

## 1. Compute and map-pipeline bootstrap

Notebook: kaggle/asquare_compute_bootstrap.ipynb

It performs a GPU smoke test, fetches the public canonical repository, compiles map scripts and runs local fixture tests. The Git fetch now retries with HTTP/1.1, removes interrupted partial folders, falls back to GitHub's codeload ZIP and captures clone diagnostics rather than aborting before the JSON report is written.

Import the notebook into Kaggle, select GPU T4 x2 (or the GPU option that is actually offered), enable Internet, and run top to bottom. The report is asquare_compute_report.json.

## 2. Blender cinematic production

Notebook: kaggle/asquare_cinematic_production.ipynb

This is a separate Blender production job:
- Downloads the official Blender 5.2.5 LTS Linux build and verifies its SHA-256.
- Fetches MPFB 2.0.18 source and generates an anatomical human mesh with a Mixamo-compatible deform rig.
- Runs cinematics/blender/build_asquare_intro.py to create an editable scene with an original Shariatpur-inspired monsoon riverside market, MPFB 52-bone Mixamo character, 30 articulated finger/thumb phalanges, layered costume/prop, relaxed-to-ready two-bone IK grip choreography, authored camera, animated title, separate login and world-loading transitions, and final lobby hierarchy.
- Saves the .blend before frame rendering, then encodes an MP4 preview and contact sheet.

The review render is 12 seconds at 24 fps / 288 frames, 960×540 output, Cycles denoising, 16 samples by default. Review the MP4/contact sheet and increase ASQ_SAMPLES to 24–32 only after inspecting key frames and render time. The two T4 cards are used as separate Cycles devices when detected; their VRAM is not pooled.

Expected Kaggle outputs under /kaggle/working/A-Square-Cinematic:
- ASquare_Intro_Production.blend
- frames/asquare_0001.png ... asquare_0288.png
- A-Square_Intro_Lobby_Preview.mp4
- cinematic_contact_sheet.jpg
- scene_build_report.json and kaggle_cinematic_report.json
- blender_render.log
- A-Square-Cinematic-Review.zip (editable scene, MP4, contact sheet, reports and PNG frame sequence in one download)

The cinematic is a first authored vertical slice, not a claim of GTA/COD parity or final in-game integration. Review character anatomy, clothing fit, prop grip, acting, shot composition, lighting and menu legibility first. Do not replace the Android boot scene or existing game path before review and regression tests.

## Kaggle limits and quota management

Kaggle's published notebook specs document up to 12 hours for one GPU session and 20 GB of saved working disk. The commonly documented free GPU quota is about 30 GPU-hours per week (Kaggle may vary the allowance); confirm the exact remaining amount shown in your account. The 30 hours is not a single uninterrupted session. Save work under /kaggle/working and stop the accelerator after outputs are saved.

## Mobile setup

1. Import the selected .ipynb file into Kaggle using the notebook import/upload option (the browser's Desktop site mode may expose the control on Android).
2. In Settings, select GPU T4 x2 and turn Internet On.
3. Run from top to bottom; do not enable TPU for these Blender/Cycles renders.
4. Download the MP4, .blend and report from the notebook Output pane.

## Safety and scope

- The notebooks use public source repositories and public software/asset projects.
- Never paste Kaggle API tokens, GitHub personal access tokens, passwords, or verification codes into notebook cells or chat.
- Stop the session after the run to avoid consuming quota while idle.
- No ripped GTA, COD, Black Myth: Wukong or other commercial-game models, textures, animation clips, logos, music or sounds are included. All A-Square set/wardrobe/props, camera blocking and motion keys in the cinematic script are original project work.
