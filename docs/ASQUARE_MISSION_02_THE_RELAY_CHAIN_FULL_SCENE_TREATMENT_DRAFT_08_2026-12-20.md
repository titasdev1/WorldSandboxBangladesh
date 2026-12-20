# A-Square — Missions Mode, Mission 02: THE RELAY CHAIN
**Full Scene Treatment — Draft 08 — 20 December 2026**

**Campaign:** The Last Signal (provisional)  
**Mission:** 02 of 40 in the separate Missions mode  
**Status:** Working scene script. The route, interactions and dialogue require greybox/audio testing and local setting research before approval.

## 0. Mission identity

**One-line hook:** To learn how an incomplete announcement reached the market, the player must trace the physical relay chain across three places where the same words sound different.

**Mission function:** Convert Mission 01's source comparison into a physical investigation; reveal how a message changes as it travels; give the technician an independent motive and a limited admission; create the lead into Mission 03's market copy.

**Target emotion:** Curiosity turning into unease; respect for practical local knowledge; uncertainty about shared responsibility.

**Dominant player verbs:** travel, listen, diagnose, coordinate, reroute, verify.

**Target runtime:** 20–28 minutes first playthrough, subject to prototype testing.

**Intensity:** Medium, with a short traversal set piece but no mandatory combat.

## 1. Continuity at the start

The player has recovered the signed three-step notice, the voice master and the incomplete digital attachment. They have discovered a mark on the downstream copy that appears to be the protagonist's handwriting, but they do not yet know the complete reason it is there.

The archive technician agrees to trace the network with the protagonist before the old equipment is removed. The technician wants a safe decommissioning record. The protagonist wants to know how the message changed.

## 2. Core design principle

This mission is not “visit three towers and press three buttons.” Each relay point has a different spatial and acoustic condition:
- High speaker: sound reaches far but loses detail at distance.
- Market point: close voices, carts and awnings mask the confirmation phrase.
- Riverside point: the horn carries but the voice recording is distorted by wind, water and the speaker's position.

The player learns that a message's source, copy and audience are different things.

---

# PART I — Scene-by-scene treatment

## Scene 1 — Leaving the archive

**Location:** Public floor outside the old relay compound.

The technician is coiling a cable and preparing to remove the first relay cabinet. The protagonist asks to trace the message before decommissioning.

**Dialogue intent:**
- **Protagonist:** “I need to know which speaker carried that version.”
- **Technician:** “I can show you where the wire went. I can't tell you every word people heard.”
- **Protagonist:** “Then show me what you know.”
- **Technician:** “That's all I can do.”

The technician's caution is important: they will help with physical evidence, not invent certainty.

**Player action:** Inspect a folded network plan. The three relay points are represented by physical landmarks and source labels, not glowing quest icons. A compact map marker can be enabled for accessibility.

**Scene change:** The player accepts a field-audit task and follows the technician to the first relay.

## Scene 2 — The high speaker

**Location:** A public building's external stair and elevated speaker mount.

**Gameplay:** The player climbs a safe maintenance route with the technician. At the top, they test a low-volume phrase through the speaker. The player moves between three listening points while the technician changes the source feed.

**What the player learns:**
- The speaker can carry the main phrase to the open area.
- A nearby metal roof creates an echo that masks the end of the sentence.
- A listener at ground level can hear the destination but miss the confirmation condition.

**Camera:** Third-person traversal camera, briefly widening at the landing to establish height and the speaker's direction. Avoid an arbitrary cinematic pan that hides the route.

**Audio:** A/B playback between the full instruction and a short phrase. Captions identify the source and the phrase; a visible vibration indicator provides a non-audio clue.

**Dialogue:**
- **Technician:** “From up here it sounds clean.”
- **Protagonist:** “Down there?”
- **Technician:** “Different sentence.”

**Scene change:** The player receives the first spatial evidence card: “clear source / incomplete at listener point.”

## Scene 3 — Down to the market

The pair descend and travel through a market route. The player may walk, use a bicycle or use a locally appropriate vehicle if that vehicle is already available in the game. The selected mode should not create an artificial unlock gate.

**Environmental story:** Stalls are closing; a shopkeeper replays a short announcement for a late customer. The protagonist recognises the recording's cadence but cannot yet place where it came from.

**Optional observation:** A shopkeeper's old phone is clipped to a charging cable beside the speaker. Do not force dialogue yet.

**Scene change:** The player reaches the second relay point as a delivery cart blocks the service panel.

## Scene 4 — The market relay

