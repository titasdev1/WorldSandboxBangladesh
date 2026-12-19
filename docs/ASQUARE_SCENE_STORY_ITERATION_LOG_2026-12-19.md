# A-Square — Fresh Scene-Story Iteration Log
**Started:** 19 December 2026  
**Scope:** a new creative track, deliberately separate from the earlier player-flow drafts and the earlier 73-pass revision log.  
**Subject:** the complete player-facing story journey, from finding/downloading the game to the first launch, opening scene, campaign, side experiences, climax, ending, post-game and next return.

This is an editorial design record, not a claim of 1,000 playtests or 1,000 separately executed web searches. Each numbered round below contains a new whole-flow script, a weakness check, a comparison with a documented game-design lesson, and a specific revision decision. Research was gathered in grouped searches and then revisited through distinct case-study lenses; no playtesting or game builds are implied.

## Research ground rules

The Game Awards' annual GOTY winner is not the same thing as "every GOTY from every publication." This fresh track uses The Game Awards winners from 2014–2026 as a consistent reference spine: Dragon Age: Inquisition (2014), The Witcher 3 (2015), Overwatch (2016), The Legend of Zelda: Breath of the Wild (2017), God of War (2018), Sekiro: Shadows Die Twice (2019), The Last of Us Part II (2020), It Takes Two (2021), Elden Ring (2022), Baldur's Gate 3 (2023), Astro Bot (2024), Clair Obscur: Expedition 33 (2025), and Grand Theft Auto VI (2026). Different awards, budgets, genres and production scales mean these are not interchangeable templates.

Additional craft references include Red Dead Redemption 2, Ghost of Tsushima, Uncharted 2 and God of War Ragnarök: Valhalla. They are used as design references where useful, not mislabelled as the annual TGA GOTY winner for their release year.

## Count 0001

**Research focus:** recent GOTY winner patterns and Rockstar's official GTA VI story premise: two leads, a failed score, a widening conspiracy and dependence on one another. This is a structural observation, not a proposal to copy its crime plot.  
**Thinking / weakness found:** the first pass has a beginning, middle and end, but its opening is generic. "A small disturbance" is not a memorable scene, and it does not yet tell the writer what the player actually does.  
**Writing — whole-flow script 1 (~100 words):**

> After installation, A-Square opens on a brief Shariatpur river-market image that establishes a real-feeling place before spectacle. The player creates or continues a local profile, then enters a playable arrival: look, move, listen, speak and notice a disturbance that gives the first mission personal stakes. The investigation opens JibonJatra's connected streets, people, transport and activities. Strikefront and Greenwake appear when their own experiences become relevant, not as a wall of buttons. Across the campaign, discoveries and relationships change what follows. A distant personal goal gradually becomes urgent. The ending resolves the consequences, then leaves the player in a changed, explorable world.

**Checking:** playable opening is present; unique hook, protagonist need, and consequence chain are not yet specific enough.  
**Compare:** GTA VI demonstrates the power of a simple relational engine beneath a large world; the useful lesson is to give the world a human story engine, not merely a map.  
**Improvement decision:** make the opening incident specific in dramatic function: the player witnesses something ordinary that does not fit, and must choose whether to intervene, investigate or walk away.

## Count 0002

**Research focus:** The Last of Us Part II, especially the writers' discussion of consequence, perspective and making the player feel the cost of the actions they perform.  
**Thinking / weakness found:** the first version says discoveries change the story, but it does not make the player responsible for any discovery or decision.  
**Writing — whole-flow script 2 (~100 words):**

> A-Square begins with Shariatpur waking around the player: river traffic, a market preparing for the day, familiar voices and one detail that feels wrong. The player can ignore it, help someone affected, or follow the clue; each path reveals the same central problem from a different human angle. A short playable prologue teaches movement, observation, conversation and safe interaction while the player becomes attached to a person and a place. The first mission ends with an answer that creates a larger question. The campaign follows the consequences, not a checklist of unrelated jobs, until the personal goal and public conflict collide.

**Checking:** stronger player responsibility and a playable choice; the scope of branching could become too expensive if every action creates a separate campaign.  
**Compare:** The Last of Us Part II uses perspective to reframe meaning, not simply to multiply endings.  
**Improvement decision:** use authored consequences and selective recontextualisation: choices alter relationships, information, access and later scenes, while the main causal spine remains buildable.

## Count 0003

