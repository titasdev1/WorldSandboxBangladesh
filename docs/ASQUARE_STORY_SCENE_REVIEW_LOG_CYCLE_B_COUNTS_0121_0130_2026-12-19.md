# A-Square — Fresh Cycle B, Counts 0121–0130
**Date:** 19 December 2026  
**Sequence:** Continues from counts 0001–0120. This batch evaluates Mission 01 as a phone-first playable scene: route clarity, visual hierarchy, audio cues, NPC behaviour, player-camera handoff, atlas UI, missed-clue recovery and the distinct gameplay identity of Mission 02.

Each count contains the research lens, diagnosis, whole-player-journey rewrite, check, comparison and next improvement decision.

## Count 0121

**Searching web — count 121:** mobile-game UX and game accessibility research on readable visual hierarchy, touch target size, visual clarity and limiting simultaneous UI demands.  
**Thinking and analysing — count 121:** Mission 01 can be narratively clear on paper but confusing on a phone if the player has to read two paragraphs while moving through a crowded space.  
**Writing — count 121 (whole-flow script):**

> A-Square begins with a playable address contradiction in a researched Shariatpur-inspired place. The title reveal follows the player's first consequential action. Missions mode carries the central 40-mission story, beginning with a short, readable Mission 01: one objective, one visible landmark, two distinct route descriptions and two people with different needs. The atlas opens only at a safe point; while moving, the player sees a compact route cue and one interaction prompt. JibonJatra separately offers Deshi and Vice City-style urban missions, while Strikefront and Greenwake remain distinct. The ending pays off the personal journey without hiding essential clues in tiny text.

**Checking — count 121:** phone-first clarity is foregrounded; the interface still needs testing with actual screen sizes and text scaling.  
**Analysis and compare — count 121:** accessibility practice shows that information hierarchy and input size matter; a mobile player cannot process a desktop-style quest journal while navigating.  
**Thinking ways to improve — count 121:** create a one-screen objective test, large text option and reachability map for all Mission 01 controls.

## Count 0122

**Searching web — count 122:** level-design research on teaching players through landmarks, framing, contrast and environmental navigation rather than only arrows.  
**Thinking and analysing — count 122:** the two routes must be visually distinguishable without color alone; color-only markers are weak for accessibility and small displays.  
**Writing — count 122 (whole-flow script):**

> In Mission 01, the old route and the current route use different physical evidence: one retains a remembered sign and an obstructed approach; the other is shown by a maintained marker and a path people actively use. Shape, position, lighting and sound reinforce the difference, so color is never the only clue. The player follows the route, tests it and records the result before the notice handoff. The central 40-mission story grows from this discovery. JibonJatra's Deshi and urban mission families remain separate. The player can use a map arrow for assistance without losing the satisfaction of reading the world.

**Checking — count 122:** the clues can be read through multiple channels; ensure the route design does not inadvertently imply that the remembered path or its name is obsolete.  
**Analysis and compare — count 122:** strong environmental navigation uses consistent landmarks and layered signals; it guides attention without reducing the world to marker-following.  
**Thinking ways to improve — count 122:** prototype route markers in silhouette, low contrast, color-blind simulation and reduced-screen-size conditions.

## Count 0123

**Searching web — count 123:** GDC/game-audio articles on spatial audio as navigation and environmental storytelling, with dialogue intelligibility in dense soundscapes.  
**Thinking and analysing — count 123:** the opening sound motif can support navigation, but if it behaves like a magical direction indicator it will feel artificial.  
**Writing — count 123 (whole-flow script):**

> Mission 01 uses sound as evidence, not a supernatural compass. The meeting point has an identifiable sound that becomes clearer as the player approaches, but walls, traffic and distance change what is audible. A witness points to the actual source, and the player verifies it visually. The motif introduced in the opening returns naturally in the space and later becomes a musical phrase in the campaign. Missions mode's 40 missions use sound motifs to carry memory and character, not to replace objectives. JibonJatra's Deshi and urban missions remain separate open-world content. Strikefront and Greenwake maintain their own audio identities.

**Checking — count 123:** sound supports both navigation and storytelling; audio cues need subtitles/visual alternatives and mono-speaker checks.  
**Analysis and compare — count 123:** spatial audio can guide attention and reveal environmental context, but it must work alongside readable visuals and accessible cues.  
**Thinking ways to improve — count 123:** define an audio cue matrix with distance, obstruction, direction, subtitle/visual alternative and dialogue priority for each Mission 01 sound.

## Count 0124

**Searching web — count 124:** animation and AI design articles on NPC routines, contextual reactions, gaze and activity-based storytelling in open-world scenes.  
**Thinking and analysing — count 124:** NPCs in Mission 01 cannot freeze in place to deliver clues. Their behaviour should establish why their account is credible and make the world feel active.  
**Writing — count 124 (whole-flow script):**