**Gameplay problem:** The speaker panel cannot be reached while the cart blocks the narrow service area, and the market is beginning its closing flow.

Supported approaches:
1. Ask the shopkeeper to move the cart after explaining the test.
2. Redirect foot traffic through the wider covered aisle, then access the panel.
3. Use the service path and reach the panel from behind, accepting a longer route.

The cart belongs to a worker who is trying to finish a delivery. The player should not be asked to shove a person or steal goods to make the mission work.

**Camera:** Keep the service panel and crowd flow readable. If density rises, use an elevated follow camera and clear interaction outline.

**System response:** The crowd continues moving; NPCs react to the actual message output. The player is not required to clear every civilian from the space.

**Scene change:** The player establishes that the market relay receives a copied feed, not the original voice master.

## Scene 5 — The phrase under the awning

The technician plays the full phrase at a low level. The player can stand in the open lane, beneath an awning or behind the shop's storage wall.

**Interaction:** The player identifies which phrase is audible at each location. This is not a waveform slider. The clue comes from how the sound physically changes and how nearby NPCs respond.

**Accessibility:** Captions show source and confidence; directional audio has a visual equivalent; all required facts are available through the technician's written test note.

**Dialogue:**
- **Technician:** “The speaker didn't change the words.”
- **Protagonist:** “But the people didn't hear the same words.”
- **Technician:** “That's the trouble with calling a broadcast one message.”

**Scene change:** The player identifies the market shop as the source of a later phone recording.

## Scene 6 — A test with consent

At the riverside point, the technician proposes replaying the full voice master publicly to ask who remembers it. This would produce more witnesses quickly, but it would expose the girl's voice and possibly the family connection.

The player can:
- conduct a quiet test with the technician only;
- ask two consenting workers to listen;
- request a public test from the market committee.

The game explains who will hear the recording before the player chooses.

**State effect:** Public testing provides more immediate corroboration but increases exposure. Private testing protects privacy but leaves the evidence pool smaller.

**Scene change:** The technician agrees to the player's method, though their trust changes.

## Scene 7 — Riverside power loss

**Location:** A relay point close to the water, with an elevated speaker and a battery cabinet.

The backup battery drops during the test. The technician asks the player to carry a portable test unit to the far side before the buffer expires.

**Playable set piece:**
- Secure the portable unit to a shoulder strap.
- Cross to a small service boat with the technician's guidance.
- Choose a safe landing based on the current approach and visible waterline.
- Carry the unit to the relay box.
- Hold the test connection while the technician sends a short test phrase.
- Reconnect the line before the recording buffer ends.

**Camera and control:** The boat transfer uses the standard vehicle camera. The shore landing returns to third-person control without a cutscene. Interaction targets are large enough for mobile touch.

**Failure/recovery:** Missing the first landing does not cause a hard mission fail; the boat returns to a safe approach and the player retries with clearer visual guidance. The battery buffer restarts at a checkpoint.

**Purpose:** This is the mission's signature physical sequence. It establishes a repeatable boat/shore interaction that later river missions can expand, but the final version must feel more sophisticated than a simple fetch task.

## Scene 8 — The technician's limited admission

After the connection is restored, the technician checks the maintenance note and admits they asked the protagonist to carry a summary on the old night. They remember the battery failure, not the exact words the protagonist delivered.

**Dialogue:**
- **Technician:** “I asked for a shorter handoff. I didn't ask you to mark it as the final instruction.”
- **Protagonist:** “Did you hear what I sent?”
- **Technician:** “No. I was trying to keep the relay alive.”
- **Protagonist:** “Then you don't know.”
- **Technician:** “No. I don't.”

The technician's honesty is the point. They do not absolve the protagonist and do not claim knowledge they lack.

**Scene change:** Their trust becomes conditional; the technician is willing to provide the maintenance record but not a blanket statement.

## Scene 9 — The shopkeeper's copy

The test confirms that the market relay fed a small shop speaker. The shopkeeper recorded a shortened version because customers asked to hear it again. This is the phone copy found in the archive packet.

The player sees the shopkeeper in the distance packing goods. The mission ends with a natural next lead: speak with them and ask how the recording was used.

**Optional closing conversation:**
- **Shopkeeper:** “I kept it because people kept asking. I thought it was the official one.”
- **Protagonist:** “Did you know it was shortened?”
- **Shopkeeper:** “No. I heard it repeated. I thought that meant it was checked.”

The next mission is **Mission 03 — The Courier's Cut** (working title): a market pursuit and human investigation to preserve the phone copy and trace how it was reused.

