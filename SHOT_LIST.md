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
