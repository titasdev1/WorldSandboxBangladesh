# A-Square — Game Flow, Systems-First Development and Replaceable-Asset Master Plan

**Record date:** 2026-12-17  
**Status:** Strategic development contract; planning record only, not an implementation or visual-quality claim  
**Canonical repository:** https://github.com/titasdev1/WorldSandboxBangladesh  
**Current inspected main HEAD:** `ffc69d6761082b11a32c5781c7c3c6c720688eef`  
**Engine baseline recorded by the project:** Godot 4.4.1  
**Primary constraint:** No suitable local PC/GPU is currently available; development must remain possible through phone-led planning, GitHub, bounded CI and future accessible compute.

---

## 1. Strategic decision recorded on 17 December 2026

A-Square will follow a **systems-first, replaceable-visuals, high-fidelity-later** production strategy.

The project should not wait for a powerful PC or a high-end GPU before it can make meaningful progress. We will first design and implement the game's complete underlying experience: story structure, world rules, player and camera behavior, vehicles, weapons, combat, NPC/traffic behavior, mission logic, game modes, progression, save/load, lobby navigation, streaming, settings, cutscene timing and camera direction.

During this phase, use deliberately lightweight proxy assets where necessary. They are development instruments, not the intended final art style or release target. Proxies must be proportioned and structured so they can later be replaced by detailed characters, vehicles, weapons, buildings, vegetation, props and effects without rewriting their gameplay systems.

**Important distinction:** we are deferring expensive final modelling, sculpting, retopology, detailed materials, cloth simulation, high-detail animation production and final cinematic rendering—not deferring all animation or presentation logic. Gameplay still needs functional locomotion/combat/interaction animation states, and cutscenes still need timing, blocking, camera paths, transitions and event markers. Low-cost clips or proxy motion are sufficient for early system validation; final character acting, secondary motion, high-end cloth and final renders come later.

This strategy is motivated by the actual development constraint, not by a change in the quality ambition. Do not ship the proxy stage as the finished game.

## 2. What the repository audit found

The repository was inspected on 2026-12-17. These are evidence boundaries, not assumptions:

- `main` was at `ffc69d6761082b11a32c5781c7c3c6c720688eef` (2026-11-30).
- The main-branch `cinematics/README.md` describes a 12-second / 60-fps / 4K master target, source blocking at 24 fps, and a CPU CI check that builds the scene and renders three 1280×720 review stills. It explicitly says that this is not an approved final cinematic.
- That main-branch cinematic document still describes the legacy MPFB-generated operator path. It must not be confused with approval of the intended hero.
- PR #100 is an **open draft**, not merged. It contains a more complete 40-second opening-film, title reveal, film-to-login handoff, login/loading/lobby bible and staged hero-art plan: https://github.com/titasdev1/WorldSandboxBangladesh/pull/100
- PR #99 is also an **open draft**, not merged. Its audit records the cousin-supplied GLB as 128,499 positions / 237,228 triangles, with UVs, normals and three 4K maps, but no skeleton, skin weights, animation or morph targets. It also records 226 connected islands and explicitly warns that they are not semantic part labels: https://github.com/titasdev1/WorldSandboxBangladesh/pull/99
- The 40–50 film-scale campaign mission ambition is a planning target, not a locked count or completed story.
- The existing mission-generation code creates repeatable local-job variants. Those are useful side activities, but a generated job catalogue is not an authored cinematic campaign.
- The master blueprint's verified checkpoint is dated 2026-10-14. Some repository handoff records are older than the inspected main HEAD. Re-audit current code and workflow results before treating old status notes as current.

**Continuity rule:** do not delete or replace the existing player, camera, world, vehicle, mission, economy, map, save/load or build work merely to fit this plan. Inspect and preserve functioning systems. Do not merge draft PRs #99/#100 automatically; review their source, comments, base branch and current relevance first.

## 3. The complete player-facing game flow

