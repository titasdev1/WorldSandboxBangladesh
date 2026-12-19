# A-Square — Player Experience Flow, Draft 02

**Date:** 2026-12-19  
**Status:** Cumulative reconstruction after revision passes 0001–0073. Player-facing flow only; the main story premise, plot, cast and mission catalogue are not yet locked.  
**Engine/product context:** one Godot 4.4.1 Android-first game, designed to scale to PC. Gameplay and sequence logic must work with replaceable lightweight assets before expensive final art/rendering.

## The player's journey — from discovery to closing the game

**Before installation — the promise.** A-Square's external marketing trailer introduces its world identity and three experience families. It is not forced into the game on every launch and never presents unavailable features as already playable.

**Launch — identity.** The game performs a quick save/content recovery check, shows a short studio identity, then makes the A-SQUARE name reveal. First launch includes language, subtitles, accessibility, control and privacy choices; returning launches skip repeated setup and reach the useful screen quickly.

**Profile — access.** The player continues with a local/guest profile or optionally links a real account. Offline story play is not blocked by account registration. Cloud sync, rank, friends, balances and online population are shown only when backed by real services.

**First story experience — the hook.** After profile setup, the player enters a one-time interactive prologue—not another advertisement. It begins with an understandable human situation in a distinctly Bangladesh-rooted place, gives the player control early, teaches only the controls needed for the immediate task, introduces a grounded character worth caring about, then escalates through a complication and a consequential clue. It ends with a new responsibility or unanswered question. The full mystery is not explained. The prologue can be skipped/replayed, with correct save-state handling.

**Preparation — real loading.** The game loads only the lobby and the content required for the next experience. Progress reflects real tasks, bytes, verification and activation. Optional districts, high-resolution art and other packs remain downloadable from the lobby; missing packs never corrupt the base experience.

**The living lobby — command centre.** A composed 3D environment presents the selected operator/character, profile, actual progression, one prominent Play/Continue action and three clear family destinations. The scene uses restrained operator, foliage, water/weather and distant-life motion, with a lower-cost fallback on weaker hardware. Navigation remains readable and usable.

**Choose a family.**
- **JibonJatra:** continue the authored campaign, enter the same open city, discover local stories and street activities, drive/race through Roadline or play Pitchbound football. These are connected experiences inside one living world.
- **Strikefront:** enter training, Last Stand, arena or future competitive modes. Each has distinct match rules. Bots, LAN and online players are clearly distinguished; unavailable network services are not faked.
- **Greenwake:** enter original adventure chapters built around exploration, traversal, companion relationships, environmental clues, puzzles, action and story revelations. Fictional locations and history are never misrepresented as real archaeological fact.

**Select and prepare.** Choose a chapter, mission, activity, map or match. See a short premise, current objective, real prerequisites and content status. Receive an optional recap if returning after a break. Select only the operator, equipment, vehicle, team or tools that actually matter to this activity.

**Mission or match opening.** The introduction is chosen for its dramatic purpose: a playable arrival, environmental discovery, radio exchange, short in-engine performance or full cinematic. It establishes location, stakes and immediate intent without repeating a long film before every mission. The handoff to player control is unmistakable.

**Play.** The HUD reflects the chosen experience. The player explores, observes, speaks, traverses, investigates, drives, fights or competes. Objectives change because the situation changes—new evidence, a character's action, a decision, a threat or a world event. The story is carried by gameplay, relationships, dialogue, environment and consequence. Quiet moments are used when they deepen character or tension; major set pieces change the player's problem rather than merely increasing spectacle.

**Resolve and continue.**
- **JibonJatra campaign:** each mission has its own opening, escalation, reversal, climax and aftermath. The target remains approximately 40–50 main missions as a working ambition, not a quota. After a mission, the player usually remains in the city or returns to a diegetic safe place; the main lobby is optional, not a compulsory stop after every mission.
- **Strikefront:** deployment → match → victory/defeat/results → rematch, party or Strikefront hub.
- **Roadline / Pitchbound:** event or match result → garage/team/activity hub inside JibonJatra.
- **Greenwake:** chapter consequence → next lead or chapter hub.

**Pause, failure and interruption.** The player can resume, adjust settings, retry from a valid checkpoint, abandon safely or return to a suitable hub. Failure explains its cause. Saves are versioned, validated and safely written; interruption recovery protects unrelated progress.

**Campaign ending and post-game.** The main story converges on its central dramatic question, resolves the protagonist's arc and pays off important relationships and clues. An epilogue shows what changed in the world. Credits lead to a stable post-campaign state where supported free roam, side activities and replayable chapters remain available.

**Close the game.** Pause → save/checkpoint → confirm the actual save result → return to lobby or exit. On the next launch, the player can resume the last safe activity or continue from the correct campaign state.

## The intended dramatic spine (not yet the plot)

Intriguing personal hook → growing relationships and local stakes → wider world and conflicting interests → apparently separate problems → evidence that connects them → a re-interpretation of earlier events → costs and reversals → convergence of character goals → final decision/confrontation → emotional resolution → epilogue.

The story premise, protagonist, opposing forces, central mystery, revelations and exact mission count remain deliberately open. They will be developed in small approved layers: premise → world and characters → causal plot → acts → mission cards → individual mission plots → scenes → dialogue.

## Flow rules that survived the revision passes

1. Trailer, name reveal and story prologue have different jobs.
2. Profile and save identity exist before story progress begins.
3. A playable moment arrives early; the prologue is not a passive feature montage.
4. The three top-level families are JibonJatra, Strikefront and Greenwake.
5. Side-job variants are not counted as authored main-campaign missions.
6. JibonJatra campaign continuity remains in the world; no compulsory lobby ping-pong.
7. Each mode has its own start-to-result-to-return lifecycle.
8. Cutscene length and style follow dramatic purpose; not every mission begins with a long movie.
9. Player agency, truthful online status, real loading and safe saves are non-negotiable.
10. Proxy assets can carry gameplay and camera logic now; final animation/render assets can replace them later without rewriting core systems.

## Research and project evidence

See [the iterative revision log](ASQUARE_ITERATIVE_PLAYER_FLOW_REVISION_LOG_2026-12-19.md) for the source bank and 73 cumulative editing passes. This draft draws on creator/developer discussions of active cinematics in Uncharted 2, Ghost of Tsushima's player-guided world and environmental systems, Red Dead Redemption 2's sense of life, and Expedition 33's distinctive creative identity. These are craft references, not stories, characters, images or mechanics to copy.

This is Draft 02—not a locked story bible, implementation report or claim that every described feature exists in the current build.
