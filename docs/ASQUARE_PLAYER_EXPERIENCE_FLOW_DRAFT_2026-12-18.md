# A-Square — Player Experience Flow (Draft 01)

**Date:** 2026-12-18  
**Purpose:** First compact, player-visible flow from discovery and launch through play, campaign completion, session save and exit.  
**Status:** Creative/UX structure for review. It does not lock the plot, final mission count, detailed UI artwork, or implementation status.

## Design premise for this flow

A-Square has three main experience families, as recorded in GitHub issue #81:

- **JibonJatra** — story campaign, open-world life, local activities, Roadline driving/racing and Pitchbound football.
- **Strikefront** — combat experiences, training, survival, arena and future competitive / battle-royale variants.
- **Greenwake** — cinematic adventure, exploration, traversal and environmental mysteries.

The older six-mode labels should sit inside this hierarchy where they belong. They should not compete as six unrelated top-level game families. Generated repeatable local jobs are side-content; they are not the authored main campaign.

## The player sees this, in order

### 0. Before the app — the promise
A cinematic marketing trailer exists outside the game: store page, social channels and launch campaign. It introduces A-Square's identity and broad experience pillars without spoiling the central story. It is not a compulsory video on every launch.

### 1. Install and first boot
Install → small boot check → platform handoff → short original studio identity → **A-SQUARE name reveal**. First presentation may be cinematic; returning launches are much faster and skippable.

### 2. First-run setup
Language → subtitles / accessibility → privacy and permissions → control preference → graphics/performance preset. Ask only what is needed now; advanced settings remain available later.

### 3. Player identity
**Continue as Guest / Local Profile** is available for immediate play. Optional account sign-in and account linking are clearly distinguished. No forced online account for offline story play; no fake server, cloud save, rank, currency or player population.

### 4. First story introduction
A one-time **story prologue** begins after identity setup. It is not another marketing trailer. It introduces the world through a focused cinematic-to-playable sequence: a compelling situation, a small amount of context, player interaction, a dramatic turn and a question that makes the player want to enter the world. It withholds the wider explanation. Skip/replay and subtitle options are present.

### 5. Base content and loading
Load the minimum playable base → verify content → prepare the first lobby scene. The player can reach the lobby without downloading every district or optional pack. Loading shows real stages / bytes / verification, with retry and storage handling—not invented percentages.

### 6. The living login-to-lobby transition
The camera leaves the prologue and arrives in a persistent, interactive A-Square lobby. On capable devices, the backdrop is a composed Bangladesh-rooted 3D environment with restrained motion: character idle, cloth/hair, river/wind/foliage, distant transport and ambient life. On weaker devices, the same composition falls back gracefully to lighter scenes or static art. UI remains readable and responsive.

### 7. The main lobby — the command centre
Player sees:
- **Top identity strip:** profile, avatar, level/rank and actual balances/notifications.
- **Hero stage:** operator/character showcase, inspect camera and future vehicle/weapon display.
- **Primary action:** Play / Continue, tied to the currently selected experience.
- **Three family destinations:** JibonJatra / Strikefront / Greenwake, each with distinct art language and availability.
- **Secondary destinations:** Operators, Loadout, Vehicles, Events, Store, Clan/Social, Journal/Map, Downloads, Settings, Help and Extras/Cinematics.
- Downloads stay accessible here; incomplete online services are visibly unavailable rather than simulated.

### 8. Choose an experience family

**JIBONJATRA**
→ Continue Story / Campaign  
→ Open City / Free Roam  
→ Street Life and local jobs  
→ Roadline (driving, transport, racing)  
→ Pitchbound (football)  
→ District Atlas / world navigation

**STRIKEFRONT**
→ Training / Combat Lab  
→ Last Stand (survival rules)  
→ Arena / match-based combat  
→ Squad / competitive play when real networking exists  
→ Battle Royale only when its full match loop and content are genuinely ready

**GREENWAKE**
→ Chapter selection  
→ Adventure briefing  
→ Exploration / traversal / companion interaction  
→ Clue investigation / environmental puzzle  
→ Action set piece / reveal / chapter consequence

### 9. Select content and prepare
Choose chapter, mission, activity, map or match → view a concise premise and actual availability → check installed content → select difficulty/accessibility → choose relevant operator, loadout, vehicle, team or equipment → view controls and stakes. Story missions also provide a short recap when the player returns after a break.

### 10. Mission / match introduction
A bespoke mode or mission intro establishes location, immediate objective and tone. This can be a seamless playable arrival, a short cinematic, radio/dialogue over movement, or a combination. The player should know when control begins. Avoid repeating a long cinematic template before every mission.

### 11. Play — the core experience
Control passes to the player. The HUD changes to the selected experience. The player explores, observes, traverses, interacts, investigates, drives, fights or competes according to the mode. Narrative information arrives through character behavior, conversations, environmental evidence, optional discoveries and consequences—not endless exposition.

For each main-campaign mission, the dramatic shape is:
**Opening situation → player goal → complication → new information / reversal → escalating decisions → climax → consequence.**
Each mission should feel like a complete, memorable dramatic work, but its length and rhythm should serve that mission rather than padding every mission to the same size. Quiet scenes are allowed when they deepen character, tension or meaning.

