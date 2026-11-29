# A-Square | Volume II — Loading Experience Production Bible

**Subtitle:** mode-specific key art, real asset-state feedback, truthful progress, seamless motion loops, transitions, accessibility and mobile performance.

**Status:** Production standard and implementation brief. This is not a claim that a finished loading system or final video already exists.

---

## 0. What a premium loading experience must do

A loading page is not a poster with an animated progress bar. It is the meeting point of visual storytelling and a real application state machine. It must preserve trust, communicate what the game is doing, and give the player something memorable to look at without consuming the memory and GPU time needed by the next scene.

- Art creates a distinctive key image, clear focal subject, material richness and controlled motion.
- Runtime logic reports the actual operation: checking, downloading, hashing, unpacking, activating, connecting or matchmaking.
- Layout explains the state and offers only actions that really work.
- Performance work ensures the loading background does not delay the game.

A beautiful background with a fake percentage is a failure. A truthful percentage placed over generic filler art is also a failure. Both parts must pass.

## 1. Mode-family visual identity

A-Square should not show the same background for every mode with a different title. Each family needs an original composition while belonging to one shared world.

| Family | Visual thesis | Key subject | Motion event |
|---|---|---|---|
| JibonJatra | inhabited neighbourhood, work, community, daily life | shop, transport, street performer or local activity | cloth, traffic, steam, foliage or people |
| Strike Front | disciplined tactical pressure and team identity | distinct operator, weapon handling and field staging | controlled character action, dust, light sweep |
| Last Stand | isolation, endurance and a single surviving point of view | lone operator in a legible environment | weather, breath, ash, environmental drift |
| Greenwake | exploration, discovery, scale and environmental storytelling | landscape, coast/river, port, ruin or natural landmark | water, wind, mist, birds or moving light |
| Roadline | vehicle skill, route, control and road identity | vehicle on a designed route | wheel, suspension, road spray, camera pass |
| Pitchbound | football skill, venue and match anticipation | player, ball and stadium geometry | player warm-up, flags, crowd rhythm |

These are direction families, not permission to duplicate mode logic. If two cards lead to the same underlying game mode, they should be grouped or explained rather than disguised as separate experiences.

## 2. The loading state machine

Create the state contract before the UI animation. A percentage is legal only when it represents measured work.

| State | Required signal | Display | Do not show |
|---|---|---|---|
| Startup | app boot phase | Starting A-Square | fake download percent |
| Local scan | files checked / total | Checking installed content | network animation implying transfer |
| Resolve selection | selected map/region ID | Preparing selected region | unselected district art as active |
| Download | verified bytes / total | Downloading with real byte progress | progress that advances while network is idle |
| Hash verification | files verified / total or indeterminate | Verifying content | download state after transfer finished |
| Unpack/import | task units completed / total or indeterminate | Installing map assets | made-up percentage from elapsed time |
| Activate | required resources ready | Preparing world | ready before validation |
| Connect | service connection result | Connecting / retrying | fake countdown |
| Matchmaking | server queue status | Searching for a match | simulated player count or false timer |
| Ready | scene and session ready | Ready to deploy | hidden mandatory download |
| Failure | error code and recovery action | Specific explanation | generic error alone |

Use a single source of truth for progress. The UI subscribes to the state machine; the state machine consumes real file/network/service events. No animation script may independently increment the bar.

## 3. Progress mathematics and trust

For a byte-based download:

**progress = verified_bytes_received / total_bytes**

Clamp the displayed value to 0–1 and do not count unverified bytes as completed content. If the total is unknown, use indeterminate animation and text status. If the task changes from download to verification, switch label and progress source; do not let the bar jump backwards without explanation.

Do not use elapsed time to manufacture an accurate-looking percent. Do not set an arbitrary 97% ceiling. Do not claim an asset is activated until its checksum and expected files pass. If a download can resume, preserve the completed range and show actual remaining bytes. If storage is insufficient, stop the download and tell the player what can be changed.

## 4. Visual composition system

Every loading illustration starts as a key-art still. Design the still at exact aspect ratio and UI overlay. Establish one dominant subject, one secondary visual path, one low-contrast area for text/progress, controlled background detail, a readable horizon or architectural anchor, and a strong silhouette at phone size.

Avoid using the entire screen as equal-detail noise. A dense image with no visual hierarchy is not premium. The art must have a clear place for the eye to rest.

### Safe zones

Keep the main subject clear of notches, rounded corners, progress, buttons and system bars. Create crops for 16:9, 20:9, 19.5:9 and other supported device formats. Do not stretch a 16:9 render into portrait; recompose or extend the scene intentionally.