This is the proposed end-to-end experience contract, from a cold launch through a finished or unfinished session. It is a design sequence, not a claim that every screen already exists.

### A. Cold launch and first-run path

1. **Boot and recovery check.** Start quickly, validate the last save, recover a safe checkpoint after an interrupted session, check required content manifests and detect whether a previous session ended unexpectedly.
2. **Studio / engine identity.** Show a short original A-Square / studio identity. Keep it skippable after the first presentation; do not force a long movie on every launch.
3. **First-launch opening film.** Offer the authored opening film once as the introduction to the world and central hero. Include a clear skip option. Make it replayable later from Extras/Cinematics. The 40-second riverfront/hero/title concept in PR #100 is the current reference to review, not a locked final edit.
4. **Language, accessibility and privacy.** Choose language, subtitles, text size, control layout, camera sensitivity and accessibility preferences. Explain local data and optional online services accurately.
5. **Login / player identity.** Provide a working local guest profile first. Add account sign-in only when a real identity provider and secure backend exist. Never fake a server account, player count, currency, rank, matchmaking or cloud-save status.
6. **Initial content selection.** Explain base install vs optional map/experience packs. Allow the player to enter the lobby with the base content; do not turn every large map download into a compulsory gate.
7. **Real loading.** Load the selected profile, required scenes, core data, current world pack and needed assets. Show meaningful progress from actual jobs/bytes/stages, plus useful world art, tips or a subdued cinematic camera. Provide cancel/retry/recovery behavior where safe. Never invent a percentage.

### B. Persistent lobby

The lobby is a real navigation hub, not a video background or collection of decorative buttons.

- **Header:** actual profile/avatar, player ID, level/rank, earned balances, notifications and settings. Hide unavailable server-only fields.
- **Hero stage:** a replaceable 3D operator/character with a deliberate inspect camera and later high-quality idle performance. It must not block controls.
- **Primary action:** Play / Continue, clearly indicating the selected experience and whether required content is installed.
- **Experience hierarchy:** use the three family concepts already recorded in PR #100—**JibonJatra**, **Strikefront** and **Greenwake**—as the working top-level experience families. Their exact placement and naming must be reconciled with the older six-mode taxonomy before lobby code is reworked.
- **JibonJatra:** story campaign, open-city free roam, street-life/transport jobs, Roadline driving/racing activities and Pitchbound football activities.
- **Strikefront:** combat-focused experiences, with distinct rules for practice, survival, competitive multiplayer and any later battle-royale experience. Last Stand must not be a duplicate label for the same mode.
- **Greenwake:** authored adventure/exploration chapters. Mark unavailable chapters as in development, not playable.
- **Secondary destinations:** Operators, Loadout, Events, Store, Clan/social, Downloads, Map/Atlas, Settings, Accessibility, Help and Extras/Cinematics. Keep all visible controls functional or visibly disabled with an honest reason.
- **Downloads:** permanently reachable from the lobby. Show real package sizes, bytes, verification, activation, compatibility and storage requirements. Never fake progress.
- **Motion:** calm idle ambience, responsive focus/selection, restrained transitions and useful motion feedback. Preserve phone thumb reach and PC keyboard/mouse navigation.

**Taxonomy reconciliation required:** the older blueprint's Deshi Stories, Open City, Last Stand, Combat Lab, Street Life and District Atlas should be mapped into the new family/sub-experience hierarchy. District Atlas may be a world utility rather than a peer game mode; Street Life may be a JibonJatra activity family. Do not create duplicate top-level buttons merely to preserve every old label.

### C. Starting an experience or mission

