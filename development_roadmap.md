# World Sandbox: Bangladesh — Autonomous Development Roadmap

## Cinematic production upgrade (2026-11-30)

- Canonical source: `cinematics/blender/build_asquare_intro.py`; canonical remote render job: `kaggle/asquare_cinematic_production.ipynb`.
- Audited MPFB 2.0.18 source at tag `v2.0.18`: `HumanService.create_human` and `add_builtin_rig` are valid APIs; the bundled Mixamo rig has 52 bones, including 30 finger/thumb phalanges.
- Upgraded the scene script with articulated glove phalanges, finger/thumb curl keys, relaxed-to-ready arm IK, more layered market architecture/props, a three-wheel rickshaw, river sampan/jetty details, and separate animated title, login, world-loading and lobby beats.
- Extended the sequence from 8 seconds / 192 frames to 12 seconds / 288 frames at 24 fps. The Kaggle notebook and production notes now agree.
- The updated Blender script was AST-parsed and compiled successfully in a Blender 5.2.0 / Python 3.13 read-only audit. This is a syntax check only; MPFB scene generation, Cycles rendering, MP4 encoding, visual QA and Android integration are **not yet verified**.
- The hosted 3D Jutsu project `65e1e62f-0f00-425f-9dd0-b5457c9fbab8` is revision 14. Its Blender 5.2.0 environment did not have MPFB installed, so that study remains a previsualization/reference scene; the MPFB script plus Kaggle T4 x2 is the canonical full-character/render route.
- Current status: `SCRIPT_COMPILED_NOT_RENDERED`. Do not mark the cinematic complete until the full 288-frame MP4, contact sheet, .blend and render diagnostics pass the documented review gate.

Single canonical Godot project. Every workflow/build must operate on this same repository state.