### 12. Mid-mission changes
New objectives appear because the situation changes, not because the game needs another checklist. Character relationships, discovered information, alarms, weather, traffic, enemy behavior, resource pressure or player decisions may alter the route. Optional content enriches the world without constantly interrupting the main dramatic line.

### 13. Finish, fail or pause
**Complete** → resolve the mission/match → show meaningful consequences and rewards.  
**Fail** → explain the cause → retry, checkpoint restart or abandon.  
**Pause** → resume, settings, restart checkpoint, return to lobby or exit.  
All routes must preserve a clear sense of whether progress has been saved.

### 14. Debrief and continuation
Story debrief → actual performance and rewards → character/world changes → journal update → next story hook / next mission / free-roam option.  
Competitive modes → results, score, rewards, rematch/party/return.  
Roadline and Pitchbound → event/match results and return to their JibonJatra activity hub.  
Greenwake → chapter consequence, new clue or next chapter.

### 15. The campaign's full dramatic journey
The campaign is structured as a connected causal story, not a collection of unrelated episodes:
**Intriguing opening → personal stakes → expanding world and relationships → apparently separate conflicts → discoveries that connect them → midpoint re-interpretation → costs and reversals → convergence of character goals → final choice / confrontation → emotional resolution → epilogue.**

The exact premise, protagonist, factions, central mystery, reversals and mission count are deliberately not fixed in this flow draft. Those are the next narrative-design layer and must be approved step by step.

### 16. Campaign completion and post-game
Final mission → story/payoff resolution → epilogue → credits → post-game lobby state. The player can then revisit chapters, finish supported side activities, explore remaining districts, complete challenges or continue supported modes. Do not promise New Game+ or endgame systems until they exist.

### 17. End any play session
Pause → save/checkpoint → confirm real save result → return to lobby or exit. If the app closes during a mission, the next launch offers a safe resume/recovery point. A player who leaves halfway through the campaign should not lose unrelated progression.

## Separate mode-specific session loops

- **Strikefront online:** party/roster → real matchmaking → map/rule briefing → loadout → warm-up/deployment → match → results → rematch/party/lobby. If offline bots are used, label them as bots. Disabled network modes do not pretend to search for players.
- **Last Stand:** solo/party setup → arena briefing → spawn → escalating survival loop → win/defeat → score/rewards → retry/lobby. No moving city traffic; parked vehicles may serve as designed cover/props.
- **Pitchbound:** team/formation → match rules → stadium entrance → kickoff → match phases → result/presentation → activity hub.
- **Roadline:** vehicle/route/event selection → race/drive briefing → start grid or open-road start → driving loop → finish/result → garage/activity hub.
- **Greenwake:** chapter briefing → arrival → explore/learn → traversal/puzzle/action variations → reveal → consequence → chapter hub.

## Incomplete content and truthful presentation

An unbuilt feature is labelled **In Development** or hidden from normal Play flow; it is not represented as an operational mode. Missing optional content offers a real download route. A failed download offers retry/resume and does not corrupt the base install. A green CI build, a menu card, a generated catalogue or a cinematic still is never treated as proof of a finished player experience.

## Creative and production principles behind the order

1. Keep the first launch memorable but quick on repeat visits.
2. Let players enter offline/local play without false account or matchmaking gates.
3. Make the lobby a real navigation space, not a video replacing game controls.
4. Reveal story information through action and player discovery wherever possible.
5. Give every campaign mission its own dramatic identity and gameplay purpose.
6. Make cutscenes active and connected to play; keep player control handoffs clear.
7. Use three clear experience families and place activities beneath them.
8. Design all gameplay, camera, animation-state and event logic around replaceable proxy assets.
9. Preserve mobile performance and provide corresponding PC-quality options without assuming one hardware tier.
10. Design endings, failure, interruption, save recovery and return paths as carefully as the opening.

## GitHub evidence reviewed for this draft

- Issue #81 — product hierarchy, mode placement, phone-first constraints and source-of-truth rules.
- Issue #82 — login/lobby baseline and the difference between real page routing and a final visual lobby.
- Issue #84 — Greenwake as an original Bangladesh-rooted adventure pillar.
- Issue #85 — JibonJatra / Roadline / Pitchbound and Strikefront production boundaries.
- Issue #86 — current vehicle-physics limitations.
- Issue #87 — Pitchbound current prototype and missing match/stadium depth.
- Issue #89 — separate Strikefront state-machine requirements.
- PR #90 — prior lobby-first downloads and three-family presentation direction; it remains draft/unmerged.
- PR #100 — 40-second opening film and lobby production bible; it remains draft/unmerged.
- Main-branch `cinematics/README.md`, `cinematics/SHOT_DESIGN.md`, `mission_system.gd`, `systems/mission_factory.gd`, `player.gd`, `vehicle.gd`, `save_system.gd` and `development_state.json`.

This is **Draft 01**. It should be revised at the flow level before locking the story premise or writing any mission dialogue.