1. Player chooses an experience family, then a specific chapter/mode/activity.
2. Show a short, clear information panel: premise, player count only if real, installed content, estimated size, controls, difficulty, rewards and accessibility notes.
3. For a story mission, use a **mission briefing** with location, characters, stakes, known objective and any relevant previous-event recap. Do not reveal twists unnecessarily.
4. Allow loadout/vehicle/character selection only where relevant. Enforce actual unlock and inventory rules.
5. Load the required world sectors and stream any needed resources asynchronously. If the requested content is absent, explain and offer the download path.
6. Enter the mission through a continuous playable transition or authored cutscene. The cinematic should hand control to the player deliberately; never leave the player unsure when control begins.

### D. In-mission experience

Every mission and mode must support a complete lifecycle:

- Mission intro / playable or cinematic opening.
- Objective introduction and readable HUD/map markers.
- Player control, exploration, dialogue, traversal, combat, vehicle or interaction phases as required.
- Objective updates, checkpoints, optional objectives and authored world reactions.
- Failure, retry, checkpoint restart, abandon and pause behavior.
- Mission completion, failure or extraction state.
- Debrief with actual result, earned rewards, consequences and next available step.
- Return to the correct parent page or continue to the next mission.

Every objective must be represented by a real game condition—not just a displayed sentence. Missions should support event triggers, timers, interactables, AI states, path conditions, inventory checks, vehicle states, combat outcomes and branching outcomes where designed.

### E. Session close and story completion

There are two different meanings of “ending” and both must be designed:

**Ending a play session:** pause → resume / settings / restart checkpoint / abandon mission / return to lobby / exit game. Before closing, save safely, finish or cancel background operations, record the last stable checkpoint and report whether saving succeeded. On the next launch, resume or recover honestly.

**Ending the campaign:** create a deliberate climax, resolve the central dramatic question, pay off character arcs and earlier decisions, provide an epilogue and credits, then return the player to a meaningful post-game state. Possible post-game content includes free roam, remaining side activities, collectibles, challenge modes, chapter replay and a later New Game+ only if the underlying systems support it. Do not abruptly trap the player at credits or erase their progress.

The game must also handle interruption, app suspension, low storage, failed downloads, lost connectivity and a crash during a mission without corrupting the main save.

## 4. Narrative development — deliberately small review steps

The campaign should feel like a connected chain of substantial, film-scale experiences, not disposable web-series episodes. Each mission needs its own dramatic shape and emotional purpose while advancing a larger causal story. Complexity must come from character choices, conflicting goals, consequences, mystery, reversals and systems—not from confusing exposition or filler.

**Planning target:** approximately 40–50 main-campaign missions remains a working range, not a fixed promise. The final count should follow the story rather than forcing the story to fill a quota.

Develop the narrative in this order. Do not jump to dialogue before the underlying plot works:

1. **Premise:** about 100 words; protagonist, world, central disturbance, emotional question and the promise of the game.
2. **Core identity:** genre blend, mature tone, themes, moral tensions, grounded rules, cultural setting and the specific reason this story belongs in A-Square.
3. **World and timeline:** locations, factions, institutions, history, geography, economy, technology, social structures and the sequence of events before the opening.
4. **Character engine:** protagonist's external goal, internal need, flaw, contradictions, relationships, opposing forces and how each major character changes.
5. **Main-plot causal map:** what happens, why it happens, who causes it, what it changes and why the next event becomes necessary. Identify reveals and foreshadowing before outlining missions.
6. **Act / movement architecture:** divide the full story into a small number of large dramatic movements. Each movement must change the player's understanding, stakes or available choices.
7. **Mission catalogue:** one concise card per mission—working title, dramatic purpose, opening situation, major turn, climax, consequences, gameplay identity, key cast, location and link to the larger plot.
8. **Mission plot pass:** expand only the selected mission into a beginning, escalation, reversal, climax and aftermath. Confirm it is not repetitive, implausible or emotionally empty.
9. **Scene map:** order the playable sequences, cutscenes, dialogue moments, travel, investigation, stealth, combat, traversal and quiet beats. Every sequence must justify its screen time.
10. **Scene-by-scene pass:** camera intent, character blocking, player agency, environment, triggers, audio, animation requirements, transitions and failure/skip handling.
11. **Dialogue pass:** write dialogue only after plot, scene purpose and character voice are accepted. Then revise for subtext, natural speech, pacing and localization.