Text sits on a quiet region or restrained scrim. Never depend on a tiny drop shadow to preserve legibility over a high-contrast background. Status and percentage must remain readable at low brightness and compressed mobile display quality.

## 5. Art creation pipeline

1. Define mode family and emotional promise.
2. Gather visual references with source and license records.
3. Build a composition board and select one key-art direction.
4. Model or sculpt the hero asset.
5. Build supporting environment that establishes scale and place.
6. Create material cards and test neutral lighting.
7. Light and grade a still.
8. Approve still composition and UI safe zones.
9. Add restrained animation.
10. Design loop seam and transitions.
11. Integrate actual state data.
12. Profile memory, frame time and device startup.
13. Review failure states and reduced-motion fallback.
14. Lock and version final assets.

Do not start by adding particles, lens flares and a progress bar to an unapproved blockout. If the still does not look good, animation only exposes the weakness for longer.

## 6. Mode-specific key art direction

### JibonJatra

Represent life in a neighbourhood rather than a combat map. Use believable street architecture, local transport, shopfronts, vendors, public activity, weather and human gesture. Keep one hero moment: a CNG turning past a tea stall, a shopkeeper raising a shutter, a ferry approach, a market under rain or a football on a school ground.

The art should feel warm but not artificially saturated. Give surfaces their own character: old painted steel, damp stone, plaster, timber, cloth, rubber, glass and food/produce. Signs and posters must use manually proofread Bangla. Keep the frame calm enough for state text.

### Strike Front

Use operator identity and threat composition without generic blue HUD wallpaper. Build a designed foreground weapon/equipment silhouette, midground operator and readable field environment. The weapon must be held properly and the operator must show intention. Lighting can be harder and more contrasty, but hands, face and equipment remain visible.

Avoid fake muzzle flashes, random bullet tracers or perpetual sparks. A single light sweep, fabric movement, breathing, dust disturbance or controlled beacon is sufficient if the still already works.

### Last Stand

The lone-survivor idea needs negative space and an emotionally readable horizon. Use weather, terrain and environmental traces to suggest danger, not dozens of generic props. The operator's posture should communicate isolation and vigilance. A subtle breath or weight shift can create more tension than constant camera shake.

### Greenwake

Greenwake is not required to be a duplicate battle-royale island. It may use a different geographic logic and art scale: delta islands, dense forest, wetlands, industrial shoreline, river port, elevated ruins, coastal settlement, mangrove edge or a route through varied habitats. The map still needs playable boundaries, navigation, landmarks, occlusion planning and performance budgets; there is no unlimited map size just because it is a different mode family.

The loading art should show one distinctive discovery moment. Use a strong terrain silhouette, atmospheric depth, natural material variety, weather, vegetation breakup and scale cues. Do not fill the image with repeated green spheres or generic jungle assets. Different plant species need distinct leaf shape, trunk/branch logic and canopy profile.

### Roadline and Pitchbound

Roadline: show the vehicle at a readable angle, correct wheel contact, road surface, suspension and clear route context. Do not make the car float or use a generic racing template. Pitchbound: show believable stadium scale, goal/field markings, crowd massing and human football posture; no stretched ball or broken anatomy.

## 7. Loop design

A loading loop needs a stable visual composition and motion whose start and end join cleanly. The loop must match position, rotation, speed and direction at the seam. A one-way camera move should not snap back; use a locked hold, hidden match cut or carefully designed reverse cycle.

Possible motion layers:
- background: slow cloud, distant ferry, atmospheric movement;
- environment: river wave, leaves, flag/awning, steam or rain;
- hero subject: breathing, gaze shift, weight transfer or wheel/propeller rotation;
- light: reflected highlight, beacon, sunlight drift;
- interface: truthful progress and restrained accent movement.

Each layer should have its own time scale and phase. If every item oscillates together, the scene looks procedural and artificial.

### Loop tests

1. Inspect first and last frame side by side.
2. Compare object position, rotation and scale at the seam.
3. Compare velocity at the seam; matching position alone is insufficient.
4. Watch at normal speed with no sound.
5. Watch at 0.25x to find pops, clipping and sliding.
6. Watch on the lowest supported device.
7. Confirm motion can be disabled/reduced without hiding information.

## 8. Motion design and timing

Use restrained movement. The player is waiting for a real task; an overactive background competes with status information.