**Research focus:** Hazelight / It Takes Two. Josef Fares repeatedly explains that the scene's story and its gameplay should be designed together; when characters encounter something, the player should often play that encounter.  
**Thinking / weakness found:** version 2 still risks a dialogue-heavy prologue followed by a separate tutorial. That would make the player watch the story and then learn the game in a disconnected training room.  
**Writing — whole-flow script 3 (~100 words):**

> The opening is played, not explained. The player arrives beside the river-market, learns movement by crossing a crowded jetty, learns interaction by helping a vendor, and learns observation when a familiar object appears in the wrong place. A conversation reveals a personal worry; a small emergency turns that worry into the first objective. The player follows, questions, drives or improvises through a short sequence whose mechanics belong to the situation. The prologue ends with a human consequence and a clue that cannot yet be understood. The next chapter begins from that consequence in the same world, without returning to a detached tutorial menu.

**Checking:** tutorial actions now belong to the story; ensure each mechanic is comfortable on a phone and never overload the first minutes.  
**Compare:** It Takes Two's stated method is a strong test: if the character does it in the story, ask whether the player should do it.  
**Improvement decision:** give every major scene one primary verb and one new dramatic purpose; avoid tutorial scenes that teach several unrelated systems at once.

## Count 0004

**Research focus:** Elden Ring and Hidetaka Miyazaki's discussion of openness, exploration freedom and the challenge of pacing a vast world.  
**Thinking / weakness found:** a fully authored opening can still become a linear corridor that contradicts the open-world promise.  
**Writing — whole-flow script 4 (~100 words):**

> The prologue gives the player a clear human reason to move, then releases them into a district that can be explored at their own pace. Main-story clues are readable and recoverable, but the player may discover them through conversation, a journey, a shop, a roadside event or an unexpected building. The world never hides the next essential story step behind an obscure collectible. The player follows the central investigation when ready, while optional lives and activities deepen the place. Each return to the main story changes the meaning of something previously seen, so exploration feels like understanding rather than map-clearing.

**Checking:** good balance between direction and freedom; the main objective needs a clear, low-friction way to recover after a long break.  
**Compare:** Elden Ring protects player freedom while managing tempo; A-Square needs readable story signposts without forcing a single route through every street.  
**Improvement decision:** create a diegetic lead system plus an accessible journal/map recap. Essential clues remain recoverable; optional discoveries remain optional.

## Count 0005

**Research focus:** Baldur's Gate 3 and Larian's discussion of companion arcs, origin-character reactivity and worlds responding to what the player does.  
**Thinking / weakness found:** the player is becoming the only person who matters. A large campaign needs relationships that evolve independently and make the world feel populated by people with their own motives.  
**Writing — whole-flow script 5 (~100 words):**

> The player meets a small cast through useful actions, not introductions delivered in a row. Each important character has a visible want, a private fear and a boundary the player can respect or cross. Conversations, help, neglect and mission outcomes alter trust, assistance and what each person is willing to reveal. Companions are not permanent exposition machines: they disagree, leave, return, conceal information or act without the player when the established story earns it. The central investigation grows through these relationships. By the final act, the player knows what each person stands to lose, making the decisive choice human rather than merely mechanical.

**Checking:** cast depth is stronger; too many fully branching companions could exceed production scope.  
**Compare:** Baldur's Gate 3 shows how personal arcs and world reactivity can make a place feel responsive. A-Square should borrow the principle, not promise thousands of bespoke branches.  
**Improvement decision:** define a manageable core cast with high-quality authored arcs; use bounded state changes for trust, knowledge, access and scene variants.

## Count 0006

**Research focus:** Clair Obscur: Expedition 33—its memorable high-concept rule, expedition structure, distinct world identity, and developer discussion of character performance details.  
**Thinking / weakness found:** the A-Square flow has a human hook but no clear question that can carry a long campaign.  
**Writing — whole-flow script 6 (~100 words):**

> The first mystery is small enough to touch but large enough to haunt the player: one event, one contradictory trace and one person whose account does not fit. The player initially seeks a practical answer. Every major chapter then reveals a deeper layer, changing the suspected cause, the meaning of earlier evidence or the identity of someone involved. The campaign's question evolves from "what happened here?" to "who benefits, who is being harmed, and what will it cost to intervene?" The player's personal destination remains in view, so the mystery never becomes abstract lore detached from a human need.