**Review cadence:** deliver one small layer at a time. First the premise and high-level story map; then the world/character engine; then the act structure; then mission cards in small batches; then individual mission plots; then scenes; finally dialogue. Keep alternate ideas and unresolved questions visible. A user-approved layer becomes the current baseline, but it can be reopened when a later contradiction or stronger idea is demonstrated. Do not generate millions of pages or silently lock the entire story.

No mission is approved merely because it is long. Each should have a distinct gameplay identity, meaningful stakes, a change in the world or relationships, and a reason it belongs in the campaign.

## 5. Systems to build before final art

Keep systems modular, data-driven and connected to the actual game. Reuse audited implementations and add focused tests.

### A. Global game flow and persistent services
- Boot/recovery, profile selection, settings, front-end page routing and safe scene transitions.
- Versioned save schema, atomic writes, backups and migration.
- Content catalogue, manifest verification, download queue, storage checks, install/activation and rollback.
- Audio/music/ambience routing, localization, accessibility and input remapping.
- Error reporting, telemetry only with appropriate consent, and truthful online/offline states.

Keep global/autoload services few and clearly scoped. Use local scene ownership, signals and typed data resources where a global singleton would create hidden dependencies.

### B. Player and camera
- Movement: idle, walk, jog, sprint, strafe, crouch, jump, fall, landing, vault, climb/ledge and interaction.
- State transitions: input intent → movement/controller state → collision/physics result → animation parameters → camera/audio/UI feedback.
- Health, stamina or other resources only where they serve actual design.
- Combat states: weapon ready, aim, fire, reload, melee, block/parry, dodge, hit, stagger, downed/death and recovery.
- Camera: third-person follow, shoulder swap if needed, aim camera, lock-on if designed, vehicle camera, cinematic camera, collision avoidance, sensitivity, FOV and touch/keyboard/mouse input.
- Player control should not depend on the final mesh. Collision capsule, movement root, sockets and visual rig are separate responsibilities.

### C. Weapons and combat
- Data-defined weapon identity, ammo, fire mode, cadence, reload, spread, recoil, range, damage, projectile/hitscan behavior, attachments, audio/VFX hooks and animation events.
- Hit validation, damage types, armour/resistance where necessary, feedback, hit reactions, death/revive/respawn, score and objective resolution.
- Enemy perception, alert/search/attack/cover/retreat states and navigation.
- Separate game rules from weapon visuals. A final gun mesh should attach to a stable grip/socket contract.

### D. Vehicles and driving
- Data-defined vehicle classes and tuning: mass, dimensions, wheelbase, steering, acceleration, braking, traction, suspension, damage, fuel/battery only if needed, capacity and entry/exit anchors.
- Player enter/exit, seat assignment, driver/passenger roles, camera, reverse, collision, recovery, damage and interaction.
- AI traffic: route graph, lanes/waypoints, following distance, junction priority, pedestrian awareness, yielding, incidents and recovery.
- Keep the physics chassis, wheel/seat/collision/interaction logic separate from replaceable body meshes, interior art, lights and audio.

### E. NPCs, factions, traffic and world simulation
- Distinguish ambient civilian schedules, vendors, mission characters, allies, enemies, police and wildlife.
- Navigation, perception, decision states, daily routines, interaction, dialogue, combat, pursuit, fleeing and despawn/streaming behavior.
- Police/wanted system must have clear escalation, search, pursuit, escape, cooldown and consequences.
- Use distance/importance-based simulation levels to protect mobile CPU and memory.

