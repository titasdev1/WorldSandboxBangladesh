# A-Square — Fresh Cycle B, Counts 0131–0140
**Date:** 19 December 2026  
**Sequence:** Continues from counts 0001–0130. This batch differentiates Mission 02 from Mission 01 by making route-use testing—not clue collection—its central gameplay experience.

Each count includes web research, thinking/analysis, a whole-flow rewrite, weakness check, comparison and next improvement decision. Mission 02 remains provisional.

## Count 0131

**Searching web — count 131:** Caliber's mission-design breakdown on how story purpose defines the player's goal, map route and mission segment; Techland's level-design article on how space geometry supports a quest's mechanics.  
**Thinking and analysing — count 131:** "Test a route" is not yet a mechanic. The player needs to experience why one path works for one use and fails for another.  
**Writing — count 131 (whole-flow script):**

> The central 40-mission Missions-mode story moves from Mission 01's address contradiction into Mission 02's practical test. The player joins a route user moving a loaded handcart between the market and temporary shared destination. A narrow short path suits a person on foot but not the loaded cart; a longer path has a difficult turn but supports the load. The player must clear and navigate the route, then record what was actually tested. JibonJatra separately offers Deshi and Vice City-style urban missions; Strikefront and Greenwake remain distinct. The girl adds a second route note that suggests the atlas is part of a larger plan.

**Checking — count 131:** a physical mechanic is introduced; ensure the cart handling feels responsive and does not become tedious escort AI.  
**Analysis and compare — count 131:** Caliber and Techland show that the map and mission's purpose should be built together; the route itself is the level's core challenge.  
**Thinking ways to improve — count 131:** test the handcart as a simple interactive object with weight, turning radius and path-width constraints before adding dialogue.

## Count 0132

**Searching web — count 132:** game-level design research on designing spaces for different player abilities, movement constraints and path readability.  
**Thinking and analysing — count 132:** route usefulness cannot be reduced to "cart fits / cart doesn't fit." It should reflect different legitimate user needs.  
**Writing — count 132 (whole-flow script):**

> Mission 02 tests the same connection for three different journeys: a loaded market cart, a group travelling to a learning space and an older resident who needs a stable, predictable path. The player accompanies one route user at a time and sees why a route that is efficient for one person may be unsuitable for another. The atlas records distinct use cases rather than one universal rating. Missions mode's 40-mission story advances as the protagonist understands why the girl refuses to publish one simple route score. JibonJatra's Deshi and urban mission families remain separate.

**Checking — count 132:** multiple user needs create meaningful route choices; avoid reducing disability or age to a simplistic obstacle system.  
**Analysis and compare — count 132:** good level design accounts for how different players and characters use a space, not just the shortest route.  
**Thinking ways to improve — count 132:** create route-access profiles grounded in consultation and make each profile's needs visible without stereotyping.

## Count 0133

**Searching web — count 133:** local Shariatpur reporting on riverbank changes and livelihoods, combined with mission design articles about using weather/environment only when they change player decisions.  
**Thinking and analysing — count 133:** adding rain, mud or water for visual drama can be superficial. Environmental conditions must affect the route in a legible, fair way.  
**Writing — count 133 (whole-flow script):**

> Mission 02 takes place under a changing but readable environment condition. A section of the route is more difficult after recent rain, while a covered or raised alternative takes longer. The player travels with the route user and compares the time, load and access consequences. The environment affects movement and sound, but never hides the objective or traps the player unpredictably. The route observation is timestamped so the atlas does not claim that today's condition is permanent. The central 40-mission story progresses; JibonJatra's Deshi and urban missions remain separate optional experiences.

**Checking — count 133:** the environment now changes the gameplay; weather must be authored and tested rather than used as random punishment.  
**Analysis and compare — count 133:** Shariatpur's riverine context supports changing conditions as a story pressure, while mission-design principles require every environmental effect to serve an action.  
**Thinking ways to improve — count 133:** prototype dry/wet route states and verify that the player can read the change, recover from slips and still reach the destination.

## Count 0134

**Searching web — count 134:** Rockstar's discussion of consistent AI/world systems during missions, and Techland's explanation of designing NPC routes and quest spaces together.  
**Thinking and analysing — count 134:** if the player has to test a route, ambient NPCs should use it plausibly. Otherwise the world contradicts the mission.  
**Writing — count 134 (whole-flow script):**

> Mission 02 uses a shared route simulation. A vendor, porter, passenger and cart do not all move at the same speed or use the same width. The player observes traffic patterns, waits for a safe gap, helps reposition an obstacle and follows the route user's demonstration. NPCs respect the same geometry outside the mission; no invisible mission-only barrier appears. The atlas records route purpose, time and tested conditions. Missions mode's central story advances through the girl's evolving plan, while JibonJatra's separate Deshi and Vice City-style urban missions use the same world rules.