| Motion | Good timing idea | Typical mistake |
|---|---|---|
| Key subject reveal | short anticipation, clear settle | perpetual zoom |
| River/atmosphere | slow continuous movement | repeated wave tile |
| Foliage | wind response with varied phase | identical sine oscillation |
| Character | breath, gaze, small gear lag | full-body bob loop |
| Vehicle | wheel rotation and suspension response | wheel slide or chassis bounce |
| UI progress | exact data binding | decorative fake movement |
| Error state | simplify decorative motion | keep celebrating during failure |

Use animation curves deliberately. Keep a few readable key poses rather than keying every frame. Bezier curves are not automatically cinematic; timing, weight, anticipation and hold are the artistic decisions.

## 9. Transitions between login, loading and lobby

### Login to loading

Carry one line, shape, reflection or sound from the login title into the loading image. A river contour can become the route indicator. A passing vehicle can occlude the shot and reveal the loading still. A focus hand-off can move from operator to selected region. Use one bridge, not three unrelated effects.

### Loading to lobby

When actual world assets are ready, let progress resolve, background motion settle, and the lobby's live environment take over. The player should understand that a new stage has begun. Avoid a full-screen cinematic if the user is ready to act. The hand-off should be interruptible and preserve selection/status.

### Failure and retry

On failure, progress animation should stop and the UI should show the actual issue and recovery path. Use a short transition to a clear error composition. Do not keep the hero scene celebrating while a download has failed.

## 10. Colour, typography and UI

Use consistent functional colours: success, warning, failure, disabled and neutral. Decorative glow must not be confused with status. Use a small typographic scale: family title, primary status, progress value, secondary detail and one/two actions. Do not make the player parse a paragraph while a download is running.

Always provide icon plus text for important states. Avoid tiny text over moving scenery. Design reduced-motion and high-contrast options. The same state must be understandable without colour alone.

## 11. Mobile performance and scene scope

A loading background can be rendered offline to a compressed video or still-plus-small-loop rather than a full live 3D world. This can save memory and shorten startup. Use live 3D only when interactivity is essential. If the player is downloading a district, do not load the entire district geometry just to animate the loading screen.

Measure memory peak, GPU time, CPU time, texture memory, draw calls, cold-start delay, device temperature and battery cost. Use lower-resolution fallback variants when required. Keep fallback art intentionally composed rather than just turning everything to low quality.

Map scale is not unrestricted. Greenwake, MOBA arenas and other modes can have different world layouts, but all must respect device memory, draw-call and frame-time budgets, visibility/occlusion, streaming, navigation, storage and content-production capacity. Godot's import pipeline can generate mesh LODs, but automatic simplification must be reviewed visually; it can be wrong for important silhouettes or skinned forms. References: https://docs.godotengine.org/en/latest/tutorials/3d/mesh_lod.html and https://docs.godotengine.org/en/latest/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.html.

## 12. Data integration contract

The loading UI should consume a state object with, at minimum: state identifier; human-readable status key; progress mode (determinate/indeterminate); completed units and total units when measurable; current item/map identifier; transferred bytes and total bytes for downloads; verification status; retryable/non-retryable failure code; available actions; and last update timestamp.

Never let the background art script create its own download progress. Keep state updates separate from animation. A pause or app-background event should preserve state and resume correctly.

## 13. Test plan

**Functional:** local data complete; partial download; interrupted download/resume; network loss; hash mismatch; insufficient storage; corrupted archive; activation failure; service timeout; offline fallback; user cancels or changes map selection.

**Visual:** UI over dark/bright image areas; every supported aspect ratio; low brightness; compressed video; reduced-motion mode; accessibility text scale; portrait/landscape where supported.

**Performance:** lowest supported device; cold/warm start; background loop during verification; background loop disabled; memory while map assets unpack; transition into lobby; frame pacing after lobby appears.

## 14. Rejection checklist

Reject if progress is fake, state label lies, unavailable action appears active, same art is reused for unrelated modes, loop pops, image has no focal subject, background consumes too much memory, typography is unreadable, or transition delays the player after the task is complete.

A polished loading page is a small piece of authored art sitting on top of a truthful operational system. It must pass both.

## 15. Source references

- Blender 5.2 LTS Manual: https://docs.blender.org/manual/en/latest/
- Blender animation editors and Video Sequence Editor: https://docs.blender.org/manual/en/5.2/animation/animation_editors.html
- Godot 4.4 release notes — texture compression and configurable glTF animation import: https://godotengine.org/releases/4.4/
- Godot mesh LOD: https://docs.godotengine.org/en/latest/tutorials/3d/mesh_lod.html
- Godot 3D scene import configuration: https://docs.godotengine.org/en/latest/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.html
- Poly Haven CC0 license: https://polyhaven.com/license