### F. Mission, dialogue and progression
- Keep authored campaign missions separate from repeatable procedural side jobs.
- Define mission data, objective graph, prerequisites, checkpoints, branch outcomes, rewards, unlocks, failure/retry and replay.
- Dialogue should support speaker identity, camera/portrait direction, subtitles, choices, conditions, mutations and localization.
- Progression: actual XP/rank/reputation, currency, inventory, collectibles and unlock conditions. No decorative or fake balances.

### G. World, map and streaming
- Use a replaceable map-data interface. Keep geographic data, mission placement, navigation, simulation and visual art as separate layers.
- Build a compact, connected Shariatpur-first playable region before expanding to the whole division or country.
- Maintain stable world coordinates, tile IDs, origin metadata, road/landmark identities, district boundaries, POI records, interior anchors and attribution.
- Stream cells and optional packs by distance/priority. Keep collision/navigation and mission-critical data available before decorative detail.
- Keep fictional/generated interiors distinct from mapped facts. Do not imply surveyed visual accuracy where it has not been verified.

### H. Modes and content families
- JibonJatra, Strikefront and Greenwake are the working experience families from PR #100.
- Every advertised mode must have unique rules, lifecycle, UI, scoring/rewards, win/loss, pause/retry, save behavior and end-of-match routing.
- Build a small number of complete modes first. Battle Royale, broad multiplayer, LAN and large-scale online play are later technical milestones, not labels in a menu.
- Pitchbound, Roadline, Last Stand, Combat Lab and Street Life must be designed as clearly differentiated activities, not duplicates with new names.

### I. UI, cinematics and sound
- UI hierarchy, page state, navigation graph, responsive layout, focus, touch targets, back behavior, modal rules and loading/error/empty states.
- A cutscene is a timed event sequence: camera cues, character/prop actions, dialogue, audio, VFX, player-control locks/handoffs, skip/replay and save checkpoints.
- Keep a scene/shot specification independent of the final render assets. Grey-box the complete timing and camera path now.
- Sound design is also specified now: music intention, ambience, Foley, dialogue, UI, weapon/vehicle cues and mix priorities. Final recordings/mix can follow later.

## 6. Replaceable-asset contract

The central technical rule is: **gameplay owns behavior; visual assets express it.**

For each character, weapon, vehicle, environment prop and effect, define a stable contract before detailed production:

- Stable asset ID and version.
- Gameplay root transform, scale convention, facing direction and pivot.
- Collision/physics shape owned separately from render mesh.
- Named sockets/attachment points (hands, weapon grip, sheath, seats, wheels, doors, interaction points, VFX anchors).
- Skeleton/deform-bone naming and retarget map where skeletal animation applies.
- Animation state names, parameters, event markers and expected transition behavior.
- Material slots/surface IDs and optional texture set.
- LOD / proxy / mobile / desktop / cinematic variants.
- Bounds, memory/triangle/texture budgets, attribution, license and source hashes.
- Fallback asset and missing-content behavior.

Use four visual tiers:

| Tier | Purpose | Allowed quality |
|---|---|---|
| 0 — functional blockout | prove scale, collision, route, sightline, trigger and logic | primitive or flat debug geometry; never final |
| 1 — development proxy | validate silhouettes, timing, camera, interaction and gameplay | intentionally lightweight, readable, coherent proxy models and temporary/basic clips |
| 2 — game-ready asset | final playable mobile/PC world | authored or licensed detailed models, PBR, LODs, optimized rig/animation and tested lighting |
| 3 — cinematic source/master | close-up film/trailer/cutscene rendering | highest approved sculpt/detail, layered materials, face acting, cloth, baked caches, high-end lighting, compositing and final sound |

Replacing Tier 1 with Tier 2/3 art must not rewrite player physics, mission logic, weapon behavior, vehicle handling or save data. If replacing a mesh requires rewriting gameplay, the asset contract was not sufficiently separated.