**Checking:** a campaign question now escalates; the actual mystery, protagonist and stakes remain intentionally unapproved, so do not invent a villain or supernatural explanation prematurely.  
**Compare:** Expedition 33's annual countdown is memorable because its rule is simple, visual and tied to human loss. A-Square also needs a clear central question, but its answer must emerge from its own Bangladesh-rooted premise.  
**Improvement decision:** write the premise before writing mission-by-mission twists; require one sentence that states the mystery and one sentence that states the emotional cost.

## Count 0007

**Research focus:** Astro Bot / Team Asobi: distinctive levels, gameplay-first ideation, prototyping and removing repeated ideas that add time without adding a new experience.  
**Thinking / weakness found:** a 40–50 mission ambition can produce repetitive work if the campaign is measured by mission count rather than distinct player memories.  
**Writing — whole-flow script 7 (~100 words):**

> The main campaign is planned as a sequence of authored chapters, each built around a different situation rather than a repeated task template. One mission may rely on conversation and observation; another on a dangerous journey, rescue, pursuit, investigation, stealth, driving or combat. The mechanic must express the scene's dramatic problem. Recurring systems may return, but the location, stakes, relationship or tactical question must change. Optional Roadline driving and Pitchbound football enrich daily life without padding the main plot. The target of roughly 40–50 missions remains a scale guide; any mission without a distinct purpose is redesigned or removed.

**Checking:** rejects filler by design; each mission still needs a consistent structure so a large campaign remains understandable and producible.  
**Compare:** Team Asobi's approach values a memorable experience over raw duration and cuts repeated ideas.  
**Improvement decision:** every mission card must state its unique player memory, core verb, dramatic turn and consequence before it is approved.

## Count 0008

**Research focus:** The Last of Us Part II's mirrored perspectives and Uncharted 2's "active cinematic experience": emotional investment in grounded allies makes large set pieces matter.  
**Thinking / weakness found:** the campaign needs a midpoint that changes understanding, not just a larger explosion or a new map region.  
**Writing — whole-flow script 8 (~100 words):**

> Early chapters make the player confident about the problem and the people involved. At the midpoint, a discovery forces the player to reinterpret a trusted account, a previous victory or the cost of their own actions. The story does not erase what happened; it reveals what was missing. A previously secondary character becomes understandable, a safe place feels different, or an earlier mission acquires a new meaning. The player then pursues the same broad goal with changed knowledge and damaged or strengthened relationships. The second half is not simply harder: it asks the player to decide what their new understanding requires.

**Checking:** a meaningful reversal is present; it must be foreshadowed fairly and supported by earlier playable evidence.  
**Compare:** The Last of Us Part II uses perspective to build empathy and reframe; Uncharted 2 ties cinematic spectacle to emotional investment in allies.  
**Improvement decision:** plant at least three fair clues before the midpoint; make the reveal change the next action, not merely add an explanatory cutscene.

## Count 0009

**Research focus:** Red Dead Redemption 2 and Ghost of Tsushima as world-craft references: systemic life can merge with authored events, and environmental motion/guidance can support navigation without constant intrusive UI.  
**Thinking / weakness found:** the story still happens mainly in mission markers. The player needs to feel the place continuing to exist between missions.  
**Writing — whole-flow script 9 (~100 words):**

> Between major missions, Shariatpur and later districts continue their ordinary rhythms: people work, travel, trade, rest, react to weather and remember visible local events. A mission may change a road, a shop's routine, a character's availability or the mood of a neighbourhood. The player can notice these changes without being forced to complete every side activity. Environmental clues—sound, light, crowds, river movement, signage and familiar faces—help the player orient themselves. The world supports the story even when nobody is speaking. Main missions remain authored and reliable; systemic events add life, not random contradictions.

**Checking:** better continuity between story and sandbox; systemic reactions must be bounded, legible and technically achievable on Android.  
**Compare:** RDR2's developers describe the power of systemic and scripted content working together; Ghost of Tsushima shows how world motion can become guidance.  
**Improvement decision:** author a small number of high-impact district states first; do not promise a simulation where every NPC remembers everything.

## Count 0010

**Research focus:** the distinct identities of GOTY genres—Overwatch's multiplayer-first identity, It Takes Two's co-op premise, and the importance of designing each mode around its own player motivation.  
**Thinking / weakness found:** the three A-Square families could feel like unrelated products competing for the same title screen. Over-connecting them would be equally confusing.  
**Writing — whole-flow script 10 (~100 words):**

