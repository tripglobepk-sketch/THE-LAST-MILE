# THE LAST MILE — SHOT LIST

| Field | Value |
|---|---|
| Version | 1.0 (Foundation, Mission 0) |
| Total planned duration | 84.0 s / 2016 frames / 24 fps |
| Format | 1920 x 1080, 24 fps, Cycles, AgX |
| Shot count | 12 |
| Status | Initial. Durations lock after animatic (Phase P2). |
| Companion docs | `STORYBOARD.md`, `PROJECT_BIBLE.md`, `TECHNICAL_SPECIFICATION.md` |

**How to use this file**

- Every shot is an independent Blender scene, named `SHOT_<Shot ID>` (see
  `TECHNICAL_SPECIFICATION.md`).
- Frame numbers are **global film frames**. Each shot scene keeps its global frame range
  (for example S02 = 193–312). A shot never depends on another shot's `.blend`.
- World positions are **road stations** (st. X = metres along the BLACKPINE CORRIDOR road
  spline from the S01 start). All shots share one world layout.
- "Car" = `VEH_GWAGON_01`. "COLOSSUS" = `CHAR_COLOSSUS_01`. "Wanderer" = `CHAR_WANDERER_01`.
- Render tier: **A** = hero shot, highest sample count and QA effort; **B** = action
  support; **C** = simple / cheaper.

## Summary table

| Shot ID | Name | Frames | Dur | Lens | Road station | Render tier | Priority |
|---|---|---|---|---|---|---|---|
| S01_OPENING_DRIVE | Opening drive | 0001–0192 | 8.0 s | 32 mm | st. 0–180 | B | P1 |
| S02_THE_BLACK_WAGON | The black Wagon | 0193–0312 | 5.0 s | 30 mm | st. 180–260 | A | P1 |
| S03_SOMETHING_FOLLOWS | Something follows | 0313–0480 | 7.0 s | 40 mm | st. 260–420 | B | P1 |
| S04_THE_FOREST_PARTS | The forest parts | 0481–0672 | 8.0 s | 28 mm | st. 380–480 | A | P1 |
| S05_DEBRIS_STORM | Debris storm | 0673–0816 | 6.0 s | 35 mm | st. 470–560 | B | P2 |
| S06_ROADSIDE_CARNAGE | Roadside carnage | 0817–0984 | 7.0 s | 45 mm | st. 560–640 | A | P2 |
| S07_THE_WANDERER | The Wanderer | 0985–1128 | 6.0 s | 26 mm | st. 640–700 | A | P1 |
| S08_IMPACT | Impact (slow motion) | 1129–1248 | 5.0 s | 75 mm | st. 700–720 | A | P1 |
| S09_BLOOD_AND_RAIN | Blood and rain | 1249–1440 | 8.0 s | 32 mm | st. 720–830 | A | P2 |
| S10_HIGHWAY_BREAKS | Highway breaks | 1441–1656 | 9.0 s | 22 mm | st. 830–930 | A | P2 |
| S11_THE_LAST_MILE | The last mile | 1657–1896 | 10.0 s | 30 mm | st. 930–1200 | A | P3 |
| S12_TITLE_CARD | Title card | 1897–2016 | 5.0 s | 50 mm | st. 1200 | C | P3 |

**Priority legend:** P1 = needed for the first full animatic / proof of look. P2 = second
block. P3 = final block. Priority does not change the story order.

---

## S01_OPENING_DRIVE

| Field | Requirement |
|---|---|
| **Shot ID** | S01_OPENING_DRIVE (scene `SHOT_S01_OPENING_DRIVE`, frames 0001–0192, 8.0 s) |
| **Narrative purpose** | Open the film. Establish the isolated forest highway at night, the single moving car, and the feeling of being watched. No monster shown. |
| **Camera position** | Aerial, 28 m above ground at start, descending to 16 m. About 25 m behind and 12 m to the right of the road centreline, above the treetops. Road station 0–180. Lens 32 mm, looking down at the road. |
| **Camera movement** | Crane down (vertical descent with a 6 m lateral drift), tilt from 55° down to 35°. Speed eases in and out. Ends with a short hold as the car leaves frame right. No shake. |
| **Lens suggestion** | 32 mm (35 mm full-frame sensor), f/4, deep focus to the road, slight falloff in near treetops. |
| **Duration** | 8.0 s = 192 frames (global 0001–0192). |
| **Environment** | BLACKPINE CORRIDOR, road stations 0–180. Wet two-lane asphalt curving gently right, forest on both sides, low fog layer at 4–10 m, overcast night sky. One reflector post on each verge every 50 m. No buildings. |
| **Characters and vehicles** | `VEH_GWAGON_01` only, far ahead (under 8% frame width at start), headlights on, no visible driver. |
| **Animation requirements** | Car drives at about 30 m/s along the road spline, wheels spinning, suspension subtle. Headlights on from frame 1. No collision or stunt. Camera path as above. |
| **Lighting requirements** | Overcast night skylight (dim cool blue, about 0.5–1.5 lux equivalent), car headlights (cool white, about 5500 K, visible beam cones in fog), red tail light glow, faint moon-glow patch in cloud. No other light sources. Fog must catch the headlight beams. |
| **VFX requirements** | Volumetric ground fog, light rain streaks (subtle at this distance), headlight glow/bloom, exhaust haze behind the car. No destruction. |
| **Sound requirements** | Low wind, distant forest atmosphere. Engine and tire hiss fade in from 3.5 s and rise to a clear V8 note at the end. One distant, almost subsonic rumble at 6.5 s (foreshadow). |