Gameplay animation must be real enough to validate state and timing in Tier 1. Do not make final hero cloth, facial microperformance or 4K/8K rendered cutscenes a prerequisite for building the mission engine.

## 7. Cinematic and animation production under the new strategy

For every major cinematic or mission sequence, author these records before final rendering:

1. Purpose of the sequence and information/emotion the audience should gain.
2. Timeline with shot/beat IDs and intended duration.
3. Camera position, movement, lens/framing, focus subject and transitions.
4. Character/vehicle/prop blocking and action phases.
5. Gameplay event markers and exact conditions that start/end the shot.
6. Dialogue, subtitle, music, ambience, Foley and sound-transient cues.
7. VFX onset/path/duration and collision/contact source.
8. Player-control lock, partial control or return-to-player point.
9. Skip, replay, failure, interrupt/resume and checkpoint behavior.
10. Proxy review acceptance, then final character/animation/material/render acceptance.

The existing PR #100 opening-film plan is the first candidate to reconcile with this sequence contract. Do not treat its draft status as approval. The current 12-second main-branch Blender scene remains a technical/visual reference only until inspected and accepted.

## 8. Technical architecture and tool policy

The current engine baseline in the repository is Godot 4.4.1. Do not upgrade the engine or add plugins as a side effect of an unrelated feature. First prove compatibility in an isolated branch and preserve the Android export path.

Preferred foundation:

- Godot `Resource` definitions for data such as player archetypes, weapons, vehicles, missions, levels, dialogue metadata and content packs.
- Runtime state/controllers for behavior; typed signals/events for cross-system changes.
- Built-in `AnimationTree` state machines/blend spaces for animation graphs, with movement/physics remaining authoritative except deliberately authored root-motion segments.
- `ResourceLoader.load_threaded_request` and its status/progress API for asynchronous resource loading; update UI with actual progress and check completion before retrieving resources.
- Versioned save data with migration tests.
- Automated static checks, headless import/boot, logic tests, Android export and manual target-device QA. A green CI run is not a visual or device-quality pass.

Official references:
- Godot Resources: https://docs.godotengine.org/en/4.4/tutorials/scripting/resources.html
- Autoloads vs local nodes/resources/signals: https://docs.godotengine.org/en/4.4/tutorials/best_practices/autoloads_versus_internal_nodes.html
- Background loading: https://docs.godotengine.org/en/4.4/tutorials/io/background_loading.html
- Saving games: https://docs.godotengine.org/en/4.4/tutorials/io/saving_games.html
- AnimationTree: https://docs.godotengine.org/en/4.4/tutorials/animation/animation_tree.html

### Add-on candidates — compatibility must be checked before adoption

- **Phantom Camera:** a useful camera behavior/transition candidate and listed with a Godot 4.4.1 minimum, but its latest 0.12.1.1 listing is marked unstable (2026-12-03). Test in an isolated copy; do not make it a core dependency without a comparison against the current camera.
- **Dialogue Manager:** useful as a branching dialogue editor/runtime, but the current v4 line targets Godot 4.6+, while the older v3.10 line targets Godot 4.4/4.5. If the engine stays at 4.4.1, evaluate the compatible 3.x release rather than installing the latest major version.
- **Dialogic 2:** requires Godot 4.5+, so it is not a drop-in choice for the current 4.4.1 baseline.
- **GdUnit4:** a testing candidate; the published compatibility table lists v5.x+ for Godot 4.4.1, while v6.x requires 4.5+ and current master targets 4.7+. Pin a compatible release, not the latest branch.
- **Godot MCP:** a future editor-automation experiment, not a current dependency. One public implementation currently describes testing on Godot 4.7, requiring a local editor process and a bridge/server. That does not solve the present lack of a suitable PC or provide cloud GPU rendering by itself. Revisit only when there is an actual reachable editor/compute host, with strict tool permissions and network exposure disabled by default.