> JibonJatra carries the main life-and-story journey: campaign, open streets, transport, Roadline and Pitchbound. Strikefront is a separate combat experience with training, solo survival and match-based play; its results return to its own combat hub, not the story's dramatic scenes. Greenwake is a separate authored adventure about exploration, traversal and companion relationships, with its own chapter rhythm. The families share A-Square's world identity and production language, but each has a clear beginning, rules and payoff. Optional cross-references reward attentive players; none of the three requires confusing mode-switches to understand its own story.

**Checking:** clear product architecture; do not promise a single plot where modes are not yet canonically connected.  
**Compare:** Overwatch and It Takes Two show that a game's dominant play pattern should be clear; a mode should not imitate another mode's pacing.  
**Improvement decision:** define each family’s narrative contract and progression separately, then approve only deliberate, understandable cross-links.

## Count 0011

**Research focus:** God of War Ragnarök: Valhalla's developer account of fitting story delivery to a repeatable gameplay format; narrative beats must not destroy the mode's expected cadence.  
**Thinking / weakness found:** the ending is mentioned, but the flow does not yet show how the player earns it or how the experience settles after the climax.  
**Writing — whole-flow script 11 (~100 words):**

> The final act brings the investigation, the protagonist's personal destination and the cast's separate choices into one crisis. Earlier decisions determine who trusts the player, what help is available and which costs cannot be avoided. The climax is an interactive sequence with clear objectives, changing pressure and a decisive human choice—not a long film that plays instead of the game. The resolution answers the central question and shows what happened to the people and places affected. A quieter epilogue gives the player room to understand the cost. Post-game exploration begins after the story has earned its ending, not as a substitute for one.

**Checking:** resolution has emotional and systemic payoff; the central choice must arise from established values and prior actions.  
**Compare:** Valhalla demonstrates that story delivery must respect the format's rhythm; A-Square's climax can be cinematic without removing player participation.  
**Improvement decision:** build the ending backwards from the central emotional question and trace every major payoff to an earlier scene.

## Count 0012

**Research focus:** revisit the complete 2014–2026 TGA winner set, plus Rockstar's official GTA VI premise and the craft references above. Final review lens: onboarding, continuity, agency, pace, playable storytelling and honest return-to-game behaviour.  
**Thinking / weakness found:** the previous version still omits the downloader's trust: real content size, optional packs, save recovery and what happens if a session is interrupted. A technically false loading experience would damage the story before it begins.  
**Writing — whole-flow script 12 (~100 words):**

> The player downloads a clearly described base game, with optional world and mode packs shown honestly. On first launch, A-Square establishes Shariatpur through a short film, then moves into a playable prologue where daily life, a personal relationship and one troubling event become the first story. The player follows leads freely through JibonJatra; authored missions change people, places and the meaning of earlier clues. Strikefront and Greenwake offer distinct, self-contained experiences. The main campaign builds toward a personal destination and a costly final decision. The ending resolves the human conflict, leaves a changed world to explore and saves a safe return point for next time.

**Checking:** the whole user journey now includes download honesty, the first playable scene, mode boundaries, narrative payoff and re-entry. The underlying plot is still not locked; this is a scene-story architecture, not a completed screenplay.  
**Compare:** Astro Bot's quality-over-quantity approach, Elden Ring's freedom/pacing, Larian's relationship reactivity, Naughty Dog's consequence-led perspective and Rockstar's human-scale premise all support the same discipline: every feature must serve a specific player experience.  
**Improvement decision:** use this as the current reconstructed architecture; next creative layer is the actual premise, protagonist, central mystery, core cast and the reason the distant personal destination matters.

---

# Reconstructed workflow after counts 0001–0012

## The current story promise

A-Square begins with a place the player can believe in, gives them a person and a problem to care about, then lets them investigate a widening conflict through an evolving Bangladesh-rooted world. Its different game families have their own identities. The campaign's emotional destination is personal, while its consequences reach beyond one individual. The player should remember specific people, journeys and decisions—not a long list of completed markers.

## Player journey: download to return

1. **Discovery and download.** Store page/trailer communicates the actual game, platform requirements and content packs. The base install contains the boot flow, profile/save support, opening cinematic, playable prologue and the minimum required starting area. Larger district, Greenwake and Strikefront content is described as optional or separately downloadable where architecture permits. No fake file sizes, fake completion percentages or misleading "ready" labels.

2. **First boot.** Verify files, create a local/guest save path, restore a valid existing profile when available, and present language, subtitles, accessibility and control settings. Account linking is optional unless a real service makes it essential. Returning players should not be forced through the first-run ceremony again.

