# A-Square Kaggle compute bootstrap

## Mobile setup

1. Open https://www.kaggle.com/code and sign in to the phone-verified Kaggle account.
2. Download the notebook file from:
   https://raw.githubusercontent.com/titasdev1/WorldSandboxBangladesh/main/kaggle/asquare_compute_bootstrap.ipynb
3. In Kaggle, create a new Notebook and use the notebook import/upload option to import the downloaded `.ipynb` file. If the mobile layout hides that option, enable your browser's Desktop site mode.
4. Open the notebook's Settings / Session options:
   - Accelerator: choose GPU (P100 or T4 if available).
   - Internet: On.
   - Do not select TPU for this first pass.
5. Start the session and run the notebook from top to bottom.
6. Download `asquare_compute_report.json` from the notebook Output pane and share it in the A-Square conversation.

## Safety and scope

- The notebook clones the public canonical repository `titasdev1/WorldSandboxBangladesh`.
- It runs a GPU smoke test, compiles the map pipeline, and runs local fixture tests.
- It does not download the full Bangladesh OSM PBF, build a full Shariatpur map, change the game, or push to GitHub.
- Never paste Kaggle API tokens, GitHub personal access tokens, passwords, or verification codes into notebook cells or chat.
- Stop the session after the run to avoid consuming accelerator quota while idle.

## Next stages after the report passes

1. Add a controlled Shariatpur tile-batch job using the existing map pipeline and its quality gates.
2. Add an imagery-inference notebook only after lawful source imagery and intended use are established.
3. Add a separate headless Blender rendering notebook for authored login/loading/lobby cinematics, with pinned Blender version and render tests.
4. Export validated GLB/render artifacts for Android integration; never replace the current map or game assets without review.