---

## S02_THE_BLACK_WAGON

| Field | Requirement |
|---|---|
| **Shot ID** | S02_THE_BLACK_WAGON (scene `SHOT_S02_THE_BLACK_WAGON`, frames 0193–0312, 5.0 s) |
| **Narrative purpose** | Hero shot of the vehicle. Sell the black paint, the rain, the speed and the aggression of the machine that carries the film. |
| **Camera position** | Camera car / arm, 0.55 m above the road surface. Starts 4.5 m ahead and 2.5 m to the right of the G-Wagon (front three-quarter), slides to 3.5 m from the driver's side at 90° (profile), then eases back to a front three-quarter as the car pulls ahead. Road station 180–260. Lens 30 mm. |
| **Camera movement** | Continuous tracking at car speed, with smooth lateral slide along an arc around the car. Small road-bump vibration at wheel frequency. The car accelerates away in the last 1.2 s; the camera pans 25° right to hold it, then lets it exit frame. |
| **Lens suggestion** | 30 mm, f/2.8, focus on the front wheel / headlight then rack to the door and rear quarter. Slight wide-angle perspective on the front at the start. |
| **Duration** | 5.0 s = 120 frames (global 0193–0312). |
| **Environment** | BLACKPINE CORRIDOR, station 180–260. Wet asphalt with reflections, light rain, fog, dark conifers passing fast on both sides, reflector posts. |
| **Characters and vehicles** | `VEH_GWAGON_01` clean state (no damage). No driver visible. |
| **Animation requirements** | Car: steady 30 m/s, wheel spin matching distance, suspension heave and small body roll, wipers off. Water spray sheets from all four tires (three visible in profile). Headlights on, no flicker. |
| **Lighting requirements** | Headlights as main motivated key on the fog and the road ahead; tail lights red; cool blue skylight rim on roof and shoulders; road reflections of the headlights in the lower third. Chrome/black trim and rain beads must produce small sharp specular highlights. |
| **VFX requirements** | Tire spray (mist and droplets), rain beads on body panels, water streaks on side glass, lens flare/dirt on the lens (subtle), light fog volumetric. No destruction. |
| **Sound requirements** | Loud V8 engine note with gear-change lift at 3.0 s, rain on the metal roof and glass, tire hiss and spray, one small water splash at 1.4 s. |

---

## S03_SOMETHING_FOLLOWS