3. **Identity and opening film.** Use the existing cinematic direction as the opening identity sequence: Shariatpur river-market establish, the operative/hero reveal, tactile insert, A-Square title, then login/profile. The cinematic is a promise of the world, not an exposition dump. The loading sequence reports real tasks and actual content states, not invented progress.

4. **Playable prologue.** The first minutes should be a compact dramatic short: arrive in a recognisable everyday place; learn one control through a natural action; meet one person whose concern matters; notice an inconsistency; make a small decision; follow it into a complication; finish with a clue and a consequence. The player should be doing something within seconds, not watching a long movie before touching the game.

5. **First safe return point.** The prologue ends at a believable home/base/contact location in JibonJatra. It teaches how to continue the story, inspect leads, save, travel and access activities. It should not dump every feature on the screen at once.

6. **JibonJatra campaign and open life.** The player moves naturally between authored missions and open-world life. Shops, conversations, roads, river routes, interiors, local transport, Roadline and Pitchbound can create stories, but only the main campaign advances the central dramatic spine. After a story mission, the player stays in the world or reaches a story-appropriate safe place; there is no forced trip to the global lobby after every mission.

7. **Campaign architecture.** Treat 40–50 main missions as a planning range, not a quota. Organise the story into a prologue, several escalating acts, a midpoint reframe, a convergence act, a final crisis and an epilogue. Each mission must change at least one of: what the player knows, what a character believes, who trusts whom, where the player can go, what the world is like, or what the next objective means.

8. **Strikefront.** Training introduces controls in a safe, repeatable environment. Solo survival, squad and competitive matches have short, readable loops: briefing/rules → deployment → combat objective → result → rewards/progression → combat hub. Do not inject long campaign cutscenes into match cadence. Do not imply real matchmaking, population or rewards when unavailable.

9. **Greenwake.** A separate adventure campaign uses environmental exploration, traversal, puzzle/problem solving, companion interaction and authored chapter payoffs. It can echo A-Square's themes or reveal optional context, but must remain understandable without forcing the player to complete JibonJatra or Strikefront first.

10. **Campaign climax.** The final crisis is caused by the story's accumulated people, decisions and discoveries. The player's action—not a passive cinematic—resolves the central dramatic question. The scene pays off the central relationship and the player's personal destination, then shows consequences in specific places and character lives.

11. **Epilogue and post-game.** A quiet playable or lightly interactive epilogue gives emotional closure. Post-game keeps appropriate activities available, labels unresolved optional content clearly and does not pretend that the main story is still pending when it has ended.

12. **Save, exit and return.** Save at safe checkpoints and after major consequences. On relaunch, restore the correct mode and checkpoint, summarise only the essential next lead, and never replay the entire intro unless the player chooses it. Download interruptions and crashes recover without corrupting progress or silently resetting content.

## Reusable mission / scene construction template

Every story mission is designed in this order:

1. **Dramatic purpose:** what changes in the larger story if this mission exists?
2. **Player's immediate want:** what does the player think they are here to do?
3. **Human stake:** who is affected, and why should the player care before combat begins?
4. **Location identity:** what could only happen in this particular Bangladeshi place, building, road, river edge or landscape?
5. **Opening image / sound:** one memorable visual or audio idea, followed quickly by control.
6. **Playable verb:** observe, ask, follow, travel, hide, rescue, negotiate, drive, investigate, fight, protect or decide.
7. **Escalation:** what makes the initial plan fail or become more costly?
8. **Discovery / reversal:** what new fact changes the player's understanding?
9. **Signature set piece:** a distinctive playable sequence that belongs to this story, not generic spectacle.
10. **Decision and consequence:** what does the player choose or do, and what changes afterwards?
11. **Emotional release:** a human reaction, quiet beat or environmental aftermath.
12. **Next lead:** a motivated transition to the next scene, not an arbitrary mission marker.

### Mission approval test

A mission is not approved merely because it has a title, location, enemy count or cutscene. It must pass all of these:
- Can its dramatic purpose be stated in one sentence?
- Does the player perform the central event rather than only watch it?
- Is there one distinct, memorable scene?
- Does the mission change knowledge, relationships, access, stakes or the world?
- Is the gameplay mechanic suited to the situation?
- Is the location more than interchangeable scenery?
- Does the mission avoid repeating a previous mission's central experience?
- Can a player understand the objective on a phone screen and resume after interruption?
- Are its cinematics, voice, music, animation, models and effects achievable without claiming placeholder output is final quality?
- Does its ending create a meaningful next question?

## What is deliberately not invented yet