**Checking — count 134:** consistency between mission and world is clearer; full traffic simulation could be expensive, so the prototype should use a bounded local route.  
**Analysis and compare — count 134:** GTA VI development commentary stresses blending mission and open-world systems; Techland's approach treats NPCs and level geometry as part of the quest.  
**Thinking ways to improve — count 134:** build a small route traffic test with three agent types, collision recovery and distance-based simulation before connecting it to the full city.

## Count 0135

**Searching web — count 135:** Caliber's description of mission segment construction and greybox iteration, and Techland's use of varied player activities between quest stages.  
**Thinking and analysing — count 135:** Mission 02 needs a beginning, middle and end with different actions, not just one cart escort.  
**Writing — count 135 (whole-flow script):**

> Mission 02 moves through three gameplay phases: prepare the load and choose a route; travel and adapt to obstacles; arrive and compare the actual result with the prediction. During preparation, the player checks load balance and secures the cart. During travel, they steer through a narrow turn and negotiate passage. At arrival, they compare time and access with the atlas entry. A small unexpected delay reveals that route conditions change by time of day. The 40-mission story gains a new use-based record and a lead to the girl's next field location. JibonJatra remains separate open-world content.

**Checking — count 135:** the mission has multiple phases; the interaction must remain fun and avoid excessive low-speed pushing.  
**Analysis and compare — count 135:** Caliber's multi-segment mission model supports distinct activities within one dramatic objective.  
**Thinking ways to improve — count 135:** prototype each phase separately, measure repetition, then connect only the interactions that contribute to the same route-use question.

## Count 0136

**Searching web — count 136:** Rockstar's discussions of relationship storytelling through context-sensitive interactions and Naughty Dog's approach to performance and character behaviour.  
**Thinking and analysing — count 136:** Mission 02 should change the protagonist's relationship with the route user and reveal one new facet of the girl without delivering a biography.  
**Writing — count 136 (whole-flow script):**

> The route user begins impatient with the protagonist's questions, because the player is slowing down a task that has a deadline. During the journey, the protagonist helps with the load rather than asking for more explanations. This practical assistance changes the tone. At the destination, the route user shares one detail about the girl: she tested the same path earlier, but left before anyone could thank her. The detail reveals her routine and purpose without turning her into a saint. The 40-mission story develops trust through action; JibonJatra's separate mission families remain optional.

**Checking — count 136:** character change occurs through behaviour; avoid a simplistic "help once, earn trust" meter.  
**Analysis and compare — count 136:** contextual relationship design shows that small actions can change how characters interact; A-Square should make the action relevant to the route task.  
**Thinking ways to improve — count 136:** write a relationship beat that includes a boundary, a moment of disagreement and a later acknowledgement, not just a gratitude line.

## Count 0137

**Searching web — count 137:** participatory-mapping principles on community control, source attribution and permission; mission design research on environmental clues that lead to a second interpretation.  
**Thinking and analysing — count 137:** the girl's parallel work must advance the plot while the protagonist plays, not appear only as a convenient note after a mission.  
**Writing — count 137 (whole-flow script):**

> During Mission 02, the player notices a small, newly placed route marker that is not on the protagonist's atlas copy. A witness says the girl placed it earlier, after asking permission from the people who use that corner. The player can verify the mark but cannot automatically publish its meaning. At the mission's end, the atlas receives a time-stamped update attributed to the girl. This proves she is actively gathering evidence elsewhere. The central 40-mission story advances on both timelines; JibonJatra's Deshi and urban missions remain separate open-world content.

**Checking — count 137:** her agency changes the world state; the marker's permission and source must be explicit to avoid violating the story's own ethics.  
**Analysis and compare — count 137:** participatory-mapping practice and environmental narrative support clues that have provenance, context and permissions.  
**Thinking ways to improve — count 137:** define how the game signals an authored atlas update, how the player can inspect its source, and when it can be used.

## Count 0138

**Searching web — count 138:** CDPR's quest production pipeline and Caliber's mission design, especially how a player's discovery can reveal the larger purpose behind an apparently small task.  
**Thinking and analysing — count 138:** the mission needs an escalation beyond "the route is different." The player should discover that someone is preparing to decide the future of the shared access point.  
**Writing — count 138 (whole-flow script):**