> The two Mission 01 witnesses remain engaged in tasks while the player interacts with them. One is preparing goods and remembers the former place name; the other handles route movement and understands load/access limits. They look toward the landmark they mean, pause when asked to reveal private details and continue their work when the player leaves. Their dialogue is short and contextual. In the central 40-mission story, character behaviour carries subtext; JibonJatra's Deshi and urban missions use the same world logic at a broader scale. The girl is present through her independently made corrections, not a static quest marker.

**Checking — count 124:** witness behaviour supports credibility; NPC schedules must not cause them to disappear before the mandatory objective is recoverable.  
**Analysis and compare — count 124:** open-world character design benefits when actions, gaze and routines reinforce dialogue rather than stopping to explain everything.  
**Thinking ways to improve — count 124:** define a small NPC state machine for Mission 01 witnesses: work, notice player, answer, refuse/private boundary, resume task and return-to-objective.

## Count 0125

**Searching web — count 125:** Naughty Dog and God of War developer discussions of camera language, seamless control transitions and staging for playable cinematic sequences.  
**Thinking and analysing — count 125:** the opening title and Mission 01 must not repeatedly seize control for camera movements that the player has already understood.  
**Writing — count 125 (whole-flow script):**

> The opening begins with a directed camera, then hands control to the player at the first consequential action. Mission 01 maintains gameplay camera control through navigation and conversations, using brief authored framing only when the player needs to see a clue or a relationship shift. The notice handoff is playable. The title reveal is the one deliberately composed identity moment, and its final image becomes the player's immediate Mission 01 state. The central 40-mission story reserves larger camera choreography for earned set pieces. JibonJatra's separate missions keep the same control language, avoiding a jarring reset when the player returns.

**Checking — count 125:** control ownership is clearer; camera assistance must not obscure touch controls or target interactions.  
**Analysis and compare — count 125:** Naughty Dog and Santa Monica Studio describe camera choices as a collaboration between staging and player control, not a trick repeated in every scene.  
**Thinking ways to improve — count 125:** produce a camera/control ownership timeline and test the handoff on a phone with the actual touch HUD active.

## Count 0126

**Searching web — count 126:** mobile UX research on progressive disclosure and minimizing overlays, plus the narrative design of diegetic interfaces in story games.  
**Thinking and analysing — count 126:** the atlas interface is central but could overwhelm the opening if all data fields appear at once.  
**Writing — count 126 (whole-flow script):**

> The player sees the atlas first as a physical sheet with three visual layers: remembered place, route used now and chosen future. In Mission 01, only the selected route, source and permission mark are shown. The full evidence panel opens at a safe corner or from pause. The player can inspect who supplied the information, its date, confidence and sharing permission without stopping the live scene repeatedly. Missions mode's 40 connected missions gradually introduce advanced comparison tools as the story requires them. JibonJatra's separate missions use lighter local knowledge cues, not the central campaign atlas as a universal checklist.

**Checking — count 126:** progressive disclosure supports pacing; the physical prop and digital state must remain identical after saving/reloading.  
**Analysis and compare — count 126:** progressive disclosure lets a complex system start simple and deepen with player need, which fits an onboarding mission.  
**Thinking ways to improve — count 126:** prototype the folded-sheet prop, compact HUD and expanded atlas screen with a save/reload test between states.

## Count 0127

**Searching web — count 127:** Caliber's account of greybox testing, map geometry validation and repeated mission playthroughs; Techland's process for verifying the prologue's path and player learning.  
**Thinking and analysing — count 127:** a mission that only works when players follow the designer's exact path is brittle. Missed clues and alternate routes must not break the story.  
**Writing — count 127 (whole-flow script):**

> Mission 01 has one clear mandatory outcome—deliver a verified public route notice—but several ways to learn enough. The player may hear the old name from a witness, inspect a landmark or compare a sign. The new route may be tested directly or observed through a route user. Optional details deepen the girl's method but never block completion. The central 40-mission story acknowledges the player's approach through small trust/timing variations, while JibonJatra's open-world missions remain separate. Failure restarts nearby and preserves evidence already verified.

**Checking — count 127:** recovery logic is defined; the actual greybox must test whether alternative clues are obvious enough and not too generous.  
**Analysis and compare — count 127:** Caliber and Techland stress testing mission geometry rather than trusting the design document.  
**Thinking ways to improve — count 127:** write a player-path test matrix covering missed witness, skipped optional clue, wrong turn, delayed handoff, privacy-respecting choice and interrupted save.

## Count 0128