The new track does **not** silently decide the protagonist's name/history, the exact identity of the person they are trying to reach, the central mystery's answer, the antagonist, the supporting cast, or the final moral decision. Those are story facts, not decorative details; they need to be created together as a coherent premise before mission scripts are locked.

## Primary research references

### The Game Awards winner record
- [The Game Awards 2026 GOTY page](https://thegameawards.com/winners/game-of-the-year) — Grand Theft Auto VI is marked winner.
- [The Game Awards 2025 archive](https://thegameawards.com/rewind/year-2025) — Clair Obscur: Expedition 33.
- [The Game Awards 2024 archive](https://thegameawards.com/rewind/year-2024) — Astro Bot.
- [The Game Awards 2023 archive](https://thegameawards.com/rewind/year-2023) — Baldur's Gate 3.
- [The Game Awards 2022 archive](https://thegameawards.com/rewind/year-2022) — Elden Ring.
- [The Game Awards 2021 archive](https://thegameawards.com/rewind/year-2021) — It Takes Two.
- [The Game Awards 2020 archive](https://thegameawards.com/rewind/year-2020) — The Last of Us Part II.
- [The Game Awards 2019 archive](https://thegameawards.com/rewind/year-2019) — Sekiro: Shadows Die Twice.
- [The Game Awards 2018 archive](https://thegameawards.com/rewind/year-2018) — God of War.
- [The Game Awards 2017 winner record](https://www.nintendo.com/en-gb/News/2017/November/The-Legend-of-Zelda-Breath-of-the-Wild-wins-prestigious-Game-of-the-Year-awards-1306406.html) — Breath of the Wild.
- [The Game Awards 2016 winner record](https://gameinformer.com/b/news/archive/2016/12/01/the-game-awards-2016-winners-news-and-reveals) — Overwatch.
- [The Game Awards 2015 winner record](https://www.cdprojekt.com/en/media/news/the-witcher-3-wild-hunt-triumphs-at-the-game-awards/) — The Witcher 3: Wild Hunt.
- [The Game Awards 2014 winner record](https://gameinformer.com/b/news/archive/2014/12/05/here-are-the-winners-of-the-game-awards-2014) — Dragon Age: Inquisition.

### Developer craft / design references
- [Rockstar Games — GTA VI character and world overview](https://www.rockstargames.com/VI/only-in-leonida/jason)
- [GDC — Creating the Active Cinematic Experience of Uncharted 2](https://www.gdcvault.com/play/1012348/Creating-the-Active-Cinematic-Experience)
- [Naughty Dog writers on The Last of Us Part II](https://gamesbeat.com/naughty-dogs-narrative-lead-explains-the-story-of-the-last-of-us-part-ii/)
- [PlayStation Blog — Neil Druckmann on The Last of Us Part II](https://blog.playstation.com/2019/10/09/neil-druckmann-discusses-new-the-last-of-us-part-ii-details/)
- [Unreal Engine — It Takes Two marries story and gameplay](https://www.unrealengine.com/developer-interviews/it-takes-two-lovingly-marries-story-and-gameplay-together)
- [PlayStation Blog — Hidetaka Miyazaki on Elden Ring](https://blog.playstation.com/2022/01/28/an-interview-with-fromsoftwares-hidetaka-miyazki/)
- [Larian / Swen Vincke on companion stories and reactivity](https://int-magazine.com/interview/swen-vincke-of-baldurs-gate-3/)
- [Unreal Engine — Inside the development journey of Expedition 33](https://www.unrealengine.com/developer-interviews/inside-the-development-journey-of-clair-obscur-expedition-33)
- [PlayStation Blog — Team Asobi's Astro Bot design process](https://blog.playstation.com/?p=395705)
- [PlayStation Blog — Ghost of Tsushima's environmental VFX and wind system](https://blog.playstation.com/2021/01/12/how-stunning-visual-effects-bring-ghost-of-tsushima-to-life/)
- [Rockstar development interview excerpt on Red Dead Redemption 2's sense of life](https://rockstarintel.com/exclusive-red-dead-redemption-2-plot-details-revealed-2/)
- [Santa Monica Studio — integrating story into God of War Ragnarök: Valhalla](https://sms.playstation.com/stories/valhalla-reinvented-designing-a-roguelite-in-god-of-war-ragnarok)

**Status:** 12 distinct, sequential whole-flow revisions have been written and reconstructed into the workflow above. This is an active creative draft, not a locked story, shipped feature, completed script or playtested result.