> At the end of Mission 02, the player sees the same route sketched on a formal planning board, but the drawing assumes every user can enter from one central approach. A date and meeting notice reveal that a fictional Temporary Access Council will soon review the consolidated plan. The girl's new marker is not a secret route to herself; it identifies a missing access need the plan does not show. The 40-mission central story now has a deadline and a larger consequence. JibonJatra's Deshi and urban missions remain separate open-world experiences.

**Checking — count 138:** a deadline and larger decision are introduced; the player must understand the council's role without being bombarded by institutional exposition.  
**Analysis and compare — count 138:** effective quest design reveals the larger conflict through a concrete object and location, not an abstract briefing.  
**Thinking ways to improve — count 138:** stage the board as a visual comparison the player can understand in under a minute; use only one new institutional term at this point.

## Count 0139

**Searching web — count 139:** Caliber's repeated-testing and mission-structure guidance, plus player-experience research on fail states and recovery in escort/traversal sequences.  
**Thinking and analysing — count 139:** Mission 02 could frustrate mobile players if they must protect an NPC and balance a cart simultaneously. The difficulty needs a fair, low-friction design.  
**Writing — count 139 (whole-flow script):**

> Mission 02 lets the player choose how much help to provide. The route user controls the cart while the player clears obstacles, or the player may take control of the cart for a short section if they prefer direct handling. If the load shifts, the player can recover it without losing the mission. The route test records what happened but does not fail the central story for one mistake. The player's approach changes the route user's trust and the detail they share about the girl's earlier visit. Missions mode continues through the same central arc; JibonJatra's side mission systems remain separate.

**Checking — count 139:** recovery is fair and accommodates mobile controls; dual-control complexity must be prototyped before committing to it.  
**Analysis and compare — count 139:** production testing exposes where an intended mechanic becomes frustrating; mission design should preserve the story objective even after local failure.  
**Thinking ways to improve — count 139:** prototype NPC-controlled and player-controlled cart variants, compare control burden and select one primary interaction with an accessible assist option.

## Count 0140

**Searching web — count 140:** final comparison of quest/level-design collaboration, route geometry testing, consistent mission/world AI, contextual relationships, participatory-map provenance and mobile readability.  
**Thinking and analysing — count 140:** Mission 02 now has a distinct purpose: test access through real use, reveal the girl's parallel fieldwork, and expose the upcoming decision. It is no longer a repeat of Mission 01's address puzzle.  
**Writing — count 140 (whole-flow reconstruction):**

> A-Square begins with a playable address contradiction and an earned title reveal. Missions mode carries the central 40-mission story. Mission 01 teaches the player to distinguish remembered names, observed routes and permission boundaries. Mission 02 changes the gameplay: the player travels with a route user, prepares and moves a load through different access conditions, tests the route at a real use level and records a time-stamped result. Character behaviour, traffic, spatial audio and route geometry communicate the problem. A new atlas mark reveals the girl's independent work, while a formal board reveals the coming shared-access decision. JibonJatra separately holds Deshi and Vice City-style urban missions; Strikefront and Greenwake remain distinct.

**Checking — count 140:** the first two missions now have different gameplay memories and linked story consequences; the next challenge is Mission 03's community-learning access situation and the first act's emotional development.  
**Analysis and compare — count 140:** the research consistently points to story-led objectives, tested geometry, believable NPCs and mechanics that express the mission's human question.  
**Thinking ways to improve — count 140:** the next batch should write Mission 02's scene packet and expand Mission 03, while tracking the central character arcs and ensuring the 40-mission campaign does not become a sequence of access surveys.

## Research references revisited for counts 0131–0140

- [Techland — Places and their stories: Quest Design & Level Design](https://techland.net/blog/places-and-their-stories-quest-design-level-design)
- [Caliber — About our approach to creating missions](https://playcaliber.com/en/news/700/about-our-approach-to-creating-missions/)
- [Rockstar / TechRadar — GTA VI mission design and world systems](https://www.techradar.com/gaming/rockstar-says-gta-6s-mission-design-allowed-opportunities-we-have-never-had-before-to-inject-dialogue-into-the-open-world-experience-to-bind-it-together-with-the-story-being-told-this-is-the-most-seamless-experience-we-have-achieved-in-a-game)
- [Naughty Dog — The Last of Us Part 1 narrative game design](https://www.gamedeveloper.com/design/the-last-of-us-part-1-narrative-game-design)
- [Game Informer — Side Quest Syndrome: Designing The Road Less Traveled](https://gameinformer.com/b/features/archive/2017/02/09/side-quest-syndrome-designing-the-road-less-travelled)

**Status:** Cycle B counts 0131–0140 are ten additional sequential whole-flow rewrites and reviews. The route/cart mechanic and AI behaviour are not implemented or tested.