| Field | Requirement |
|---|---|
| **Shot ID** | S03_SOMETHING_FOLLOWS (scene `SHOT_S03_SOMETHING_FOLLOWS`, frames 0313–0480, 7.0 s) |
| **Narrative purpose** | Reveal that the car is being hunted, before showing the monster's body. Establish enormous scale using the forest canopy. |
| **Camera position** | Aerial platform, 14 m above ground, about 60 m behind the G-Wagon and 25 m above the road line, looking back along the road (car moves away toward the camera side of the frame / lower right). Road station 260–420. Lens 40 mm. |
| **Camera movement** | Locked-off with respect to the road (travels forward at the car's speed, no pan and no tilt). Slow 1.5 m lift over the 7 s. Slight wind buffeting (under 2 mm equivalent). |
| **Lens suggestion** | 40 mm, f/4, focus at the treeline mid-ground (about 60–90 m), car slightly soft at first, fog deep background. |
| **Duration** | 7.0 s = 168 frames (global 0313–0480). |
| **Environment** | BLACKPINE CORRIDOR, station 260–420. Dense conifer wall on both sides, fog layer between treetops, overcast night, wet road with the car's light trail. |
| **Characters and vehicles** | `VEH_GWAGON_01` (headlights and tail lights visible, small in frame) and `CHAR_COLOSSUS_01` (silhouette only, behind the treeline, then breaking the canopy at 6.0 s). |
| **Animation requirements** | Car drives on at 30 m/s (about 210 m covered). COLOSSUS: tree canopy bends first (2.0–4.0 s, trees lean 8–15° in a moving wave), then the creature moves behind the trees from background left toward the road, rising as it comes. At 6.0 s its shoulders and back spines push through the canopy; at 6.6 s its head swings down toward the road, eyes catch the tail lights. No full-body reveal. |
| **Lighting requirements** | Cool moon-glow skylight on fog and wet canopy, amber eye glints (small emissive, no visible source), tail light red trail as the only warm accent. The canopy gap reveals slightly brighter fog behind the creature (rim/silhouette). Creature surface stays nearly black except specular edges from wet bark ridges. |
| **VFX requirements** | Canopy displacement (tree bend, needle/leaf debris), fog volume disturbed as the creature moves, low sub-bass dust rumble as ground shake (subtle camera vibration), rain, and a pair of faint eye glints with small glow. No blood, no road damage. |
| **Sound requirements** | Distant engine, rain, forest wind. From 2.5 s a sub-bass swell (30–60 Hz) grows. Canopy rustle and branch cracks from 3.5 s. First tree crack at 6.3 s. Low, wide, non-vocal rumble to the cut. |

---

## S04_THE_FOREST_PARTS

| Field | Requirement |
|---|---|
| **Shot ID** | S04_THE_FOREST_PARTS (scene `SHOT_S04_THE_FOREST_PARTS`, frames 0481–0672, 8.0 s) |
| **Narrative purpose** | First full-size look at the COLOSSUS and the first destruction. Show that the forest is an obstacle the creature ignores. |
| **Camera position** | Ground level 0.4 m above the road verge on the right-hand side of the road, 3 m outside the asphalt edge, looking across the road at the forest wall (station 380–480). Lens 28 mm. The car passes left to right in the foreground; the camera pans with it, then stays on the treeline behind. |
| **Camera movement** | Initial pan right (about 35°) following the car as it passes at 1.2 s, then pans back left to the forest edge. Tilt up 25° from 4.0 s to 6.5 s following the creature's rise. Event shake: tree snap (shake 4.0–4.8 s) and first knuckle strike (shake 3.0–3.4 s). |
| **Lens suggestion** | 28 mm, f/2.8, focus on the treeline edge (12–30 m), foreground car briefly passing out of focus at 0.5–1.5 s (acceptable), deep fog behind. |
| **Duration** | 8.0 s = 192 frames (global 0481–0672). |
| **Environment** | BLACKPINE CORRIDOR, station 380–480. Wet asphalt in the foreground, gravel verge, dense conifer wall, forest floor with ferns and fallen trunks, fog between trees, rain. A marked hero tree (`ENV_TREE_PINE_040_Hero`) at the forest edge, 30 m tall, 0.9 m trunk. |
| **Characters and vehicles** | `VEH_GWAGON_01` (passes at 0.3–1.5 s, wet, tail lights on), `CHAR_COLOSSUS_01` (first full reveal, emerging from the treeline). |
| **Animation requirements** | Car passes frame left to right at 30 m/s with spray. Hero tree: trunk snaps at about 1.5 m height at 4.0 s after the creature's shoulder strikes it; upper trunk falls across the road (hinge fall, about 2.4 s, hits road, bounces once, settles). COLOSSUS: bursts through the forest wall at 3.0 s, knuckles down 8–10 m from the camera on the road verge at 3.2 s, body turns to follow the car, right forelimb braces on the ground, head lowers toward the tail lights by 6.0 s, then pushes off forward at 7.2 s. Secondary: needles, bark chunks, moss/lichen fringe sway. |
| **Lighting requirements** | Car headlights sweep the verge as it passes, then the main light is cool night ambience + fog backlight behind the treeline (creature rim-lit). Faint amber eyes. The creature's front must stay readable: use a low-intensity bounce/fill from the wet road (cool) and a soft sodium glint from a distant roadside lamp (optional, station 560 area, not in frame). No unmotivated key light on the creature. |
| **VFX requirements** | Tree snap: splinter burst, falling trunk with secondary branch debris, dust and needle cloud. Footfall: ground dust ring, mud/twig scatter, water splash. Fog turbulence around the creature, breath vapour from the mouth, rain, and small camera shake. Bark chips on the road behind the car. |
| **Sound requirements** | Car whoosh and spray at 0.3–1.5 s. Sub-bass footfall at 3.2 s. Loud trunk crack at 4.0 s, wood splintering, heavy trunk impact on asphalt at 6.4 s, bounce at 7.0 s. Creature's low breath and growl from 5.0 s. Engine receding. |

---

## S05_DEBRIS_STORM

| Field | Requirement |
|---|---|
| **Shot ID** | S05_DEBRIS_STORM (scene `SHOT_S05_DEBRIS_STORM`, frames 0673–0816, 6.0 s) |
| **Narrative purpose** | Put the audience on the road surface. Show the vehicle's suspension, grip and weight through debris impacts. |
| **Camera position** | 0.25 m above the asphalt, 2.2 m from the car's right flank near the rear wheel, at road station 470. Lens 35 mm. Car fills the left two-thirds, road fills the lower third. |
| **Camera movement** | Tracks with the car for 4.6 s at 0.25 m height and 2.2 m distance. Then decelerates smoothly to a stop and lets the car pull out of frame right (4.6–5.6 s). Holds on bouncing stones to 6.0 s. Event shake: rock strike at 2.4 s, suspension dip at 3.0 s; small continuous road vibration. |
| **Lens suggestion** | 35 mm, f/2.8, focus on the rear wheel and door skin, foreground road sharp, passing forest heavily blurred. |
| **Duration** | 6.0 s = 144 frames (global 0673–0816). |
| **Environment** | BLACKPINE CORRIDOR, station 470–560. Wet asphalt with standing-water patches, loose gravel and rock fragments at the verge, forest wall behind, fog, rain. |
| **Characters and vehicles** | `VEH_GWAGON_01` only (visible flank, wheels, lower door, rear quarter). Monster is not in frame (only implied by thrown debris and its shadow across the road as a passing darkening). |
| **Animation requirements** | Car at 30 m/s: wheels rotate correctly, suspension compresses on a dip at 3.0 s (about 4 cm), body roll 2° to the left at 3.2 s (swerve), right rear quarter slides 6° then recovers by 4.0 s. Debris: 1 large stone (about 12 cm) strikes the lower door at 2.4 s and spins away; 6–10 smaller stones hit road and car; one wood splinter (about 60 cm) plants in the asphalt at 3.6 s and vibrates. Car exits frame right at 5.3 s. |
| **Lighting requirements** | Headlight spill from ahead (car body lit from front-right, fading toward the rear), red tail light glow on the road behind the car, cool night sky fill, wet road specular highlights. Debris must catch small specular glints on the wet road. |
| **VFX requirements** | Rigid-body debris (stones, gravel, wood splinters), tire spray and water sheet, suspension water burst, splash and droplets on rock impacts, light fog, rain, small camera shake. No fire, no smoke. |
| **Sound requirements** | Gravel and stone impacts (pitched), metal ping on door strike at 2.4 s, suspension thump at 3.0 s, short tire squeal at 3.2 s, splinter stab at 3.6 s, engine pulling away, bouncing stones settling at the end. |

---

## S06_ROADSIDE_CARNAGE

| Field | Requirement |
|---|---|
| **Shot ID** | S06_ROADSIDE_CARNAGE (scene `SHOT_S06_ROADSIDE_CARNAGE`, frames 0817–0984, 7.0 s) |
| **Narrative purpose** | Escalate the destruction in one continuous sweep. Show scale against human-built objects (guardrail, sign, shelter, power pole). |
| **Camera position** | Static tripod on the far (right) shoulder, 1.3 m high, 1.5 m outside the asphalt edge, at station 520, looking across the road at the bus stop and the forest edge (station 560–640 is behind the camera; the action runs left to right across the frame). Lens 45 mm. |
| **Camera movement** | Pan right about 80° total: first follow the receding tail lights for 1 s, then whip left-to-right with the creature as it passes and sweeps the furniture (1.5–5.0 s), then ease back 20° left to settle on the falling power pole and arcing cable (5.0–7.0 s). Event shake: guardrail hit, sign hit, pole snap, arc flash (light pop). No camera translation. |
| **Lens suggestion** | 45 mm, f/4, focus on the roadside furniture plane (12–20 m), forest and fog soft, car soft in the distance. |
| **Duration** | 7.0 s = 168 frames (global 0817–0984). |
| **Environment** | BLACKPINE CORRIDOR, station 560–640. Right shoulder with a bus-stop shelter (`ENV_SHELTER_01`), sodium lamp on a pole, 'ROUTE 9' marker, a W-beam guardrail run on the forest-side edge (about 35 m), a chevron curve sign, two wooden power poles (`ENV_POLE_01/02`) with a sagging cable and transformer, wet asphalt, forest wall behind. |
| **Characters and vehicles** | `VEH_GWAGON_01` (leaving frame right in the first 1.5 s, tail lights + spray). `CHAR_COLOSSUS_01` (running along the forest edge, left to right, upper-left of frame, right forelimb sweeping the roadside). |
| **Animation requirements** | COLOSSUS: knuckle-run cycle at about 34 m/s along the verge, enters frame left at 1.3 s; right forelimb drags through the guardrail (1.6–2.4 s: posts pull out, rail bends and peels with sparks), strikes the chevron sign (2.6 s: sign folds and spins away), sweeps the shelter roof off (3.3 s: sheet metal panel tears loose and cartwheels), hits the power pole with its shoulder (4.2 s: pole snaps 0.5 m above the ground, top section falls toward the road), transformer pops and arcs at 4.3 s (breaking cable drops, sparks pour down). The creature ducks under the falling cable at 5.4 s, plants a hand on the road at 5.6 s (crack + shake), and pushes on out of frame right at 6.6 s. Debris settles by 7.0 s. |
| **Lighting requirements** | Sodium lamp (about 2000 K, warm amber) as the foreground practical and a motivated top light on the creature's shoulder for the first 4 s; then the lamp is cut when the pole falls and the transformer arc (about 6500 K, very bright, short pulses) becomes the key light on the creature's flank, sparks, wet road and shelter. After the arc, the scene falls back to cool night + tail light glow. Guardrail scrape = orange spark streaks. Fog must glow around the sodium lamp. |
| **VFX requirements** | Guardrail deformation with spark burst (1.6–2.4 s); sign fold and spin; shelter roof panel tear and tumble; pole snap and fall (rigid body with hinge break); transformer arc flash (emissive + point light pulses, 3–4 pulses over 0.4 s), shower of sparks falling and bouncing on wet road; dust and leaf debris; cable whip; rain; camera shake at each event. |
| **Sound requirements** | Guardrail scrape and posts tearing from wet ground, sign clang, shelter metal tear, wood pole crack and fall, transformer buzz and arc pop, sparks sizzling on wet asphalt, heavy knuckle thump at 5.6 s, creature breathing, distant engine. |

---

## S07_THE_WANDERER

| Field | Requirement |
|---|---|
| **Shot ID** | S07_THE_WANDERER (scene `SHOT_S07_THE_WANDERER`, frames 0985–1128, 6.0 s) |
| **Narrative purpose** | Introduce the zombie and the impending collision. Give the audience one beat to see a human face and understand what is about to happen. |
| **Camera position** | On the bonnet, just in front of the windshield base, 1.35 m above the road, looking forward along the car's centreline (slightly left of centre). Road station 640–700. Lens 26 mm. |
| **Camera movement** | Locked to the vehicle with damped suspension motion (vertical heave ±2 cm, tiny pitch shake synced to road noise). No pan. Slow push-in: the camera moves 0.8 m forward along the bonnet line from 4.5 s to 6.0 s. The car's bonnet edge stays at the bottom of frame. |
| **Lens suggestion** | 26 mm, f/2.8, focus on the approaching zombie (about 45 m to 3 m), beams/cones in fog, background road lost in fog. |
| **Duration** | 6.0 s = 144 frames (global 0985–1128). |
| **Environment** | BLACKPINE CORRIDOR, station 640–700. Wet road with centre line, fog bank at about 55 m, forest walls either side (mostly unseen), rain streaks glowing in the headlight cone, wet-road glare. |
| **Characters and vehicles** | `VEH_GWAGON_01` (bonnet edge, wiper blades at rest, headlights on; clean state). `CHAR_WANDERER_01` (single zombie, emerges from the right side of the lane at about 2.0 s, about 45 m ahead, walking with a limp toward the centre line). |
| **Animation requirements** | Car at 30 m/s closing on the road position. Wanderer: shambling walk with right-leg limp (about 1.1 m/s), torso hunched, left arm half-raised. At 3.0 s its head turns toward the headlights (about 1.0 s turn), eyes squint, mouth opens; at 3.8 s it raises both arms to shield its eyes; at 4.4 s it staggers left and stops. No dodge. Scale: 6% of frame height at 2.2 s, about 30% at 4.5 s, about 55% at 6.0 s. |
| **Lighting requirements** | Both headlight beams (cool white, about 5500 K) do all key lighting: back edge of the bonnet lit, road glare, the zombie lit from the front-low as it enters the beam cone. Fog glows inside the beams. A thin cool sky fill so the zombie's silhouette never goes fully black before the light hits it. Rain streaks glint inside the cone. |
| **VFX requirements** | Volumetric headlight cones in fog, rain streaks with motion blur, road mist kicked up by the car, small water droplets on the lens/hood, breath vapour from the zombie. No destruction. |
| **Sound requirements** | Close engine note, rain hissing in the beam, low sub pulse (heartbeat-like, about 50 Hz) from 2.5 s, zombie's wet exhale at 3.2 s, wet shuffling steps at 3.8 s, intake gasp cut at 6.0 s (hard stop). |

---

## S08_IMPACT

| Field | Requirement |
|---|---|
| **Shot ID** | S08_IMPACT (scene `SHOT_S08_IMPACT`, frames 1129–1248, 5.0 s; slow motion 0.5x) |
| **Narrative purpose** | The shock of the film: the zombie impact in slow motion. Show the physical cost of the chase and the title's meaning. |
| **Camera position** | Static 90° profile, 18 m from the lane centreline, 1.1 m above the road, at road station 710. Lens 75 mm. The car travels left to right through the frame. |
| **Camera movement** | Locked-off with event shake only: impact at 0.8 s (slow time), windshield hit at 2.4 s, landing/roll-off at 3.2 s. Shake about 8 mm equivalent, decaying in 0.3 s. No pan, no zoom. |
| **Lens suggestion** | 75 mm, f/2.8, focus on the lane centreline (impact point), background trees/fog compressed and soft; 1/48 shutter look (0.5 shutter) for the slow-motion clarity. |
| **Duration** | 5.0 s = 120 frames (global 1129–1248). Time remap: 0.5x for 0.0–4.4 s (88 frames of screen time = 2.2 s of story time), 1.0x for 4.4–5.0 s. |
| **Environment** | BLACKPINE CORRIDOR, station 700–720. Straight wet asphalt, broken centre line, forest wall and fog background, a reflector post at the left edge, rain. No props in the impact zone (kept clear for readability). |
| **Characters and vehicles** | `VEH_GWAGON_01` (clean before impact; after impact: dented bonnet leading edge, cracked windshield spider pattern, blood on glass and grille, right front indicator cracked). `CHAR_WANDERER_01` (whole body visible; damage/impact shape keys active). |
| **Animation requirements** | Car enters at 30 m/s (15 m/s in slow time) at frame 0. Impact at slow-time 0.8 s: the zombie is two steps into the lane, turning. Body contact, the torso compresses on the grille; pelvis and legs lift; head snaps forward then up; arms fly back over the bonnet. 1.2–2.2 s: torso rolls along the bonnet toward the windshield; arms and one leg trail. 2.4 s: shoulders and head strike the windshield base; glass webs outward (radial + concentric ring crack decal + sparkle); bonnet edge dents 3 cm. 2.6–3.2 s: body slides off to the right side (camera far side, briefly occluded by the car), lands on the road behind, tumbles and settles at 3.8 s. Car: yaw 6° right at 2.6 s, front wheels counter-steer, yaw recovers to 1.5° by 4.2 s; speed dips to about 26 m/s, then returns. Wipers start at 4.4 s, sweep at 5.0 s. |
| **Lighting requirements** | Headlights (cool white) light the zombie from the front as it enters frame, then throw long shadows of the body over the bonnet. Tail lights and brake lights red. Cool blue night fill and backlight from fog. At the moment of impact, a brief low warm flare from the indicator/grille contact. Blood mist is lit from behind by the headlights (red glow). |
| **VFX requirements** | Rigid-body zombie body (ragdoll or hand-keyed + cloth sim on strips), impact deformation, blood mist burst (fine particle spray + hanging droplets in slow motion), blood spray onto bonnet and windshield, glass spider-crack decal (animated reveal, no full shatter), wiper smear decal reveal, loose gravel kicked up from the road at impact, water spray, rain frozen in slow motion. No fire, no explosion. |
| **Sound requirements** | Slow-motion sound design: rain and engine ducked and pitched down, muffled low impact thud at 0.8 s, body roll thumps at 1.4 s and 2.0 s, sharp glass crack at 2.4 s, rising tonal drone from 2.6 s, wiper motor start at 4.4 s; at 4.4 s (speed returns) sound slams back to full level: engine, rain, tire hiss. |

---

## S09_BLOOD_AND_RAIN

| Field | Requirement |
|---|---|
| **Shot ID** | S09_BLOOD_AND_RAIN (scene `SHOT_S09_BLOOD_AND_RAIN`, frames 1249–1440, 8.0 s) |
| **Narrative purpose** | Show the aftermath of the impact and bring the monster onto the road, directly behind the car. Restart the chase at a higher level of danger. |
| **Camera position** | Rear-quarter tracking camera, 4.0 m behind and 2.5 m to the left (driver's side rear) of the G-Wagon, 1.6 m above the road. Road station 720–830. Lens 32 mm, looking forward past the car toward the monster behind it (the monster appears behind the car from the camera's view). |
| **Camera movement** | Tracks the car at its speed with a soft lag: the distance grows from 4.0 m to 5.2 m during 0–2 s as the car accelerates, then holds. Slight handheld-style sway (about 1 cm at 0.5 Hz) plus event shake at every knuckle strike (about 3.0 s, 3.8 s, 4.6 s, 5.4 s, 6.2 s, 7.0 s). No pan, 2° slow tilt up at 4.0–6.0 s as the creature rises. |
| **Lens suggestion** | 32 mm, f/2.8, focus on the car's rear glass / tail lights (4–5 m), monster soft at 15–40 m but readable, fog deep. |
| **Duration** | 8.0 s = 192 frames (global 1249–1440). |
| **Environment** | BLACKPINE CORRIDOR, station 720–830. Wet asphalt, dense forest, fog thickened by tire spray and dust from the creature's footfalls, broken centre line, reflector posts. |
| **Characters and vehicles** | `VEH_GWAGON_01` (damaged state: cracked windshield with spider pattern, blood smear, dented bonnet edge, wipers on). `CHAR_COLOSSUS_01` (full body, running on the road behind the car). |
| **Animation requirements** | Car accelerates from 26 m/s to 32 m/s over 0–3 s, then holds; wheel spin, suspension and body motion; wipers sweep once at 0.6 s, once at 2.0 s, once at 3.4 s (each smear visibly drags red across the cracked glass). COLOSSUS: emerges from the fog at about 1.0 s (0–1.5 s, only the shape), rises on three limbs with its right forelimb reaching forward; knuckle-run cycle at about 33 m/s, each strike matching the ground-shake beats; forelimb reaches toward the camera at 5.6 s and passes about 0.8 m under/left of the lens; head lowers, jaws open at 6.6 s and it roars at 7.0–8.0 s. Gap to the car grows from about 12 m to 26 m. |
| **Lighting requirements** | Tail lights (red) light the spray and the road behind the car. Headlights from the car wash forward and are not visible; their back-spill lights the fog in front of the monster. Cool blue night ambience with a faint brighter fog patch behind the creature (rim/silhouette). At 6.6 s the roar frame has warm amber eye glints and faint breath vapour lit from behind. Blood smears on the glass catch red from the tail lights. |
| **VFX requirements** | Wiper smear (animated decal reveal + droplets), blood on glass, cracked windshield sparkle, tire spray sheets, monster footfall dust and asphalt spall, fog turbulence, breath mist, rain, camera shake, wipers throwing water. No new destruction of the car; light damage carry-over only. |
| **Sound requirements** | Wipers squeaking and smearing (0.6 s, 2.0 s, 3.4 s), engine climbing through two gears, rhythmic knuckle thumps on asphalt (sub-bass with metal rattle), chain/body rattle, air intake of the creature at 6.6 s, full roar at 7.0–8.0 s (cut into S10). |

---

## S10_HIGHWAY_BREAKS

| Field | Requirement |
|---|---|
| **Shot ID** | S10_HIGHWAY_BREAKS (scene `SHOT_S10_HIGHWAY_BREAKS`, frames 1441–1656, 9.0 s) |
| **Narrative purpose** | The largest destruction set-piece. The monster breaks the road itself; the car jumps the rupture. This is the film's proof of believable physics. |
| **Camera position** | Ground-level wide, 0.5 m above the asphalt, 4 m outside the left-hand asphalt edge on the forest-side shoulder, looking back up the road toward the approaching car. Road station 830, looking toward station 930. Lens 22 mm. |
| **Camera movement** | Static. Event shake only: creature's forelimb slam at 2.0 s (strong, 12 mm equivalent, 0.6 s decay), car landing at 4.8 s (8 mm, 0.4 s), second slam at 6.8 s (10 mm, 0.5 s). Final tilt up 18° from 7.2 s to 8.8 s following the dust and the creature's chest. |
| **Lens suggestion** | 22 mm, f/4, focus on the road at station 845–860 (where the car lands), depth of field deep so both the car and the monster stay readable; fog and forest soft in the deep background. |
| **Duration** | 9.0 s = 216 frames (global 1441–1656). |
| **Environment** | BLACKPINE CORRIDOR, station 830–930. Straight stretch of wet two-lane asphalt; forest wall with a rock cut and boulder field behind the treeline on the left (station 880–910); lifting slabs and rubble are generated by the destruction sim; fog lit by headlights; pre-dawn sky not yet visible (still deep night). |
| **Characters and vehicles** | `VEH_GWAGON_01` (car approaches from the background toward the camera, passes the camera side at 5.2–5.6 s, exits frame left/behind; airborne 3.6–4.8 s). `CHAR_COLOSSUS_01` (full body, behind the car, both forelimbs used for the slam). |
| **Animation requirements** | Car: 30 m/s along the lane centre; at 3.6 s hits the first lifted slab (ramp of about 8°), leaves the ground; airborne 3.6–4.8 s (1.2 s of screen time, real time — no time remap), peak wheel clearance 0.6 m at 4.2 s, nose up 6° then level; lands at 4.8 s with suspension bottoming (5 cm), spray burst, rear twitch 4°, recovers by 5.4 s, exits frame left. COLOSSUS: closes from 60 m to 10 m behind the car; at 2.0 s plants both forelimbs (ahead of its body, low), the road cracks in a line from its hands toward the camera and the slabs tilt up; at 6.8 s second slam into the crater; at 7.2–8.8 s it straightens up, chest filling the top of the frame, head lowering toward the camera/after the car. |
| **Lighting requirements** | Headlights (cool white) sweep the road, the slabs and the dust toward the camera as the car approaches. After the car passes, the monster's slam dust is lit from the front by headlight back-spill and from above by cool night skylight; tail lights red on the dust. The second slam reveals the creature's chest lit from below by a faint amber glow (the eye reflection / headlights behind the camera) — keep it subtle and motivated. Fog and dust glow. |
| **VFX requirements** | Road rupture simulation (slabs with thickness, tilt and displacement, cracks with dark depth, rubble pieces 0.1–1.2 m, dust wave, asphalt grit spray), airborne car dust/water trail, landing spray burst, second slam crater dust, boulder and debris arcs with real silhouettes, camera shake, rain continuing. No fire or explosion. |
| **Sound requirements** | Crack line ripping through asphalt (2.0–2.6 s), deep forelimb boom, slabs grinding and collapsing, debris rain on metal and road, muffled engine over the jump, landing thump and suspension clunk at 4.8 s, tire re-grip squeal, second slam and rubble tumble, creature exhale, engine fading left. |

---

## S11_THE_LAST_MILE

| Field | Requirement |
|---|---|
| **Shot ID** | S11_THE_LAST_MILE (scene `SHOT_S11_THE_LAST_MILE`, frames 1657–1896, 10.0 s) |
| **Narrative purpose** | Climax and escape. The car reaches the tunnel; the monster's lunge brings down the hillside and seals the portal. The chase ends. |
| **Camera position** | High wide tracking camera, 4 m above road level, 30 m to the right of the road centreline on the hillside side, about 70 m from the tunnel portal at start. Road station 930–1200 (portal at station 1200). Lens 30 mm. |
| **Camera movement** | Tracks right to left (screen direction) along the hillside for 0–7.5 s at about 8 m/s, moving from 70 m down to about 28 m from the portal, with a slow push-in of 6 m from 6.0 s to 9.6 s. Final stop at 9.8 s. Event shake: hillside impact at 3.4 s (small), rockfall start at 6.0 s (moderate, 0.8 s decay), large boulder landings at 6.6 s and 7.2 s. No pan. |
| **Lens suggestion** | 30 mm, f/4, focus on the portal (28–70 m), deep depth of field, dawn sky and fog soft; the headlights and tail lights must read as small hot points. |
| **Duration** | 10.0 s = 240 frames (global 1657–1896). |
| **Environment** | BLACKPINE CORRIDOR, station 930–1200. The road climbs very slightly toward the tunnel portal cut into a rock hillside (portal opening about 11 m wide x 6 m high, concrete portal frame, black interior with tunnel wall lights at 15 m intervals). Forest thins near the portal, rock face above the portal (for the rockfall), pre-dawn blue-grey sky with fog, light rain, wet road. |
| **Characters and vehicles** | `VEH_GWAGON_01` (damaged, headlights blazing, tail lights red; enters tunnel at 4.6 s, disappears into the dark by 5.2 s; tail lights glow through the dust until 7.4 s, then hidden). `CHAR_COLOSSUS_01` (bursts from the left treeline at 3.0 s, lunges at the portal at 4.6–5.6 s, forelimb driven into the portal mouth, thrown back by the rockfall, ends half-buried at the left edge of the sealed portal, one amber eye visible in the shadow). |
| **Animation requirements** | Car: 32 m/s along the lane centre, small lane correction at 2.0 s, enters the portal at 4.6 s, brake lights flicker in the tunnel at 5.5 s (optional), tail lights occluded by falling rock at 7.4 s. COLOSSUS: gallop with a slight left list at 3.0–3.6 s, shoulder hits the hillside left of the portal at 3.4 s (rock dust); at 4.6 s it plants its right forelimb into the tunnel mouth (forelimb penetrates about 2.5 m, claws scrape the concrete edge); rock face breaks from 5.6 s; at 5.8 s the creature pulls its arm back, roaring; boulders and rubble fall 5.8–8.6 s (rigid body pieces 0.3–2.5 m, about 40–60 significant pieces plus debris particles); portal fully sealed by 8.4 s; dust rises and drifts; creature settles at 8.8 s. |
| **Lighting requirements** | Pre-dawn sky (cool blue-grey, about 10–30 lux equivalent) as soft top/back light on the hillside, road and dust; car headlights and tail lights as the only warm-hot accents; a warm sodium work light inside the tunnel (about 2700 K) that spills out at the portal and is cut off when the rockfall seals it (0.4 s falloff at 6.4 s); dust lit by the dawn sky; the final frame is low-key: pale rock, dark portal shadow, one small amber eye glint. |
| **VFX requirements** | Hillside impact dust, concrete gouge and chips from the forelimb, rock face fracture and collapse (boulders, rubble, rolling stones, dust plumes), portal dust cloud rolling toward the camera, rain, slight lens water, fog in the dawn light, small debris bouncing down the road, tail-light glow through dust. No fire, no explosion, no sparks. |
| **Sound requirements** | Roar at 2.6–3.6 s, engine echoing in the tunnel at 4.6–5.4 s (short), concrete gouge scrape, rock crack and collapse (layered booms, stone impacts, tumbling rubble) from 5.6 s to 8.8 s, dust hiss, last stones at 8.6–9.4 s, dawn wind, rain easing. |

---

## S12_TITLE_CARD

| Field | Requirement |
|---|---|
| **Shot ID** | S12_TITLE_CARD (scene `SHOT_S12_TITLE_CARD`, frames 1897–2016, 5.0 s) |
| **Narrative purpose** | Let the audience breathe. Show the sealed portal in the dawn, place the title, and end on dread. |
| **Camera position** | Static, 1.6 m above the road, 35 m from the sealed portal, 4 m to the right of the road centreline. Road station 1165. Lens 50 mm. |
| **Camera movement** | Locked-off with a very slow push-in of 0.3 m over 5.0 s. No shake. |
| **Lens suggestion** | 50 mm, f/4, focus on the portal rockfall, foreground road and fog soft. |
| **Duration** | 5.0 s = 120 frames (global 1897–2016). |
| **Environment** | BLACKPINE CORRIDOR, station 1165 looking at the sealed portal (station 1200). Rubble pile across the portal, dawn fog drifting, wet road with faint reflection of the sky, faint rain, tail light glow seeping through a gap in the rock (fades by 1.5 s). No creature visible except one amber eye glint in the shadow. |
| **Characters and vehicles** | `VEH_GWAGON_01` (only as a faint red tail light glow through a rock gap at 0.0–1.5 s, then occluded). `CHAR_COLOSSUS_01` (only one small amber eye glint in the portal shadow; optional, must read as an eye, not a lamp). Title overlay `THE LAST MILE`. |
| **Animation requirements** | Dust and fog drift (slow noise-driven movement), last small stones settle (2 stones at 0.6 s and 1.4 s), tail light glow fades at 1.5 s, the eye glint blinks once at 3.6 s and stays visible to the fade. Title: fade in over 0.6 s starting at 1.8 s, hold to 4.2 s, fade out with the frame over 0.6 s. Fade to black 4.4–5.0 s. |
| **Lighting requirements** | Soft pre-dawn sky light on the rockfall and fog (cool blue-grey), dark portal shadow with no tunnel light, faint red seep at the rock gap (0.0–1.5 s), small amber eye glint (about 1800 K, low intensity, very small area). Title in off-white (about 90% white, slight warm bias), legible over the mid-tone rock and fog. |
| **VFX requirements** | Drifting fog and dust, a few falling dust particles, last stone settle, tail light seep glow through dust, title overlay (compositor or final edit; decide in animatic), film fade to black. No blood, no fire. |
| **Sound requirements** | Low wind, dust trickle, last small stones, a low title pulse (about 45 Hz, 1.5 s) at 1.8 s, distant fading roar tail from 3.0 s to 4.6 s, silence at 5.0 s. |

---

## Shot dependencies and production notes

- **Shared world dependency:** all shots use the `MASTER_BLACKPINE_CORRIDOR` world layout and the same asset library. No shot depends on another shot's `.blend`.
- **Continuity anchors:** damage state (S02–S07 clean; S08 impact; S09–S12 damaged), rain (S01–S10), wipers (S09), pre-dawn light (S11–S12).
- **Highest-risk shots (technical):** S08 (ragdoll body + blood + glass), S10 (road rupture + car jump), S11 (rockfall + portal). Prototype these first after the animatic.
- **Lowest-risk shots:** S01, S02, S12.
- **Change control:** duration, lens or camera-move changes must be updated here, in `STORYBOARD.md`, and in `PRODUCTION_STATE.md` in the same pull request.
- Totals: 12 shots, 2016 frames, 84.0 s. Check: 192 + 120 + 168 + 192 + 144 + 168 + 144 + 120 + 192 + 216 + 240 + 120 = 2016.