## Current audit (2026-10-13)
- Audited main at commit `00720de2788c375756fcda79ee95c24322fcb246`.
- Latest inspected Android run: [#207](https://github.com/titasdev1/WorldSandboxBangladesh/actions/runs/37979533857), failed in Godot editor/import validation before Android SDK setup and APK export.
- Confirmed parser failures: indentation in `features/feature_003.gd`, untyped `offset` in `systems/game_factory.gd`, and Variant inference in `player.gd`.
- Applied recovery fixes: corrected the three parser failures and made walking direction relative to the rotated camera.
- The preflight gate checks repository structure but does not prove GDScript parses; Godot import/startup validation remains mandatory.
- Asset manifest currently identifies districts, vehicles, characters and props as procedural placeholders; visual quality requires real authored or licensed assets, not more script files.
- Recovery fixes were merged in commit `9806eee6aa4e90072c098ab8fca9bfa40232786c`; canonical run [#208](https://github.com/titasdev1/WorldSandboxBangladesh/actions/runs/38289653294) passed Godot import/startup and Android APK export. Physical-device gameplay remains unverified.

## Staged visual production batch (2026-10-13)
- Added a reusable low-poly humanoid rig with simple gait animation and integrated it into player and inner/outer NPC spawn paths.
- Replaced box-only traffic silhouettes with differentiated procedural car, CNG, rickshaw, bus, motorcycle and police models; wheel geometry rotates while vehicles move.
- Added repeated framed window bands to core-city buildings and a procedural sky/fog atmosphere.
- Added an optional CI fetcher for Kenney's official Car Kit (CC0-1.0). Cars/trucks use imported GLTF/GLB models when matching assets are successfully fetched and imported; custom procedural models remain the fallback. Source: https://kenney.nl/assets/car-kit
- Added material caching and visual-system checks to reduce avoidable allocations and catch disconnected model code.
- Canonical run [#210](https://github.com/titasdev1/WorldSandboxBangladesh/actions/runs/38292883996) passed the production gate, strict source-only Godot import/startup checks, Android APK export, and artifact upload. The official Kenney Car Kit fetch succeeded with 50 GLTF/GLB models. Export logs still contain repeated dummy-renderer `ERROR: Parameter "t" is null.` messages while processing GLBs; export succeeded, but actual device-side model/texturing appearance is not verified. Physical-device gameplay/performance remains unverified.

## Asset-import validation correction (2026-10-13)
- Run [#209](https://github.com/titasdev1/WorldSandboxBangladesh/actions/runs/38292681240) successfully downloaded 50 CC0 vehicle models and passed the production preflight, but failed the strict headless editor/import gate because Godot's dummy renderer logged repeated `ERROR: Parameter "t" is null.` messages while importing GLBs. No APK was produced.
- The retry moved optional asset download after strict script/startup validation, then let the canonical Android export process the asset pack. The downloader excludes duplicate OBJ/MTL sources and retains GLTF dependencies. Run #210 exported successfully but still logged the renderer dummy-storage texture message during GLB import.
- Android export is now successful in run #210. The GLB renderer messages are recorded as an open verification issue, not silently suppressed; check on a physical Android device and revise asset import if models/textures are missing. Keep procedural fallback available.

## Verified state
- Godot 4.4.1
- Android target
- Canonical Android workflow: `.github/workflows/android.yml`
- Physical Android device testing has not been verified.

## Milestones
- [x] 001 Project foundation / Android CI
- [~] 002 Player controller
- [~] 003 Third-person camera + touch camera
- [~] 004 Procedural Bangladesh-inspired city
- [~] 005 NPC behavior
- [~] 006 Traffic
- [~] 007 Local transport
- [~] 008 Rickshaw/CNG fare negotiation
- [~] 009 Economy
- [~] 010 Mission framework
- [~] 011 Police/wanted
- [~] 012 Combat
- [~] 013 Vehicle entry/exit and ownership
- [~] 014 World simulation
- [~] 015 Mobile UI
- [ ] 016 Audio
- [~] 017 Save/load foundation
- [~] 018 Performance/streaming/LOD
- [ ] 019 Game modes
- [ ] 020 Polish
- [ ] 021 QA
- [ ] 022 Release/final archive

## Loop
Inspect → implement highest-priority unfinished system → Godot import/startup validation → Android build → inspect logs → fix failures → checkpoint verified state → continue.

Do not create disconnected projects or nested ZIPs.

## Final
Create exactly one FINAL_GAME_PROJECT.zip from the latest complete canonical project directory. It must contain actual source/assets/configuration and legally redistributable dependencies, not previous ZIP files or filler data.

## Regression rule
- Preserve the existing playable boot path.
- Feature modules are cumulative repository content, not permission to replace the boot scene.
- No feature may be treated as integrated until verified in the canonical running scene.
- One canonical Android workflow is the release gate; no parallel feature-only APKs.

## A-Square scaling architecture
Development batches are measured by integrated playable capability, not workflow/commit count.
- World Factory: district archetypes and procedural expansion.
- Gameplay Factory: dynamic events, objectives, score/reputation and district-aware simulation.
- Vehicle Factory: reusable transport archetypes.
- Content Factory: external authored assets can be streamed into the same canonical project later.
- Every factory must produce player-visible content in the canonical running scene.
- Large batches preserve the playable boot path and produce a buildable Android project.

## Scale strategy
- Build reusable factories that multiply content: world sectors, buildings, props, vehicles, NPC populations, missions, economy, events and gameplay.
- Every factory must produce player-visible content in the canonical running scene.
- Project size is an outcome of legitimate content, not a progress metric.
- External high-storage workspaces are reserved for real authored/generated asset packs when available.

 
## 2026-10 authored-city integration batch
- Added a CI-only optional downloader for the official Kenney City Kit Suburban, Commercial, and Industrial CC0 packs. The downloader reads official asset pages to discover ZIP URLs rather than guessing URLs; each pack has a manifest recording source, CC0 license, model paths, and fallback reason.
- Added `CityAssetFactory`, which reads generated manifests and instances matching authored building/house/shop/office/warehouse/factory models into the existing city lot layout. When the assets are absent or a scene cannot load, the original procedural buildings remain the fallback.
- Added an explicit Python syntax check for the asset pipeline before Godot validation.
- Added production-gate checks to ensure the city asset factory is integrated into the canonical `world.gd` path.
- This batch is not build-verified until the canonical Android workflow succeeds. Even a successful export does not establish device visual quality; imported materials and model scale still need on-device inspection.


## 2026-10 mode lobby and mobile-input correction batch
- Added a crisp, scalable vector first-boot lobby with five selectable modes and clear labels distinguishing current prototypes from future online/real-map features.
- Mode selection is connected to the canonical world: story/explorer select the existing objective chain; free roam and prototype training modes suppress the story objective. The lobby does not claim that matchmaking, online world-roam, or a full battle royale exists.
- Fixed analog-stick drag coordinate handling to use the event's local position consistently. Previously the drag path subtracted the control's global position a second time, which could pull the virtual thumb in the wrong direction and contribute to reversed/unresponsive movement.
- Added player-facing movement orientation so the avatar rotates into the direction of travel.
- This batch is pending the canonical Godot startup/import and Android export workflow; touch feel and mode behavior still require physical-device testing.


## Major navigation/map-learning upgrade (in validation)
- Added a custom vector-drawn city atlas with a readable road grid, six named districts, discovery coloring, player direction marker, and active story objective marker.
- Added a CITY MAP / CLOSE MAP control to switch between a compact navigation display and a larger atlas. The map uses world coordinates, not a static screenshot, and updates against the live player and mission state.
- HUD now shows the current district and live distance to the active story target.
- This remains a fictional starter city map, not real Bangladesh cartography. Real geospatial data needs a licensed data/provider integration and must obey provider attribution and caching terms.
- Next: verify the generated map script and HUD on Godot 4.4.1; inspect imported CC0 asset inclusion and expand actual mission/content systems after validation.


## Expanded navigation and mission feedback batch
- The city atlas now checks the active MissionFactory side-job target before falling back to the three-stage story objective, so its yellow target marker follows the side mission when one is active.
- The HUD now surfaces side-job name/reward, current named district, and live target distance, joining mission selection, map marker, and player position into one feedback loop.
- Canonical project archive workflow now fetches the official Kenney CC0 car and city packs before staging the single project ZIP. It reports included asset-file counts; this addresses the previous mismatch where CI builds could download models but a source-only archive would omit them.
- Archive size remains a measured outcome of legitimate source and licensed content, never generated filler. The archive workflow still requires finalization state to be marked ready.


## High-resolution PBR surface pipeline (pending validation)
- Added an optional Poly Haven CC0 texture downloader. It selects a small curated set of asphalt/road, brick, concrete, plaster, metal, wood, and ground materials from the public asset catalog, preferring 4K maps and 8K road maps when available.
- Added a runtime PBR material factory with procedural fallback. The core and expanded road network, ground, and procedural building shells can use authored albedo/normal/roughness textures when downloaded assets exist.
- Android and project-archive workflows fetch the texture maps after source startup validation, preserving a clean fallback when the public API is unavailable.
- Poly Haven assets are CC0; use of their live API in the game itself is not required. Downloaded maps are self-contained project assets, and missing assets must never break the playable scene.
- Next validation must verify Python syntax, Godot script import/startup, Android export, and report actual texture files downloaded. Texture appearance still requires visual testing on Android.


## Mobile asset-budget and six-mode lobby pass (pending canonical validation)
- Rebalanced the Poly Haven PBR download policy for Android: road surfaces prefer 4K maps, other surfaces prefer 2K, and 8K maps are excluded from runtime packs to reduce APK size and GPU memory pressure. This is a quality/performance choice, not fake file-size reduction; the game still uses licensed, authored PBR textures and procedural fallbacks.
- Reworked the first-boot mode lobby into a three-column, two-row card grid with clearer hierarchy, compact typography, keyboard/controller focus styling, and six connected selections: Deshi Stories, Open City, Last Stand, Combat Lab, Street Life, and District Atlas.
- Added Street Life as a distinct selection that emphasizes the existing market/economy/transport/event systems. It does not claim online multiplayer, real-world Bangladesh map coverage, or a full battle royale.
- Pending: canonical Godot import/startup and Android export; inspect resulting APK/artifact size and confirm the downloaded texture count. On-device layout/touch QA remains necessary.


## 2026-10 unified blueprint and size-audit correction
- Added `DREAM_GAME_MASTER_PLAN.md` as the unified source of truth for the user's complete game vision, cumulative development rules, release gates, size accounting, licensing, and explicit implemented/partial/planned/device-verified distinctions.
- Added `tools/report_build_assets.py` and integrated it into the canonical Android workflow. It writes a machine-readable report with actual APK file bytes when APKs are available, asset pack file counts/bytes, and manifest-derived model/PBR counts. The report uploads separately from the Android artifact.
- Canonical run [#223](https://github.com/titasdev1/WorldSandboxBangladesh/actions/runs/38513708962) passed. Android artifact container is 188,983,443 bytes; separate audit report artifact is 884 bytes. Do not interpret either artifact-container number as the APK's own size. The report's JSON contents have not yet been inspected directly in this record.
- The #220→#221 reduction followed a deliberate mobile texture budget change (8K maps excluded, 4K road / 2K other preference). The asset report is intended to establish the exact contribution rather than guessing.

## 2026-10 first integrated combat-mode rules
- Added `systems/combat_enemy.gd`: health-bearing targets/enemies, pursuit and melee damage in survival mode, hit/defeat callback, and practice-target behavior.
- Added `systems/combat_mode_controller.gd`: Combat Lab starts six practice targets and reports eliminations/completion; Last Stand starts escalating waves, tracks enemies remaining, progresses through three waves, and awards a victory reward. Entering a combat mode restores player health/ammo and resets wanted level.
- Integrated controller lifecycle into `world.gd`, mode selection in `hud.gd`, and HUD health/combat progress. Corrected lobby subtitle to accurately say six modes.
- Merged in commit `123f84f`. Next canonical run must validate script parsing/import/startup and Android export. This is a source-level playable loop, not yet device-verified; aiming, enemy pathing around buildings, difficulty, collision, and FPS need Android QA. Online play and full battle royale remain future systems.

## Release gate: Project A-Square public game identity
- Keep the current project/app identity unchanged while the playable game base and Shariatpur-first map base are still being built and validated.
- Only after BOTH gates pass, rename the in-game title, Godot project name, Android application label, export/artifact names, README and screenshots to **Project A-Square** in one coordinated change:
  1. **Game-base gate:** canonical Android APK exports successfully; Godot parser/headless startup checks pass; the existing playable core, camera-relative round movement stick, camera controls, HUD, missions, vehicles, save/load and settings survive regression checks; no blank-screen or duplicate APK workflow.
  2. **Shariatpur-map-base gate:** Shariatpur-first tile batch has a reproducible manifest and attribution; every included GLB validates; the map package loads through the canonical tile streamer without replacing the current pinned map until explicit promotion; a test APK proves in-game integration and captures a real device or emulator screenshot/log plus measured performance.
- A successful source edit, CI run, or GLB build alone does not satisfy both gates. Do not rename early or claim the map base is complete until these checks are evidenced.

## 2026-10-16 — Shariatpur-first map quality gate and building identity pass

- Merged map-stage gate commit `d6314ccb8ace075a3968d53115f4bf333d8c9c00` (PR #57). Push/PR validation is bounded to two tiles; a manually dispatched `shariatpur_review` stage is the default, clips ground/features to the actual Shariatpur District polygon, caps the final batch at the district boundary, and assembles a standalone `Project-A-Square-Shariatpur-Review-Map-<sequence>` artifact. `full_division` must be explicitly selected after the Shariatpur quality review.
- The previous in-flight full-division sequence ran past the Shariatpur tile range before this gate merged. Its existing batches are mixed-stage/history and are **not** a polished Shariatpur deliverable. Regenerate a clean Shariatpur review sequence from the current main branch before quality acceptance.
- The 0.05° grid calculation reported 60 tiles intersecting Shariatpur and 846 across Dhaka Division in the prior sequence. Tile count is geographic coverage bookkeeping, not visual-quality percentage.
- The new Shariatpur package merger verifies contiguous offsets, duplicate IDs, boundary/stage consistency, attribution, and GLB/manifest counts. Licensed façade imagery and true photorealistic street appearance are still absent; do not claim a 100% real-world replica.
- Merged PR #53 at `b71ae4941791e596ed7dd17256ff093c5d73a8fd`: mapped Bangla/English place names now produce building-specific exterior signboards in the existing real-Dhaka streamer. Main Android run #471 is still in Godot import/startup validation; artifact/device appearance not yet verified.
- PR #52 adds footprint-derived, deterministic building-specific interior dimensions/layouts and fictional residents. Its first Android validation (#468) failed strict GDScript typing; explicit integer/color types were fixed in branch commit `dc11793cb3be12c7b22e790b01637a94fb112e47`, and validation run #470 is still in progress. Do not merge until the canonical Android workflow passes.


## 2026-10-16 — Shariatpur hydrography, building collision, and export validation

- Merged PR #59 as `30bc0e3b4f353d923923dc8707475b114cfe0a0c` after its tested head `7d62ad457907a72094a6cbdc072ebbdd152d0066` passed Fast Map Pipeline Checks (#64), Godot Project Runtime validation (#107), bounded Dhaka Division map workflow (#239), and canonical Android APK workflow #488 / run `38892036942`.
- The Android workflow passed production preflight, pinned-map integrity, Godot import/headless startup, optional CC0 vehicle/city and Poly Haven asset fetches, Android export, APK integrity/checksum verification, exact-size audit, and canonical artifact upload. The uploaded artifact container is 483,692,566 bytes; this is **not** the APK's exact file size. Physical-device playtesting is not performed by this workflow.
- Runtime map streamer now accepts ground-only boundary-clipped tiles to avoid geographic floor holes and restores per-building box colliders from each tile's OSM footprint seeds when the optimized GLB batches building visuals by material. Legacy per-building mesh collision behavior remains preserved.
- The Shariatpur review package inspected from run `38891159212` remains `REVIEW_REQUIRED`: all 60 expected tile offsets and GLBs were present, but only 57 tiles contain renderable OSM features. Three are ground-only: `tile_23p0335_90p3053`, `tile_23p0335_90p5053`, `tile_23p4335_90p3053`. Counts included 34,806 building footprints, 3,056 road ways, and 35,303 interior anchors; 34,782 building heights are estimates. Only 2 mapped trees and 35 utility poles were reported, with 0 mapped street lamps.
- The artifact label omitted its sequence suffix. Trace/fix sequence propagation in workflow assembly/upload metadata without rebaking tiles merely to change a label.
- PR #59 changes improve mapped water polygons, waterways, land use, railway/bridge/road surface geometry, procedural low-poly façade window panels, building height provenance, and empty-tile ground coverage. This is a fidelity improvement, not photorealism; licensed façade imagery and real Android visual/performance review remain absent.
- Next actions: (1) inspect the Shariatpur assembly workflow and artifact manifest to fix sequence-label propagation; (2) trigger a clean Shariatpur review sequence from merged main and inspect the actual package; (3) validate the post-merge-main Android run; (4) keep the pinned in-game map unchanged until package review and runtime/device acceptance pass.


## 2026-10-16 — APK summary shell-quoting defect fixed

- Inspected the full log for canonical Android run `38892036942`, not only its green status. The APK was 491,470,358 bytes with SHA-256 `db30fae41813126e4458f537b7c2595bf75eadff49f65beba845190da26cd3a0`; ZIP integrity and Android v2/v3 signature verification passed.
- The same log exposed a genuine reporting defect: Markdown backticks around nested shell command substitutions caused Bash to attempt to execute the numeric APK size as a command (`491470358: command not found`). This did not invalidate the APK, but made the step summary unreliable.
- Fixed `.github/workflows/android.yml` in commit `bf43113107353095891ae6255a6e08d07b55b3a5` by assigning basename/size/SHA values first and emitting Markdown with `printf`. The workflow's next run must confirm the warning is gone and the summary renders the exact values correctly.
- Signing remains `debug-fallback` because stable release keystore secrets are not configured. A cryptographically valid debug-signed APK is not a production-signed release. The build artifact is available at [canonical build run 38892036942](https://github.com/titasdev1/WorldSandboxBangladesh/actions/runs/38892036942).