**Final image:** The technician writes “source not confirmed” on their own field note. The protagonist looks at the word, then puts the signed old copy back into its protective sleeve.

No lobby return.

---

# PART II — Dialogue and character direction

## 3. Technician's character progression

| Moment | Initial state | Change |
|---|---|---|
| Leaving archive | guarded, focused on decommissioning | agrees to show the physical network |
| High speaker | confident in equipment knowledge | learns that a clean source can still be misunderstood |
| Market relay | practical and impatient | recognises the shop feed as a separate copy |
| Consent choice | wants fast public testing | accepts the player's privacy decision |
| Battery sequence | focused on equipment | sees the protagonist can act carefully |
| Admission | reluctant but honest | shares a limited fact and preserves uncertainty |

## 4. Dialogue rules

- Never let the technician say “the signal was corrupted” unless the evidence establishes a technical corruption. The main issue may be editing and reception, not a broken digital file.
- Distinguish between “the source said,” “the speaker played,” and “the listener understood.”
- Do not use “confirmed,” “official” and “verified” interchangeably.
- Keep the shopkeeper practical: they recorded the message because customers asked; they are not suspicious by default.
- The protagonist's most important lines are questions and pauses, not a confession speech.

---

# PART III — Gameplay and production requirements

## 5. Mission state

- `relay_high_point_tested`
- `relay_market_point_tested`
- `relay_riverside_point_tested`
- `market_copy_origin_confirmed`
- `technician_trust_state`
- `voice_test_exposure` = private / consenting group / public
- `technician_admission_heard`
- `shopkeeper_lead_unlocked`

These are implementation names; do not show them to the player.

## 6. Mission 02 must not repeat Mission 01

Mission 01: indoor archive search, paper/audio provenance, bounded document-handling choice.

Mission 02: outdoor field route, spatial audio, relay diagnosis, crowd navigation, boat transfer, technician relationship and source tracing.

The shared story fact is the message chain; the actual player experience is different.

## 7. Performance and accessibility

- Required audio information must have caption equivalents and visual source indicators.
- Crowd density and camera elevation must be adjustable for mobile clarity.
- Boat control must be tested with touch input and low frame-rate fallback.
- The player must be able to pause and resume at the relay checkpoint.
- Environmental sound mix must preserve voice clarity without flattening local ambience.
- Optional vehicles must not become mandatory if they are not yet implemented to acceptance quality.

## 8. Acceptance tests

1. The player can explain the difference between original source, relay output and listener experience.
2. Each relay point has a distinct spatial and acoustic challenge.
3. The market obstruction supports at least two viable approaches.
4. The privacy choice explains who will hear the recording.
5. The river transfer is controllable, readable and recoverable on mobile.
6. The technician only states facts within their knowledge.
7. The shopkeeper is introduced as a practical person, not a suspicious plot device.
8. The mission ends with a specific Mission 03 lead.
9. All mission state survives save/quit and mode switching.
10. There is no mandatory combat or generic lobby return.
11. The mission does not depend on high-detail art to prove its central interaction.
12. Final visuals and audio must later receive a separate quality review; this script is not proof of final quality.

## 9. Research references

- CD Projekt RED — Paths and Possibilities: The Art of Level Design: https://www.cdprojektred.com/en/blog/188/paths-and-possibilities-the-art-of-level-design-transcript-included
- Rockstar / TechRadar — GTA VI mission openness and shared world systems: https://www.techradar.com/gaming/the-team-embraced-more-of-an-open-ended-design-philosophy-on-this-project-gta-6-dev-says-rockstar-added-fewer-mission-fails-for-players-experimenting-and-wanted-to-encourage-players-to-do-what-felt-right-to-them-for-their-particular-playstyle
- Naughty Dog / Game Developer — Uncharted 2 postmortem and active playable set pieces: https://richardlemarchand.com/wp-content/uploads/2025/11/GDM-March-2010-Uncharted-2-Postmortem.pdf
- Rockstar / History Hit — RDR2 world and environmental cadence: https://www.historyhit.com/gaming/red-dead-redemption-2-interview-bringing-the-frontier-to-life/
- Larian official — independent companion goals and reactive relationships: https://baldursgate3.game/news/community-update-7-romance-companionship_6

**Mission 02 status:** Draft 08 is a complete scene treatment suitable for review and greybox planning. It still requires local setting research, dialogue refinement, prototype testing and continuity review. It is not implemented gameplay or final cinematic production.