**Searching web — count 128:** Game Informer's analysis of side-quest design and main-path clarity, plus Techland's emphasis on distinct quest identity and pacing.  
**Thinking and analysing — count 128:** Mission 01 needs memorable optional discoveries, but optional content cannot become a disguised collectathon.  
**Writing — count 128 (whole-flow script):**

> Mission 01 contains at most three optional discoveries: a former route mark, a third local place name and a small sign that the girl has visited earlier. Each discovery changes interpretation or provides context; none grants meaningless currency or is required to understand the mission. The central 40-mission story keeps its causal spine intact. JibonJatra's Deshi and Vice City-style urban mission families provide much broader optional activity in the open world. Strikefront and Greenwake remain distinct. The player's first session ends with a clear reason to continue, not a list of missing collectibles.

**Checking — count 128:** optional content is selective; discoveries need to be placed where curious players naturally notice them without mandatory search fatigue.  
**Analysis and compare — count 128:** good side content has its own story and world value; padding an opening with checklist items weakens the central promise.  
**Thinking ways to improve — count 128:** test whether each optional discovery changes knowledge, emotion, relationship or future opportunity; delete it if not.

## Count 0129

**Searching web — count 129:** Techland's quest-design article and CDPR's quest-writing process; compare route verification against transport-use simulation.  
**Thinking and analysing — count 129:** Mission 02 must not repeat Mission 01's clue-comparison task. It needs a new verb, measurable system and emotional consequence.  
**Writing — count 129 (whole-flow script):**

> Mission 01 teaches that two addresses can describe one place from different perspectives. Mission 02 moves from naming to use: the player travels with a route user and tests the same connection under a different load, schedule or access need. The path may work for a person on foot but fail for a loaded cart or a group arriving at a different time. The player records a witnessed use case with permission. This changes the atlas from a set of place names into a practical tool. JibonJatra's Deshi and urban missions remain separate open-world stories; the central 40-mission plot continues through consequences.

**Checking — count 129:** Mission 02 has a new gameplay purpose; the route constraint must feel locally plausible and be supported by vehicle/traffic mechanics.  
**Analysis and compare — count 129:** quest/level design needs a distinct player action and a physical space that makes it meaningful.  
**Thinking ways to improve — count 129:** prototype three candidate route-use constraints and choose the one that is visually legible, mechanically engaging and grounded in local research.

## Count 0130

**Searching web — count 130:** final review of mobile UX, environmental navigation, spatial audio, NPC state behaviour, camera control, progressive disclosure and greybox mission testing.  
**Thinking and analysing — count 130:** the first mission must be readable on a phone, emotionally human, mechanically meaningful, robust to player variation and distinct from Mission 02.  
**Writing — count 130 (whole-flow reconstruction):**

> A-Square introduces the player through a playable Shariatpur-rooted routine and an address contradiction. Missions mode carries the central 40-mission story, beginning with Mission 01: the player follows a readable route, observes two people who use the same place differently, tests what is physically possible and records only what contributors permit. Visual landmarks, spatial sound and character behaviour communicate the clues without a long exposition panel. The atlas unfolds progressively at safe moments. Optional discoveries deepen the girl's independent work but do not block progress. Mission 02 begins a different challenge—testing how a route works under actual use. JibonJatra's Deshi and urban missions remain separate.

**Checking — count 130:** phone-first usability is integrated with story and mission distinction; there is still no real device test or playable greybox evidence.  
**Analysis and compare — count 130:** the research converges on a production truth: clear spatial design, contextual performance, progressive UI and repeated playtesting are part of narrative quality.  
**Thinking ways to improve — count 130:** the next batch should define Mission 02's exact playable constraint and write its scene treatment, while Mission 01 moves into a greybox specification and test checklist.

## Research references revisited for counts 0121–0130

- [Techland — Places and their stories: Quest Design & Level Design](https://techland.net/blog/places-and-their-stories-quest-design-level-design)
- [Caliber — About our approach to creating missions](https://playcaliber.com/en/news/700/about-our-approach-to-creating-missions/)
- [CD Projekt RED quest design process, Game*Spark, 22 November 2026](https://en.gamespark.jp/article/2026/11/22/2574.html)
- [Naughty Dog — The Last of Us Part 1 narrative game design](https://www.gamedeveloper.com/design/the-last-of-us-part-1-narrative-game-design)
- [PlayStation Blog — The Art of the Scene: Cinematic Challenges in God of War](https://blog.playstation.com/2018/09/28/the-art-of-the-scene-cinematic-challenges-in-god-of-war/)
- [Game Informer — Side Quest Syndrome: Designing The Road Less Traveled](https://gameinformer.com/b/features/archive/2017/02/09/side-quest-syndrome-designing-the-road-less-travelled)

**Status:** Cycle B counts 0121–0130 are ten additional sequential whole-flow rewrites and reviews. Usability and route tests are proposed, not performed.
