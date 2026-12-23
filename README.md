# World Sandbox: Bangladesh

Godot 4.4.1 Android open-world action/adventure paired with a separate real-world Greater Dhaka / Dhaka Division 3D map pipeline. The procedural Bangladesh-inspired city is a development fallback, not the final map goal.

The canonical project is this repository. It has two linked deliverables: (1) the actual integrated playable Android game, and (2) a standalone, explorable real-world Greater Dhaka / full Dhaka Division 3D map, starting Shariatpur-first and continuing through the entire division. Map generation remains a separate artifact pipeline, not a second game or APK workflow.

Read **PRODUCTION_MASTER_DIRECTIVE.md** and **MAP_PIPELINE.md** before substantial work. Real OSM geometry is not photorealistic imagery; use verified licensed imagery where available, preserve Bangla place identity, keep each building distinct, and never label a generated or inferred exterior as a 100% real-world replica.

## Current story-engine investigation and 40 Missions-mode missions (2026-12-20)

### Backward red-team review — current direction superseded for story decisions

**Do not treat the current Last Signal premise or the previous mission drafts as approved canon.** The backward review found that the route/infrastructure plot becomes repetitive and that the late Maya/Nira thread introduces a second emotional destination. The foundation is being rebuilt before more mission scripts are added.

- [Backward Red-Team Review Counts 0621–0630](docs/ASQUARE_BACKWARD_RED_TEAM_COUNTS_0621_0630_2026-12-21.md): ten sequential whole-story rewrites that critique the original premise, opening, protagonist flaw, central-girl continuity, antagonist, mission variety, middle/late-act drift and player choices.
- [Backward Story Architecture Audit and Rebuild Brief Draft 41](docs/ASQUARE_BACKWARD_STORY_ARCHITECTURE_AUDIT_AND_REBUILD_BRIEF_DRAFT_41_2026-12-21.md): identifies what to retain, suspend or rebuild and defines the next story-development gates.
- [Story Engine Competition and Rewrite Counts 0631–0640](docs/ASQUARE_STORY_ENGINE_COMPETITION_COUNTS_0631_0640_2026-12-21.md): develops and compares relationship-first, borrowed-voice, last-performance and place-centred story engines before locking a new premise.
- [Story Engine Competition Counts 0641–0650](docs/ASQUARE_STORY_ENGINE_COMPETITION_COUNTS_0641_0650_2026-12-21.md): stress-tests three alternative central-story engines and rejects premature selection.
- [Story Engine Combination Counts 0651–0660](docs/ASQUARE_STORY_ENGINE_COMBINATION_COUNTS_0651_0660_2026-12-21.md): tests a public performance, river-journey and screening engine; incorporates film screenplay-craft research without selecting a final premise.
- [Story Engine Event-Engine Counts 0661–0670](docs/ASQUARE_STORY_ENGINE_EVENT_ENGINE_COUNTS_0661_0670_2026-12-21.md): turns the three-person betrayal into concrete performance, broadcast, screening and life-changing-opportunity event candidates.
- [Travelling Performance Engine Counts 0681–0690](docs/ASQUARE_TRAVELLING_PERFORMANCE_ENGINE_COUNTS_0681_0690_2026-12-21.md): tests the mobile river-vessel premise, girl's independent objective, three-person past betrayal, opponent's sale plan and forty-mission gameplay viability.
- [Vessel Engine Causality Counts 0691–0700](docs/ASQUARE_VESSEL_ENGINE_CAUSALITY_COUNTS_0691_0700_2026-12-21.md): defines the vessel's role, the protagonist's concrete past decision, the girl's objective and the opponent's sale plan, then tests whether this can sustain forty varied missions.
- [Vessel Engine External Conflict Counts 0711–0720](docs/ASQUARE_VESSEL_ENGINE_EXTERNAL_CONFLICT_COUNTS_0711_0720_2026-12-21.md): tests a dismantling deadline, competing operator takeover and copied-design public demonstration as possible action lines; none is canon.
- [Alternative Action Engine Counts 0721–0730](docs/ASQUARE_ALTERNATIVE_ACTION_ENGINE_COUNTS_0721_0730_2026-12-21.md): stress-tests a field challenge, apprenticeship, expedition and rival-crew line; rejects those that repeat JibonJatra or the old route-investigation loop.
- [Central Girl Independent Goal Counts 0731–0740](docs/ASQUARE_CENTRAL_GIRL_INDEPENDENT_GOAL_COUNTS_0731_0740_2026-12-21.md): tests independent objectives, boundaries, flaws and choices that can conflict with the protagonist's desire to restore the past.
- [External Event and Gameplay Pillar Counts 0741–0750](docs/ASQUARE_EXTERNAL_EVENT_AND_GAMEPLAY_PILLARS_COUNTS_0741_0750_2026-12-21.md): tests a public demonstration, the maker's consent, the third friend's livelihood concerns and mission gameplay pillars; still rejects the premise as too narrow for forty missions.
- [Girl Already on the Journey Counts 0751–0760](docs/ASQUARE_GIRL_ALREADY_ON_THE_JOURNEY_COUNTS_0751_0760_2026-12-21.md): tests a journey the girl began independently, player choice to join or let her continue, and whether the object-return objective can support a full campaign.
- [Living-Person Objective and Journey Counts 0761–0770](docs/ASQUARE_LIVING_PERSON_GOAL_AND_JOURNEY_COUNTS_0761_0770_2026-12-21.md): tests the girl's independent journey to meet a living collaborator, the protagonist's separate present goal and whether this can sustain the forty-mission campaign.
- [Reaching the Girl Story Engine Counts 0771–0780](docs/ASQUARE_REACHING_THE_GIRL_STORY_ENGINE_COUNTS_0771_0780_2026-12-21.md): tests the central forty as two parallel journeys and an ethically earned reunion rather than a rescue/chase plot.
- [Shared-Event Story Engine Tests 0781–0790](docs/ASQUARE_SHARED_EVENT_ENGINE_TESTS_COUNTS_0781_0790_2026-12-21.md): compares launch, city gathering, competition, departure and handover as central campaign events; none is approved.
- [Protagonist Role and Player-Verb Counts 0791–0800](docs/ASQUARE_PROTAGONIST_ROLE_AND_VERB_COUNTS_0791_0800_2026-12-21.md): compares field mechanic, recovery driver, stunt/test operator, documentary producer, guide and a limited field-improviser role.
- [Field-Improviser Five-Mission Test Counts 0801–0810](docs/ASQUARE_FIELD_IMPROVISER_FIVE_MISSION_TEST_COUNTS_0801_0810_2026-12-21.md): tests whether a limited improvisation skill can sustain five distinct central missions; it currently fails as the core 40-mission engine.
- [Identity, Authorship and Public-Image Conflict Counts 0811–0820](docs/ASQUARE_IDENTITY_AUTHorship_CONFLICT_COUNTS_0811_0820_2026-12-21.md): tests the girl's withdrawal of public identity, the programme's livelihood dependence and the protagonist's signed credit lie; judged too narrow for the central forty.
- [Dual-Protagonist Structure Tests 0821–0830](docs/ASQUARE_DUAL_PROTAGONIST_STRUCTURE_COUNTS_0821_0830_2026-12-21.md): tests parallel playable journeys, character-specific roles, cross-character consequences and whether switching is necessary; dual leads remain unapproved.
- [Dual-Journey External Action Engine Counts 0831–0840](docs/ASQUARE_DUAL_JOURNEY_EXTERNAL_ACTION_ENGINE_COUNTS_0831_0840_2026-12-21.md): tests a hired-to-find-her opening, nonviolent heist, rival crew, nonviolent escape and a girl-led independent project.
- [Girl's Independent Project and Living-Hub Counts 0841–0850](docs/ASQUARE_GIRL_PROJECT_AND_LIVING_HUB_COUNTS_0841_0850_2026-12-21.md): tests mobile workshop, community-response crew and creative collective concepts; retains a living workshop as a supporting hub, not the central 40-mission plot.
- [Nonviolent Caper Action-Engine Counts 0851–0860](docs/ASQUARE_NONVIOLENT_CAPER_ACTION_ENGINE_COUNTS_0851_0860_2026-12-21.md): tests multi-role, nonviolent heist/escape approaches; retains a caper as a possible act-level set piece, not the forty-mission engine.
- [Whole-Story Engine and End-to-End Rebuild Counts 0861–0870](docs/ASQUARE_WHOLE_STORY_ENGINE_AND_END_TO_END_REBUILD_COUNTS_0861_0870_2026-12-21.md): tests a larger story engine around an unauthorized voice announcement, the protagonist's past approval, the girl's independent crew and a consequential public handover. The Borrowed Voice is provisional, not canon.
- [Borrowed Voice Story-Engine Stress Test Counts 0871–0880](docs/ASQUARE_BORROWED_VOICE_STORY_ENGINE_STRESS_TEST_COUNTS_0871_0880_2026-12-21.md): tests the voice mechanism, travelling stage, girl's independent collective, original maker's agency, nonviolent caper, midpoint reveal and playable final transmission. The premise remains provisional.
- [Alternative Central Story-Engine Competition Counts 0881–0890](docs/ASQUARE_ALTERNATIVE_CENTRAL_STORY_ENGINE_COMPETITION_COUNTS_0881_0890_2026-12-21.md): compares Borrowed Voice with The Last Return, The Maker's Own Journey, The Split Performance and the Programme's Final Operation; no premise is locked.
- [External Action-Line and Set-Piece Stress Test Counts 0891–0900](docs/ASQUARE_EXTERNAL_ACTION_LINE_AND_SET_PIECE_STRESS_TEST_COUNTS_0891_0900_2026-12-21.md): tests moving handover, rival crew, live demonstration, final relay and two-team action lines; no premise is locked.
- The older Story Engine Draft 05, Split Signal Truth Timeline Draft 06, Mission 01 Draft 07, Mission 15 Draft 21 and selected late mission treatments now carry a warning that they are provisional experiments pending this rebuild.

**Sequential count status: 0900 / 1000.** Verified saved Cycle B count documents currently reach 0900. Count 0901 is next; no 1,000-pass completion claim is being made.


- [Story Engine and the 40 Missions-mode Missions — Candidate Draft 05](docs/ASQUARE_STORY_ENGINE_AND_40_MISSIONS_CANDIDATE_DRAFT_05_2026-12-20.md): tests a sound-led mystery as the central story engine, preserves the girl as an independent character, defines the downloader-to-ending journey, and gives all 40 Missions-mode missions distinct provisional identities. The “Last Signal” concept is still a candidate, not locked canon.
- [Cycle B review counts 0191–0200](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0191_0200_2026-12-20.md): ten sequential whole-flow rewrites that challenge the route/atlas-heavy premise and introduce the signal-led candidate.
- [Cycle B review counts 0201–0210](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0201_0210_2026-12-20.md): ten sequential whole-flow rewrites that stress-test the opening, protagonist responsibility, the girl's independent objective, opposing forces, quiet beats and 40-mission variety.
- Research references include official GOTY records for 2023, 2024 and 2026, 2025 awards coverage, and recent developer interviews on GTA VI, CD Projekt RED quest design, Expedition 33, Astro Bot, It Takes Two and Naughty Dog's active-cinematic approach.
- [Cycle B review counts 0211–0220](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0211_0220_2026-12-20.md): compares three versions of the original incident and develops the provisional “Split Signal” causal event.

- [Cycle B review counts 0221–0230](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0221_0230_2026-12-20.md): specifies the fictional ferry-landing instruction, the guide's intervention, the girl's objective, the protagonist's culpability and the opening/title-beat refinement.
- [Cycle B review counts 0231–0240](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0231_0240_2026-12-20.md): builds the exact event chain, evidence provenance, relationship history, opposition motives and bounded branching.
- [Split Signal Event Truth Timeline and Character Knowledge — Draft 06](docs/ASQUARE_SPLIT_SIGNAL_EVENT_TRUTH_TIMELINE_AND_CHARACTER_KNOWLEDGE_DRAFT_06_2026-12-20.md): records the candidate old-event chronology, evidence ledger, who-knows-what matrix, opening beats, eight 5-mission movements and unresolved decisions.

- [Cycle B review counts 0241–0250](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0241_0250_2026-12-20.md): revises the first-act sequence, opening title motif and separation of the prologue from Missions 01–05.
- [Cycle B review counts 0251–0260](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0251_0260_2026-12-20.md): moves the opening to the present day and develops “The Archive Room” as Mission 01.
- [Mission 01 — The First Copy, Full Scene Treatment Draft 07](docs/ASQUARE_MISSION_01_THE_FIRST_COPY_FULL_SCENE_TREATMENT_DRAFT_07_2026-12-20.md): opening handoff, nine scene beats, dialogue intent, player approaches, camera/sound, evidence handling, consequences, recovery and acceptance tests.

- [Cycle B review counts 0261–0270](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0261_0270_2026-12-20.md): develops Mission 02's distinct relay-chain field audit, spatial audio, crowd rerouting and compact boat sequence.
- [Mission 02 — The Relay Chain, Full Scene Treatment Draft 08](docs/ASQUARE_MISSION_02_THE_RELAY_CHAIN_FULL_SCENE_TREATMENT_DRAFT_08_2026-12-20.md): nine scene beats, relay traversal, acoustic gameplay, technician character progression, privacy choice, river set piece and acceptance tests.

- [Cycle B review counts 0271–0280](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0271_0280_2026-12-20.md): develops Mission 03 as a market-based social investigation of how ordinary repetition made a shortened announcement appear authoritative.

- [Mission 03 — The Market Echo, Full Scene Treatment Draft 09](docs/ASQUARE_MISSION_03_THE_MARKET_ECHO_FULL_SCENE_TREATMENT_DRAFT_09_2026-12-20.md): ten scene beats, shopkeeper/courier character packets, social message-tracing, recording consent, market route options, evidence provenance and acceptance tests.

- [Cycle B review counts 0281–0290](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0281_0290_2026-12-20.md): develops Mission 04's dual human/economic consequence without forcing a hero/villain verdict.
- [Mission 04 — The Cost of Waiting, Full Scene Treatment Draft 10](docs/ASQUARE_MISSION_04_THE_COST_OF_WAITING_FULL_SCENE_TREATMENT_DRAFT_10_2026-12-20.md): depot loading sequence, worker and guide accounts, evidence board, consent boundaries and acceptance tests.
- [Cycle B review counts 0291–0300](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0291_0300_2026-12-20.md): develops Mission 05 as a near-meeting and ends the first five-mission movement with a changed protagonist goal.
- [Mission 05 — The Gantry Request, Full Scene Treatment Draft 11](docs/ASQUARE_MISSION_05_THE_GANTRY_REQUEST_FULL_SCENE_TREATMENT_DRAFT_11_2026-12-20.md): the girl's independent archive request, bounded player contact choices, gantry scene, report sign-off lead and relationship-state design.

- [Cycle B review counts 0301–0310](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0301_0310_2026-12-20.md): opens the second movement with the report reviewer and the new network's live trial.
- [Cycle B review counts 0311–0320](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0311_0320_2026-12-20.md): tightens reviewer accountability and creates the public verification-trial arc.
- [Cycle B review counts 0321–0330](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0321_0330_2026-12-20.md): turns Mission 06 into an operations-floor review packet investigation with a physical migration handoff.
- [Mission 06 — The Review Window, Full Scene Treatment Draft 12](docs/ASQUARE_MISSION_06_THE_REVIEW_WINDOW_FULL_SCENE_TREATMENT_DRAFT_12_2026-12-20.md): reviewer character arc, missing cross-reference, supplemental audit, sealed packet transfer and acceptance tests.
- [Cycle B review counts 0331–0340](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0331_0340_2026-12-20.md): builds the new system's positive case before testing its approved-source limitation.
- [Mission 07 — A Better Signal, Full Scene Treatment Draft 13](docs/ASQUARE_MISSION_07_A_BETTER_SIGNAL_FULL_SCENE_TREATMENT_DRAFT_13_2026-12-20.md): live transport trial, verified instructions, scoped local-route exception, character motives and recovery tests.
- [Cycle B review counts 0341–0350](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0341_0350_2026-12-20.md): red-teams five Mission 08 concepts and selects the live-broadcast set piece.
- [Mission 08 — The Live Cut, Full Scene Treatment Draft 14](docs/ASQUARE_MISSION_08_THE_LIVE_CUT_FULL_SCENE_TREATMENT_DRAFT_14_2026-12-20.md): live broadcast source control, rooftop relay restoration, public wording choices and privacy protection.

- [Cycle B review counts 0351–0360](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0351_0360_2026-12-20.md): compares Mission 09 concepts and selects a working passenger-ferry journey with an operational witness.
- [Mission 09 — The Second Horn, Full Scene Treatment Draft 15](docs/ASQUARE_MISSION_09_THE_SECOND_HORN_FULL_SCENE_TREATMENT_DRAFT_15_2026-12-20.md): multi-phase ferry set piece, landing hold, witness admission, source-scope limits and maritime safety review needs.
- [Cycle B review counts 0361–0370](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0361_0370_2026-12-20.md): designs the second movement's multi-location public rollout and its partial-launch decision.
- [Mission 10 — The Public Handoff, Full Scene Treatment Draft 16](docs/ASQUARE_MISSION_10_THE_PUBLIC_HANDOFF_FULL_SCENE_TREATMENT_DRAFT_16_2026-12-20.md): bus/market/ferry handoff, safe manual fallback, girl's scoped public correction and persistent world-state requirements.

- [Cycle B review counts 0371–0380](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0371_0380_2026-12-20.md): stress-tests the third movement and selects a supervised maintenance-yard traversal with physical evidence.
- [Mission 11 — Before the Yard Closes, Full Scene Treatment Draft 17](docs/ASQUARE_MISSION_11_BEFORE_THE_YARD_CLOSES_FULL_SCENE_TREATMENT_DRAFT_17_2026-12-20.md): old landing clearance, safe inspection of a non-structural plate, route-board preservation and the redevelopment manager/mechanic character arcs.

- [Cycle B review counts 0381–0390](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0381_0390_2026-12-20.md): develops Mission 12 as a final bus route with a veteran driver, passenger transfer choice and local-stop memory.
- [Mission 12 — The Last Route, Full Scene Treatment Draft 18](docs/ASQUARE_MISSION_12_THE_LAST_ROUTE_FULL_SCENE_TREATMENT_DRAFT_18_2026-12-20.md): full bus-run sequence, passenger/dispatch gameplay, driver character arc and local-name reveal.
- [Cycle B review counts 0391–0400](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0391_0400_2026-12-20.md): compares neighbourhood-event concepts and selects the rooftop-to-courtyard outdoor screening set piece.
- [Mission 13 — The Courtyard Screen, Full Scene Treatment Draft 19](docs/ASQUARE_MISSION_13_THE_COURTYARD_SCREEN_FULL_SCENE_TREATMENT_DRAFT_19_2026-12-20.md): community film night, rain-triggered equipment transfer, creator permissions, projection choreography and the girl's independent creative identity.

- [Cycle B review counts 0401–0410](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0401_0410_2026-12-20.md): red-teams Mission 14 and develops a short-sided football match as a character-led gameplay chapter.
- [Mission 14 — The Last Whistle, Full Scene Treatment Draft 20](docs/ASQUARE_MISSION_14_THE_LAST_WHISTLE_FULL_SCENE_TREATMENT_DRAFT_20_2026-12-20.md): girl-led team tactics, accessible match loop, player-as-substitute, honest post-match confrontation and bounded relationship states.

- [Cycle B review counts 0411–0420](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0411_0420_2026-12-20.md): develops the far-landing/source-marker turning point and red-teams its audio/visual accessibility and continuity.
- [Mission 15 — The Far Landing, Full Scene Treatment Draft 21](docs/ASQUARE_MISSION_15_THE_FAR_LANDING_FULL_SCENE_TREATMENT_DRAFT_21_2026-12-20.md): controlled night signal reconstruction, nearby-vs-far horn distinction, raised-marker condition, protagonist's exact admission and persistent source-aware gameplay rule.

- [Cycle B review counts 0421–0430](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0421_0430_2026-12-20.md): develops Missions 16–20 around the former runner, their informal local network and a new team-coordination gameplay arc.

- [Mission 15 — The Far Landing, Full Scene Treatment Draft 21](docs/ASQUARE_MISSION_15_THE_FAR_LANDING_FULL_SCENE_TREATMENT_DRAFT_21_2026-12-20.md): midpoint signal-source reconstruction and protagonist admission.
- [Mission 16 — The Runner's Route, Full Scene Treatment Draft 22](docs/ASQUARE_MISSION_16_THE_RUNNERS_ROUTE_FULL_SCENE_TREATMENT_DRAFT_22_2026-12-20.md): night three-wheeler journey, former runner confrontation, radio confirmation memory and informal network introduction.

- [Cycle B review counts 0431–0440](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0431_0440_2026-12-20.md): designs Mission 17's three-station neighbourhood coordination loop during a planned power transition.
- [Mission 17 — Three Hands, One Message, Full Scene Treatment Draft 23](docs/ASQUARE_MISSION_17_THREE_HANDS_ONE_MESSAGE_FULL_SCENE_TREATMENT_DRAFT_23_2026-12-20.md): shop/courtyard/transport steward roles, source-time-scope-expiry status card, safe fallback and runner pilot agreement.

- [Cycle B review counts 0441–0450](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0441_0450_2026-12-20.md): develops Mission 18 around a once-true update becoming stale after physical conditions changed.
- [Mission 18 — The Message That Changed, Full Scene Treatment Draft 24](docs/ASQUARE_MISSION_18_THE_MESSAGE_THAT_CHANGED_FULL_SCENE_TREATMENT_DRAFT_24_2026-12-20.md): active-market navigation, safe group transfer, expiry correction and proportionate volunteer retraining.
- [Cycle B review counts 0451–0460](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0451_0460_2026-12-20.md): red-teams Mission 19 and designs a consent-aware public-copy recall and reprint.
- [Mission 19 — Take My Name Off It, Full Scene Treatment Draft 25](docs/ASQUARE_MISSION_19_TAKE_MY_NAME_OFF_IT_FULL_SCENE_TREATMENT_DRAFT_25_2026-12-20.md): volunteer-controlled attribution scope, public/private record separation, physical print-batch handoff and three-site correction.

- [Cycle B review counts 0461–0470](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0461_0470_2026-12-20.md): designs Mission 20 as a public riverfront pilot and the end of the Missions 16–20 movement.
- [Mission 20 — The Open Circuit, Full Scene Treatment Draft 26](docs/ASQUARE_MISSION_20_THE_OPEN_CIRCUIT_FULL_SCENE_TREATMENT_DRAFT_26_2026-12-20.md): three-zone public event, distributed verification set piece, bounded protagonist role, consent-aware pilot and persistent world-state consequences.

- [Mission 20 — The Open Circuit, Full Scene Treatment Draft 26](docs/ASQUARE_MISSION_20_THE_OPEN_CIRCUIT_FULL_SCENE_TREATMENT_DRAFT_26_2026-12-20.md): public riverfront pilot climax for Missions 16–20.
- [Missions 01–20 Continuity and Gameplay Variety Audit Draft 27](docs/ASQUARE_MISSIONS_01_20_CONTINUITY_AND_GAMEPLAY_VARIETY_AUDIT_DRAFT_27_2026-12-20.md): cross-review of twenty scene treatments, repeated mission patterns, character knowledge boundaries, signal-protocol continuity repairs and production gates.

- [Cycle B review counts 0471–0480](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0471_0480_2026-12-20.md): opens Missions 21–25 with a second river community and a seasonal-access conflict.
- [Cycle B review counts 0481–0490](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0481_0490_2026-12-20.md): compares the field-expedition mission identities and selects an exploration-led market move.
- [Mission 21 — The Other Bank, Full Scene Treatment Draft 28](docs/ASQUARE_MISSION_21_THE_OTHER_BANK_FULL_SCENE_TREATMENT_DRAFT_28_2026-12-20.md): arrival in a fictional river-island community, market relocation, distinct local roles and consent-led documentary work.

- [Cycle B review counts 0491–0500](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0491_0500_2026-12-20.md): develops Mission 22's paired drone-and-foot ground-truth exploration.
- [Mission 22 — The Raised Line, Full Scene Treatment Draft 29](docs/ASQUARE_MISSION_22_THE_RAISED_LINE_FULL_SCENE_TREATMENT_DRAFT_29_2026-12-20.md): limited-range mapping flight, ground-level path validation, load-specific route scope and privacy controls.

- [Cycle B review counts 0501–0510](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0501_0510_2026-12-20.md): develops Mission 23's single-load, three-stage cargo journey and fair transport-capacity choice.
- [Mission 23 — The Load We Carry, Full Scene Treatment Draft 30](docs/ASQUARE_MISSION_23_THE_LOAD_WE_CARRY_FULL_SCENE_TREATMENT_DRAFT_30_2026-12-20.md): replacement cooling-module delivery, hand trolley/boat/raised-cart stages, school-supply trade-off and persistent market/school consequences.

- [Cycle B review counts 0511–0520](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0511_0520_2026-12-20.md): develops Mission 24's camera-led documentary-authorship and context conflict.
- [Mission 24 — What the Frame Leaves Out, Full Scene Treatment Draft 31](docs/ASQUARE_MISSION_24_WHAT_THE_FRAME_LEAVES_OUT_FULL_SCENE_TREATMENT_DRAFT_31_2026-12-20.md): moving camera route, changing light/framing, permission withdrawal and contextual correction of the regional promotional cut.
- [Cycle B review counts 0521–0530](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0521_0530_2026-12-20.md): develops Mission 25's physical seasonal-route trial and controlled low-path closure.
- [Mission 25 — The Window That Closes, Full Scene Treatment Draft 32](docs/ASQUARE_MISSION_25_THE_WINDOW_THAT_CLOSES_FULL_SCENE_TREATMENT_DRAFT_32_2026-12-20.md): multi-user field trial, condition threshold, coordinated move to the raised route and the regional corridor-plan conflict.

- [Cycle B review counts 0521–0530](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0521_0530_2026-12-20.md): develops Mission 25's supervised seasonal-route trial and controlled closure transition.
- [Mission 25 — The Window That Closes, Full Scene Treatment Draft 32](docs/ASQUARE_MISSION_25_THE_WINDOW_THAT_CLOSES_FULL_SCENE_TREATMENT_DRAFT_32_2026-12-20.md): multi-user field trial and qualified access recommendation.
- [Cycle B review counts 0531–0540](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0531_0540_2026-12-20.md): opens Missions 26–30 around a regional corridor alignment intersecting a working boatyard.

- [Cycle B review counts 0541–0550](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0541_0550_2026-12-20.md): develops Mission 26's motorcycle-led corridor alignment and boatyard water-cut reveal.
- [Mission 26 — The Red Stakes, Full Scene Treatment Draft 33](docs/ASQUARE_MISSION_26_THE_RED_STAKES_FULL_SCENE_TREATMENT_DRAFT_33_2026-12-20.md): follows the proposed road by utility motorcycle, then shifts to the boatyard and water-level view.
- [Cycle B review counts 0551–0560](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0551_0560_2026-12-20.md): develops Mission 27's full-size clearance mock-up and three crossing alternatives.

- [Cycle B review counts 0551–0560](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0551_0560_2026-12-20.md): develops Mission 27's full-size mock-up test and three crossing alternatives.
- [Mission 27 — The Clearance, Full Scene Treatment Draft 34](docs/ASQUARE_MISSION_27_THE_CLEARANCE_FULL_SCENE_TREATMENT_DRAFT_34_2026-12-20.md): boat approach/opening/exit observations, drainage/yard/school constraints and bounded design-study recommendation.

- [Cycle B review counts 0561–0570](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0561_0570_2026-12-20.md): develops Mission 28's public-access coordination during a long-span construction move.
- [Mission 28 — The Long Span, Full Scene Treatment Draft 35](docs/ASQUARE_MISSION_28_THE_LONG_SPAN_FULL_SCENE_TREATMENT_DRAFT_35_2026-12-20.md): moving-span staging, temporary school/market/boatyard routes and an independent spotter hold.
- [Cycle B review counts 0571–0580](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0571_0580_2026-12-20.md): develops Mission 29's cross-settlement road/boat/foot journey and feeder-service reversal.
- [Mission 29 — Three Stops, One Line, Full Scene Treatment Draft 36](docs/ASQUARE_MISSION_29_THREE_STOPS_ONE_LINE_FULL_SCENE_TREATMENT_DRAFT_36_2026-12-20.md): a continuous multi-modal journey showing the corridor's real benefit and the missing local connection.

- [Cycle B review counts 0581–0590](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0581_0590_2026-12-20.md): develops Mission 30's regional service pilot and limited feeder exception.
- [Mission 30 — The Open Cut, Full Scene Treatment Draft 37](docs/ASQUARE_MISSION_30_THE_OPEN_CUT_FULL_SCENE_TREATMENT_DRAFT_37_2026-12-20.md): live hub/feeder service test, contract-consolidation consequence, market/school transfer conditions and the girl's independent archive lead.

- [Cycle B review counts 0581–0590](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0581_0590_2026-12-20.md): develops Mission 30's regional service pilot and limited feeder exception.
- [Mission 30 — The Open Cut, Full Scene Treatment Draft 37](docs/ASQUARE_MISSION_30_THE_OPEN_CUT_FULL_SCENE_TREATMENT_DRAFT_37_2026-12-20.md): live hub/feeder service test, contract-consolidation consequence and the girl's independent archive lead.
- [Cycle B review counts 0591–0600](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0591_0600_2026-12-20.md): develops the next urban/personal story movement after the regional corridor pilot.

- [Mission 31 — The City Between Routes, Full Scene Treatment Draft 38](docs/ASQUARE_MISSION_31_THE_CITY_BETWEEN_ROUTES_FULL_SCENE_TREATMENT_DRAFT_38_2026-12-20.md): Dhaka-inspired urban arrival, three-clue photo-position reconstruction, civilian street-space choreography and consent-led invitation.

- [Cycle B review counts 0601–0610](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0601_0610_2026-12-20.md): evaluates the identity and independent objective of the person in the old photograph; selects a kite-making/wind-reading story mechanic.
- [Mission 32 — The Wind Between Buildings, Full Scene Treatment Draft 39](docs/ASQUARE_MISSION_32_THE_WIND_BETWEEN_BUILDINGS_FULL_SCENE_TREATMENT_DRAFT_39_2026-12-20.md): a safe courtyard kite installation with frame assembly, wind-reading, cooperative flight and grounded-display fallback.

- [Cycle B review counts 0611–0620](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0611_0620_2026-12-20.md): develops the second person's independent role and selects a live stagecraft mission.
- [Mission 33 — The Shadow Between Us, Full Scene Treatment Draft 40](docs/ASQUARE_MISSION_33_THE_SHADOW_BETWEEN_US_FULL_SCENE_TREATMENT_DRAFT_40_2026-12-20.md): contemporary paper-shadow performance, playable light/panel cues, Nira's rehearsal-space goal and consent-led relationship branch.

- [Cycle B review counts 0621–0630](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0621_0630_2026-12-20.md): audits the urban-character movement for repetition and tests Mission 34's new gameplay direction.
- [Mission 33 — The Shadow Between Us, Full Scene Treatment Draft 40](docs/ASQUARE_MISSION_33_THE_SHADOW_BETWEEN_US_FULL_SCENE_TREATMENT_DRAFT_40_2026-12-20.md): contemporary paper-shadow theatre performance and Nira's independent rehearsal-space goal.

- These are authored design documents and editorial passes, not implemented features, completed screenplay, playtest or production-quality certification.

## Current development strategy (2026-12-17)

See [A-Square Game Flow, Systems-First Development and Replaceable-Asset Master Plan](docs/ASQUARE_GAME_FLOW_AND_SYSTEMS_FIRST_MASTER_PLAN_2026-12-17.md). This records the current strategy: build complete gameplay, story, mission, world, UI and cinematic logic with replaceable lightweight proxies first; defer expensive final asset production and rendering until suitable compute is available. It is a planning record, not a completion claim.

## Player experience flow (2026-12-18)

- [Player Experience Flow — Draft 01](docs/ASQUARE_PLAYER_EXPERIENCE_FLOW_DRAFT_2026-12-18.md): concise player-visible journey from trailer and first launch through the three experience families, missions/matches, campaign ending, post-game and exit.
- [1,000-Point Player-Flow Review Register](docs/ASQUARE_1000_POINT_PLAYER_FLOW_REVIEW_REGISTER_2026-12-18.md): exactly 1,000 distinct numbered design-review checkpoints. These are planning questions, not a claim of 1,000 playtests.

## Iterative player-flow work (2026-12-19)

- [Actual Iterative Player-Flow Revision Log](docs/ASQUARE_ITERATIVE_PLAYER_FLOW_REVISION_LOG_2026-12-19.md): 73 completed cumulative editorial passes, each with a research revisit, weakness, concrete rewrite, check and comparison. This is a partial record, not 1,000 completed rounds.
- [Player Experience Flow — Draft 02](docs/ASQUARE_PLAYER_EXPERIENCE_FLOW_DRAFT_02_2026-12-19.md): reconstructed player journey after those passes.
- The prior 1,000-point review register is a checklist only; it does not count as the requested iterative rewriting process.

## Fresh scene-story workflow (2026-12-19)

A separate creative track starts from a clean slate and designs the complete player-facing story journey from download to ending:
- [Scene and Story Workflow — Download to Ending, Draft 01](docs/ASQUARE_SCENE_STORY_WORKFLOW_FROM_DOWNLOAD_TO_ENDING_DRAFT_01_2026-12-19.md)
- [Fresh Scene-Story Iteration Log](docs/ASQUARE_SCENE_STORY_ITERATION_LOG_2026-12-19.md): 12 sequential whole-flow writing/review rounds, each with a research lens, rewrite, quality check and comparison. This is a genuine partial editorial record, not a playtest/build claim or a finished screenplay.

## Corrected story, opening and mission architecture (2026-12-19)

- [Complete Player Journey and Mission Architecture — Draft 02](docs/ASQUARE_COMPLETE_PLAYER_JOURNEY_AND_MISSION_ARCHITECTURE_DRAFT_02_2026-12-19.md): corrected separation of the JibonJatra main story campaign, its Deshi and Vice City-/GTA-style urban missions, and the separate Missions mode with 40 individually authored signature missions. Also defines the opening sequence and long-form scene-writing pipeline.
- [Fresh 1,000-Count Story and Scene Revision Log — Cycle B](docs/ASQUARE_STORY_SCENE_1000_COUNT_REVIEW_LOG_CYCLE_B_2026-12-19.md): a new independent sequence; counts 0001–0020 have complete research focus, diagnosis, whole-flow rewrite, check, comparison and improvement decision. Earlier iteration records are not counted in this new series.
- The earlier [Scene and Story Workflow — Draft 01](docs/ASQUARE_SCENE_STORY_WORKFLOW_FROM_DOWNLOAD_TO_ENDING_DRAFT_01_2026-12-19.md) is superseded for mission architecture; Draft 02 is authoritative for the corrected structure.


## Current corrected story and mission architecture — Draft 03 (2026-12-19)

- [Story, Scene and Mission Architecture — Draft 03](docs/ASQUARE_STORY_SCENE_AND_MISSION_ARCHITECTURE_DRAFT_03_2026-12-19.md): establishes Missions mode as the central continuous 40-mission story campaign; JibonJatra's Deshi and Vice City-/GTA-style urban missions are separate open-world content.
- [Fresh Cycle B revision log, counts 0001–0020](docs/ASQUARE_STORY_SCENE_1000_COUNT_REVIEW_LOG_CYCLE_B_2026-12-19.md)
- [Fresh Cycle B revision log, counts 0021–0040](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0021_0040_2026-12-19.md)
- The 40 Missions-mode missions are the central story campaign. JibonJatra's Deshi and Vice City-/GTA-style urban mission families are separate open-world content, not counted among those 40.

## Missions 05–06 — full scene treatment (Draft 09, 2026-12-19)

- [Missions 05–06: Full Scene Treatment](docs/ASQUARE_MISSIONS_05_06_FULL_SCENE_TREATMENT_DRAFT_09_2026-12-19.md): public map-table scene, bounded stakeholder states, live junction trial, player recovery and production order.
- [Fresh Cycle B revisions, counts 0181–0190](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0181_0190_2026-12-19.md): tests external pressure, the girl's parallel investigation, the personal promise and suspense/action escalation.

## Cycle B continuing reviews — counts 0161–0180 (2026-12-19)

- [Counts 0161–0170](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0161_0170_2026-12-19.md): Mission 05 public meeting, map-table interaction, stakeholder states and field-test mandate.
- [Counts 0171–0180](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0171_0180_2026-12-19.md): public-meeting reactivity and Mission 06's live shared-movement trial.

## Mission 03 — learning-space access and child-safe atlas design (Cycle B, 0141–0150)

- [Fresh Cycle B revisions, counts 0141–0150](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0141_0150_2026-12-19.md): develops Mission 03's schedule-coordination gameplay and child-privacy approach.
- [Fresh Cycle B revisions, counts 0151–0160](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0151_0160_2026-12-19.md): develops Mission 04's atlas-page investigation, consent breach and repair path.

## Mission 02 — full scene treatment (Draft 08, 2026-12-19)

- [Mission 02: The Route People Use — Full Scene Treatment](docs/ASQUARE_MISSION_02_THE_ROUTE_PEOPLE_USE_SCENE_TREATMENT_DRAFT_08_2026-12-19.md): route-use gameplay, eight scenes, cart interaction, atlas update, reveal of the shared-access proposal, and Mission 01 greybox tests.
- [Fresh Cycle B revisions, counts 0121–0130](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0121_0130_2026-12-19.md)
- [Fresh Cycle B revisions, counts 0131–0140](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0131_0140_2026-12-19.md)

## Mission 01 — full scene treatment (Draft 07, 2026-12-19)

- [Mission 01: Two Addresses — Full Scene Treatment](docs/ASQUARE_MISSION_01_TWO_ADDRESSES_FULL_SCENE_TREATMENT_DRAFT_07_2026-12-19.md): seven playable scenes, dialogue intentions, controls, atlas permissions, failure/recovery logic, Mission 02 handoff and acceptance tests.
- [Fresh Cycle B revisions, counts 0111–0120](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0111_0120_2026-12-19.md)

## Central story and first five Missions-mode missions — Draft 06 (2026-12-19)

- [Story, Atlas System and Missions 01–05 — Draft 06](docs/ASQUARE_STORY_AND_MISSIONS_01_05_DEEP_DEVELOPMENT_DRAFT_06_2026-12-19.md): expands the provisional premise, defines the consent-controlled atlas, fictional stakeholder conflict, opening beat sheet and first five connected Missions-mode missions at sequence level.
- [Fresh Cycle B revisions, counts 0091–0100](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0091_0100_2026-12-19.md)
- [Fresh Cycle B revisions, counts 0101–0110](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0101_0110_2026-12-19.md)

## Story premise lab and scene workflow — Draft 05 (2026-12-19)

- [Story and Opening Concept Lab — Draft 05](docs/ASQUARE_STORY_AND_OPENING_CONCEPT_LAB_DRAFT_05_2026-12-19.md): tests three story engines, develops the girl's independent agency, and maps opening beats plus the 40-mission dramatic structure.
- [Fresh Cycle B revisions, counts 0051–0060](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0051_0060_2026-12-19.md)
- [Fresh Cycle B revisions, counts 0061–0070](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0061_0070_2026-12-19.md)
- [Fresh Cycle B revisions, counts 0071–0080](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0071_0080_2026-12-19.md)
- [Fresh Cycle B revisions, counts 0081–0090](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0081_0090_2026-12-19.md): ten sequential whole-flow premise rewrites testing a Shariatpur-rooted journey and its ability to support the central forty.

## Current story and scene blueprint — Draft 04 (2026-12-19)

- [Story, Scene and Mission Architecture — Draft 04](docs/ASQUARE_STORY_SCENE_AND_MISSION_ARCHITECTURE_DRAFT_04_2026-12-19.md): Missions mode is the central connected 40-mission story; JibonJatra separately contains Deshi and Vice City-/GTA-style urban open-world missions. Includes downloader journey, opening-scene principles, 40-mission structural map, mission/scene packet and production gates.
- [Fresh Cycle B revisions, counts 0001–0020](docs/ASQUARE_STORY_SCENE_1000_COUNT_REVIEW_LOG_CYCLE_B_2026-12-19.md)
- [Fresh Cycle B revisions, counts 0021–0040](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0021_0040_2026-12-19.md)
- [Fresh Cycle B revisions, counts 0041–0050](docs/ASQUARE_STORY_SCENE_REVIEW_LOG_CYCLE_B_COUNTS_0041_0050_2026-12-19.md)

The 40 Missions-mode missions form one continuous central narrative. JibonJatra's Deshi and Vice City-/GTA-style mission families are separate open-world content, not included in the 40.

Read **PRODUCTION_MASTER_DIRECTIVE.md** before making substantial development changes. It defines the production rules for real models/assets/animation/audio, gameplay integration, AI, world streaming, performance, testing, Android signing, asset licensing, regression protection, and final release criteria.

Current systems include a procedural 3D city, third-person player movement, touch movement and camera drag, missions, economy, fare bargaining, traffic prototypes, NPCs, police/wanted, combat prototype, day/night, rain toggle, and save/load foundation. These are development foundations, not a claim that the final game is complete.

Android CI is defined in .github/workflows/android.yml.

There is one canonical project and one canonical Android build pipeline. A successful build is not automatically a finished game.

See development_roadmap.md and development_state.json for persistent development state.

Final delivery is one FINAL_GAME_PROJECT.zip generated from the complete current project directory. It must not contain nested ZIPs or meaningless filler data.


## Cinematic production

The editable Blender cinematic track, shot design, MPFB character pipeline, login/loading/lobby sequence and Kaggle render workflow are documented in [cinematics/README.md](cinematics/README.md). The 12-second / 288-frame scene is still review-stage until its MP4, contact sheet and editable .blend pass visual inspection.


## Fresh Cycle C — independent 1–1000 whole-experience rewrites (2026-12-21)

This is a new sequence requested for a stricter process. Previous Cycle B counts remain historical material to critique; they do not count toward Cycle C. Each Cycle C count must rewrite the complete player journey, critique that exact version against researched game-design/narrative practice, identify shortcomings, and choose a concrete improvement for the next count.

- [Fresh Cycle C — Whole-Experience Rewrite Count 0001](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0001_2026-12-21.md): re-evaluates the former Borrowed Voice engine end-to-end and rejects it as the central forty-mission campaign because its action loop remains too administrative and its forty-mission viability is unproven.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0002](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0002_2026-12-21.md): replaces the stage/voice dispute with a mobile river-flotilla community and tests whether that can support a distinct action-adventure; it remains provisional because mission variety and the central past event are not yet proven.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0003](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0003_2026-12-21.md): deepens the flotilla's detachable-vessel gameplay and makes the protagonist's past wrongdoing concrete; still rejects the premise as unproven for forty missions.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0004](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0004_2026-12-21.md): tests a wholly different Night Circuit action engine; it has clearer immediate action but remains too derivative and too racing-dominated to approve.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0005](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0005_2026-12-23.md): tests a public-instruction network used for a criminal diversion; more actionable, but the external conflict and mission variety remain vague.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0006](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0006_2026-12-23.md): tests a witness-extraction thriller; rejects the witness-as-object and escort/extraction loop.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0007](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0007_2026-12-23.md): tests a performance/space-design moral thriller; keeps several visual/action ideas but rejects its narrow specialist-company engine.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0008](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0008_2026-12-23.md): writes a 40-mission causal stress-test for Exit Artist and finds at least 16 mission functions insufficiently distinct.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0009](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0009_2026-12-23.md): tests a literal time loop and rejects it as too familiar, confined and repetition-prone.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0010](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0010_2026-12-23.md): tests a fictional second-current world; visually distinctive but too abstract and potentially better suited to Greenwake.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0011](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0011_2026-12-23.md): narrows the echo-world mechanic but keeps it out of central Missions pending proof it belongs outside Greenwake.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0012](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0012_2026-12-23.md): tests a stunt/identity thriller; rejects it as too small and too dependent on costly disguise systems.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0013](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0013_2026-12-23.md): tests a family transport-business saga; rejects it for returning to logistics and failing the forty-mission scale test.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0014](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0014_2026-12-23.md): tests a Modern Warfare-inspired private intervention-unit thriller; rejects its generic military-fiction premise.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0015](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0015_2026-12-23.md): tests a rooftop/kite creative-crew story; preserves two possible standalone mechanics but rejects the narrow central plot.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0016](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0016_2026-12-23.md): tests a rescue/fire-action campaign; rejects its emergency-job-board structure and repeated route-choice pattern.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0017](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0017_2026-12-23.md): tests a neighbourhood found-family faction drama; its relationships are stronger but its gang/governance conflict is generic.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0018](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0018_2026-12-23.md): tests a pursuit-led former-partner heist drama; rejects the collector target and repeated infiltration loop.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0019](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0019_2026-12-23.md): tests a girl-led pursuit and investigator plot; rejects the vehicle-recovery network and repeated chase structure.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0020](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0020_2026-12-23.md): tests voluntary disappearance and the ethics of pursuit; emotionally strong but too short for forty missions.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0021](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0021_2026-12-23.md): builds a father/adult-daughter story and a complete 40-mission ladder; still generic and repetitive.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0022](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0022_2026-12-23.md): revises the 40-mission ladder, gives the mother an independent life and makes the father's absence more specific; still risks a generic crew-succession plot.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0023](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0023_2026-12-23.md): tests four limited playable chapters from Nira's perspective; improves agency but risks a split campaign and production scope.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0024](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0024_2026-12-23.md): tests Lathi Khela as a researched cultural combat foundation; rejects its tournament/promoter plot and requires practitioner consultation.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0025](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0025_2026-12-23.md): tests a generational retaliation story around Nira, Rashid and the old crew; improves thematic depth but still risks a gang-like loop and needs a stronger forty-mission spine.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0026](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0026_2026-12-23.md): changes viewpoint to Rashid and Nira as former mentor/student; still retains too much of the old community-collective premise.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0027](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0027_2026-12-23.md): replaces the collective with a brothers/mentor injury story; more emotionally specific but too small for forty missions.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0028](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0028_2026-12-23.md): tests a single river-storm event as a physical action spine; strong environmental integration but too many rescue/navigation repetitions.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0029](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0029_2026-12-23.md): tests a three-period story that revisits Shariatpur locations with changed meaning; emotionally cohesive but too small and inward for forty missions.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0030](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0030_2026-12-23.md): tests a false-hero myth; strong moral theme but repeats the public-performance and public-image loop.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0031](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0031_2026-12-23.md): tests a girl-led revenge thriller inside a stunt production; rejects it because the performance engine repeats earlier concepts.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0032](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0032_2026-12-23.md): tests a contained moving-launch thriller; retains a possible signature vessel mission but rejects the route/maintenance loop for the central forty.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0033](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0033_2026-12-23.md): tests a five-person ensemble around one shared event; character variety improves, but the forty missions repeat meetings and old-event revelations.
- [Fresh Cycle C — Whole-Experience Rewrite Count 0034](docs/ASQUARE_CYCLE_C_FRESH_WHOLE_EXPERIENCE_REWRITE_COUNT_0034_2026-12-23.md): tests a changing-role manhunt; rejects the transfer/escort engine as too narrow for forty missions.

**Fresh Cycle C sequential status: 0034 / 1000.** Count 0035 is next. This does not change the archived Cycle B status of 0900 / 1000.