No plugin should be added just because it is popular or agent-friendly. Each must solve a defined problem, fit the pinned engine, have a reviewed license, pass a tiny test project and not destabilize the Android build.

## 9. Serial implementation order

Work in small, verifiable steps. Do not attempt the whole game in one giant generation or workflow.

**Stage 0 — repository truth:** inspect current main, draft PRs, code, assets, workflow runs, tests and known defects. Produce a current baseline with implemented / partial / planned / broken / unverified labels.

**Stage 1 — game experience script:** approve the full cold-launch-to-exit flow in Section 3, screen inventory, state diagram and experience-family taxonomy.

**Stage 2 — narrative spine:** create the 100-word premise, themes, world rules, cast, causal plot map and high-level acts. No dialogue yet.

**Stage 3 — gameplay/system design:** specify data contracts and state machines for player, camera, weapons, vehicles, NPCs, missions, modes, world streaming, progression and saves.

**Stage 4 — core playable loop:** boot → lobby → select one experience → load one small region → control player → interact/traverse/complete one authored objective → debrief → save → return/exit. This loop is the integration spine.

**Stage 5 — reusable gameplay systems:** deepen player movement/combat, vehicle handling, NPC/traffic, interactions, weapons, police/wanted and mission objective graphs in coherent batches.

**Stage 6 — campaign and modes:** implement authored campaign missions on the mission framework; make side jobs separate; complete selected modes with real rules before advertising them.

**Stage 7 — world and content scale:** improve the Shariatpur-first map, interiors and streaming, then add validated downloadable districts and more experience chapters.

**Stage 8 — presentation polish:** complete UI hierarchy, sound, proxy cinematics, cutscene systems, animation state coverage and accessibility.

**Stage 9 — high-fidelity art replacement:** when suitable hardware/authorized cloud compute is actually available, replace proxies with approved detailed assets, rigs, authored motion, cloth, materials, VFX, lighting and cinematic renders. Re-run all contracts, import, performance, license and device tests.

**Stage 10 — release validation:** cross-platform performance, controls, save recovery, accessibility, legal/provenance, security, network behavior if applicable, regression and release packaging.

A stage is not complete because a document or script exists. Each needs evidence appropriate to it: review approval, passing test, build output, visual capture, measured performance or physical-device result.

## 10. First immediate design deliverables

The next work should be **design-only and compact**, before new broad coding:

1. A one-page player journey / screen-and-state map from launch to close.
2. A 100-word game premise and one high-level campaign flowchart.
3. A reconciliation table mapping the three experience families to the older six labels and activities.
4. A system contract sheet showing which existing modules can be reused, which need repair, and which are genuinely missing.
5. A first vertical-slice selection with a playable start, one complete mission/objective, debrief, save and return to lobby.

Do not author all 40–50 mission plots or every line of dialogue in this first pass. Review and improve each layer in order.

## 11. Quality and truth rules

- Aim for original, exceptionally polished work, but do not promise a Game of the Year award or claim that one agent can replace an entire AAA studio.
- Use GTA, Call of Duty, Black Myth: Wukong, Where Winds Meet, Forza, Uncharted and other named titles only as references for specific qualities; never copy their protected assets or exact creative expression.
- Scope is not quality. A smaller complete experience with strong controls, pacing, character work, world identity and reliability is better than many unfinished menu labels.
- Keep mobile-first performance real. 4K/8K cinematic source masters are separate from the Android runtime budget; graphics presets must describe settings the device can actually support.
- Do not claim that a scene was rendered, an addon installed, a model rigged, an APK tested, an artifact downloaded or a feature implemented unless the operation and evidence exist.
- Do not state that work continues in the background. Continue only when a tool/workflow is actually run in the current session.
- Record significant decisions, rejected approaches, source links, commits, workflow runs, artifacts and unresolved issues in the repository.

**This document is a strategic planning record. It does not change runtime code, merge draft PRs, approve final art or claim any feature complete.**
