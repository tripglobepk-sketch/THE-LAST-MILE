# THE LAST MILE — PROJECT BIBLE

| Field | Value |
|---|---|
| Project | THE LAST MILE |
| Genre | Photorealistic creature horror / action |
| Visual target | AAA cinematic realism (feature-film look) |
| Budget | Zero. Free software and free assets only. |
| Final renderer | Blender Cycles (Eevee only for previews and look tests) |
| Target resolution | 1920 x 1080, 16:9 |
| Frame rate | 24 FPS |
| Planned runtime | 84.0 s (2016 frames, 12 shots) — exact duration to lock after the animatic |
| Version | 1.0 (Foundation, Mission 0) |
| Owner | Agent 1 — Creative Director and 3D Production Lead |
| Approver | Agent 1 (creative), Agent 2 (technical) |

> This is a living document. Changes go through a pull request and are logged in `DECISIONS.md`.

---

## 1. Logline

A black Mercedes-Benz G-Wagon races down an empty night highway through a dense forest.
Something ancient and enormous is chasing it. When a lone zombie steps out of the fog into
the headlights, the driver learns that the road is not the only thing that can break.

## 2. Synopsis

The film opens in silence over a black conifer forest at night. A single pair of headlights
cuts a moving tunnel through the fog: a black G-Wagon, running at speed on an isolated
two-lane highway. The forest behind the car bends and parts. A colossal creature breaks
through the treeline and splits the night with a roar. It tears trunks, throws rocks across
the asphalt and sweeps roadside structures into sparks and shrapnel. The G-Wagon swerves
through a storm of timber, stone and metal.

Then the fog ahead moves. A zombie steps into the headlights. The impact is sudden, violent
and almost silent. Blood and rain streak the windshield. The monster does not slow down. Its
forelimb comes down on the highway, and the road itself breaks open in a wave of asphalt and
rock. The G-Wagon hits the rupture, goes airborne, lands and keeps going. Ahead, a tunnel
mouth in the hillside is lit by the first grey light of dawn. The monster lunges. The car
clears the portal. Rock seals the entrance behind it, and the last thing the darkness gives
back is one long, fading roar.

Title: **THE LAST MILE**.

## 3. Genre, tone and audience

- **Genre:** creature horror with sustained action and chase tension. One brief, brutal
  shock (the zombie impact).
- **Tone:** serious, grounded, relentless. The film never winks at the audience. No comedy,
  no stylized "video game" lighting, no exaggerated blood comedy.
- **Audience:** viewers who judge CGI by photoreal standards (film fans, VFX artists,
  Blender community). The film must survive comparison with live-action night chase
  footage at 1080p.
- **Rating target:** strong horror violence, blood, peril. No language, no sexual content.

## 4. The AAA look on a zero budget

"AAA cinematic realism" means the audience cannot name what is fake: believable scale,
correct physics, coherent light, and surfaces with real micro-detail. It does not mean
unlimited detail. It means controlled detail where the camera looks, and a camera that
never shows more than the production can finish.

Six rules make this achievable for free:

1. **Truthful light.** One motivated key source per shot (headlights, moonlight, sodium
   lamp, pre-dawn sky). Every other light is fill or bounce with a reason.
2. **Wet-night contrast.** Low-key night, deep blacks, hot headlights, cold blue fog, warm
   amber practicals. Small bright areas against large dark areas read as "filmic".
3. **Limited staging.** The monster is shown in fragments, silhouettes, shadow and smoke
   until its full reveal. Scale comes from the car and the trees, not from showing every
   detail of the creature.
4. **Real motion.** Suspension, body roll, tire slip, camera shake, debris arcs and weight
   follow physics. Slow motion is used once (S08) and only where it carries weight.
5. **Camera discipline.** Every shot follows the 180-degree line and the 30-degree rule
   where it applies. No drift. No unexplained zooms. No unmotivated cuts.
6. **Finish, then hide.** Every frame the camera sees is finished. If a shot cannot be
   finished at the required quality, the shot design is simplified before animation starts.

### Non-goals

- No daytime scenes, no city scenes, no additional characters.
- No photoreal human face close-ups (the driver is never shown).
- No licensed music. Score is original or CC0/CC-BY.
- No paid assets, paid render farms, paid stock footage or paid plugins.

## 5. Story structure

| Beat | Shots | Function |
|---|---|---|
| Act 1 — The Run | S01–S03 | Establish isolation, speed, and the presence behind the car |
| Act 2 — The Monster | S04–S06 | Reveal scale and power through escalating destruction |
| Act 3 — The Shock | S07–S08 | The zombie appears; the impact; the title takes its meaning |
| Act 4 — The Breaking Road | S09–S10 | Relentless pursuit and the largest destruction set-piece |
| Act 5 — The Last Mile | S11–S12 | Escape through the tunnel; title and lingering dread |

### Beat sheet

1. **Opening (S01 / 8 s):** aerial crane descends through fog and treetops. The highway
   appears. One car. No other traffic. The sound of the engine arrives late.
2. **Hero shot (S02 / 5 s):** low front three-quarter tracking. The G-Wagon fills the
   frame: black paint, rain beading, headlights burning through fog.
3. **The presence (S03 / 7 s):** high wide from above the road. The treeline behind the car
   bends, then bursts. A shape taller than the trees breaks through the canopy.
4. **First contact (S04 / 8 s):** roadside low angle. The creature emerges from the forest
   edge. A trunk snaps and falls across the road behind the car.
5. **Debris (S05 / 6 s):** wheel level, close. Rock and splinters strike the road and the
   car's flank. The suspension compresses. The car swerves and corrects.
6. **Roadside carnage (S06 / 7 s):** guardrail, warning sign, bus shelter and a power pole
   are swept away in one strike. Sparks and a transformer flash throw hard rim light.
7. **The Wanderer (S07 / 6 s):** over-the-bonnet view. A zombie shambles out of the fog
   into the headlights, turns its head toward the light. Too close. Too late.
8. **Impact (S08 / 5 s, slowed):** profile at the moment of contact. The body strikes the
   grille and bonnet, rolls into the windshield. Glass webs. Blood and rain mist the air.
   The G-Wagon yaws and holds the road.
9. **Aftermath (S09 / 8 s):** rear-quarter tracking. Blood streaks the glass; wipers smear
   it. The monster rises out of the smoke behind the car, over the road. The G-Wagon pulls
   away.
10. **The highway breaks (S10 / 9 s):** wide low angle. The creature's forelimb hits the
    asphalt. The road lifts in slabs and cracks. The G-Wagon hits the rupture, goes
    airborne, lands hard and drives on.
11. **The last mile (S11 / 10 s):** high-speed wide. A tunnel mouth ahead, first grey dawn.
    The creature lunges and closes. The G-Wagon dives into the tunnel. Rock falls and seals
    the portal. The creature's forelimb is caught at the edge (or its shape fills the
    opening for one instant).
12. **Title (S12 / 5 s):** static wide on the settling dust and rockfall, red tail lights
    gone, blue pre-dawn fog drifting. Title fades in. Roar tail under black.

## 6. Cast

### 6.1 The WAGON — hero vehicle

- **Story fact:** a black Mercedes-Benz G-Wagon (W463-style, "G63"-like stance), model year
  not stated.
- **Dimensions (measured on the imported real model, D-028):** length 4.87 m, body width
  1.97 m, 2.29 m over the mirrors, height 2.01 m (roof rails), wheelbase 2.91 m, mass
  about 2.5 t, tire diameter about 0.80 m. (The Mission 0 estimate "1.98 m with mirrors,
  1.97 m high" did not match the real vehicle; corrected here.)
- **Visual requirements:** glossy black metallic paint with clear coat, rain beading,
  visible panel gaps, real glass with interior darkness behind it, working LED headlights
  (cool white, about 5500 K), amber indicators, red tail lights, chrome/black trim, roof
  rails, mud and road spray on the lower body.
- **Functional requirements:** separate wheels (spin, steer, suspension travel), body
  (pitch, roll, heave), doors and mirrors (rigid, no opening needed), wipers (S09),
  headlights and tail lights (emissive with real light output), brake lights, damaged
  states (S08–S11: cracked windshield, dented bonnet edge, blood and tissue on the front).
- **Driver:** never clearly shown. Dark tinted glass. A silhouette is acceptable only if
  it reads as a real person in motion. Default: no visible driver (Decision D-006).

### 6.2 THE COLOSSUS — the monster

- **Working name:** THE COLOSSUS (final name to be confirmed; "The Pursuer" is the
  alternative).
- **Story fact:** an ancient, unknown land creature that lives in the Blackpine forest.
- **Design intent:** original creature. Not a copy of any existing franchise monster.
  It should read as a natural predator adapted to dense forest: massive shoulders and
  forelimbs, a small head set low between the shoulders, a hunched knuckle-walking gait,
  and a hide of charcoal-grey skin overgrown with bark, moss and pale lichen. Branch-like
  bone ridges rise from its back and shoulders, and spine ridges catch the fog. Eyes are
  small, deep-set and faintly amber; it sees headlights, not the camera.
- **Scale:** about 16–18 m at the shoulder, 22–26 m standing on hind legs, forelimb reach
  about 12 m, track width about 7 m. It must feel bigger than the road and slower than it
  actually is: at a full gallop it closes about 30 km/h on the car.
- **Motion vocabulary:** knuckle-run with heavy shoulder roll; one-armed reach sweeps
  (S06, S09); two-fist ground slam (S10); lunging body check into the hillside (S11);
  continuous subsonic vocal rumble with one full roar (S03 tail / S12 trail).
- **Rig and animation requirements:** full body rig with deformation test poses; hand/key
  animation or procedural locomotion on a spline; secondary motion for moss/branch fringe;
  baked per-frame at 24 fps.
- **Asset strategy:** no verified free AAA monster asset exists at foundation time. The
  primary plan is an original creature built in-house from a scripted base mesh, sculpt
  refinement and procedural PBR materials (see `ASSET_MANIFEST.md`). Agent 2 owns the
  technical build; Agent 1 owns design approval.

### 6.3 THE WANDERER — the zombie

- **Story fact:** a single infected adult, recently turned, wandering the highway.
- **Design intent:** grounded, sad and frightening. Not a sprinting action zombie. It walks
  with a limp, arms loose, head tilted. In the headlights it turns toward the light one
  beat before the impact. Torn rain-soaked jacket, pale grey skin with mottled bruising,
  wet hair, dark eye sockets. Roughly 1.75 m tall.
- **Screen time:** S07 (full figure, 6 s) and S08 (impact, 5 s, slow motion). After S08 it
  is present as blood and tissue on the vehicle only.
- **Requirements:** humanoid rig with IK-ready limbs, walk and flinch/turn actions,
  damage/impact shape keys (torso compression, head snap), tearable cloth (rigid strips
  acceptable) and blood FX. Deformation must hold at close range in slow motion.
- **Asset strategy:** candidates exist (CC0 and CC-BY, listed in `ASSET_MANIFEST.md`). All
  are stylized or game-grade and must be restyled (skin shader, wet cloth, materials) to
  pass photoreal quality control.

### 6.4 THE FOREST — the antagonist's body

The forest is not background. It is the monster's arena and the main source of scale
cues: trees 25–40 m tall, trunks 0.5–1.2 m across, dense undergrowth, fog between trunks.
Every tree that breaks must break like wood: splinters, hinge, fall under gravity, hit the
road and slide.

## 7. World and environment specification

### 7.1 Location: BLACKPINE CORRIDOR (fictional)

An isolated two-lane mountain highway (in-world route marker "9") cut through old-growth
conifer forest. No settlements, no other vehicles, no street lighting except one failed
sodium lamp near the roadside stop, one roadside shelter and a tunnel portal at the end.

### 7.2 Road

- Two lanes, total paved width about 9.0 m (two 3.5 m lanes + 1.0 m shoulders), plus gravel
  margin.
- Route: a continuous spline of about 1.3 km with three gentle curves and one short
  straight at the tunnel approach. Slight longitudinal grade (max 3%).
- Surface: wet asphalt, standing water in patches, worn lane markings (single broken white
  centre line, solid white edge lines), cracks, patched repairs, gravel at the edges.
- Roadside furniture: W-beam guardrail on the forest side in the S06 zone, chevron curve
  sign, a "ROUTE 9" mile marker, one bus-shelter style stop with a sodium lamp, two wooden
  power poles with a sagging cable, reflector posts.
- End: a concrete tunnel portal cut into the hillside (portal opening about 11 m wide ×
  6 m high), with rock above it for the S11 rockfall.

### 7.3 Forest

- Tall conifer stands (pine/spruce/fir mix) on both sides, denser on the forest-side bank.
- Ground cover: wet forest floor, ferns, low brush, fallen logs, mossy boulders.
- A rock cut and boulder field behind the treeline in the S10 zone (source of boulders and
  road rubble).

### 7.4 Weather, time and atmosphere

- **Time:** deep night (S01–S10), turning to pre-dawn (S11–S12).
- **Weather:** light rain, wet surfaces, low ground fog; mist thickens with distance.
- **Atmosphere:** visible headlight beams in fog, volumetric haze around lights, exhaust
  and tire spray behind the car, dust and smoke after destruction beats.
- **Sky:** moonless, overcast. Light comes from the car, roadside practicals, the monster's
  slight backlight from sky openings, and finally the cold blue-violet dawn horizon.

## 8. Cinematography

### 8.1 Visual references (style only — no assets or shots are copied)

- **Night chase realism:** *Children of Men* (car escape sequence), *Nightcrawler*
  (night highway photography).
- **Monster scale in weather:** *Jurassic Park* / *The Lost World* (T-rex in rain, trailer
  sequence), *Godzilla Minus One* (scale, night city, human foreground).
- **Car-mounted horror:** *Hereditary* (night driving dread), *Nocturnal Animals*
  (opening credits), *The Shining* (night road isolation) — for mood and pacing.
- **Action destruction grammar:** *Mad Max: Fury Road* (tracking shots, readable debris).
- **Creature photography:** *The Revenant* (naturalism), *King Kong* (2005, forest
  pursuit) — for weight and forest scale.

### 8.2 Color script

| Section | Base | Key light | Accent | Contrast |
|---|---|---|---|---|
| S01–S03 | Blue-black night, cold fog | Headlights (cool white), moon fill | Amber indicators | Very low key, hot practicals |
| S04–S06 | Cold blue-green forest | Headlights, sodium lamp | Orange sparks, blue-white transformer arc | Hard rim, deep shadow |
| S07–S08 | Desaturated grey-blue | Headlights (the zombie is lit only by them) | Red blood, red tail lights | Sudden exposure, then slow-motion clarity |
| S09–S10 | Dark neutral night, smoke grey | Headlights, dust bounce | Red tail lights, orange spark trail | High contrast, smoke layering |
| S11–S12 | Blue-grey pre-dawn | Dawn sky (cool, soft), tunnel warm work light | Red tail lights, title white | Lifted shadows, calm after violence |

Grading: AgX view transform, Medium High Contrast look; slight desaturation in the forest
scenes; no teal-and-orange cliché; blacks never crushed to zero; highlights roll off.

### 8.3 Lens language

- **Wide lenses (18–28 mm):** establishing and scale shots (S01, S03, S10, S11). Use
  distortion sparingly; keep verticals controlled in aerials.
- **Normal (35–50 mm):** hero vehicle, roadside views, most action (S02, S04–S07, S09, S12).
- **Long (70–100 mm):** compression and threat (S03 telephoto option on the monster,
  S08 profile impact, S11 monster close-up insert if scheduled).
- **Macro (100 mm):** optional insert for rain on paint, blood on glass (final decision in
  animatic).
- **Aperture:** f/2.8–f/4 look for night scenes (shallow DOF on subject, background
  falloff); deep focus for scale shots. All bokeh computed in Cycles.
- **Shutter:** 180 degrees (0.5) as the default; 0.3–0.4 on impact frames for sharper
  debris; S08 is slowed in time, not by shutter tricks.
- **Format:** 16:9 at 1920×1080. No letterbox bars. No on-screen HUD or overlays except the
  title card in S12.

### 8.4 Editing rhythm

- Act 1 uses longer holds (8, 5, 7 s): let the audience study the night.
- Act 2 accelerates (8, 6, 7 s with more cuts inside).
- S08 is a single held slow-motion shot: the film stops, then restarts.
- S09–S10 build again. S11 holds one long 10 s shot to release the tension. S12 holds 5 s
  on the aftermath.

## 9. Sound direction (final mix to be produced in a later phase)

- **Bed:** rain on metal and asphalt, engine note (G-Wagon V8, low and throaty), tire hiss,
  forest wind.
- **Monster:** sub-bass rumble (below 60 Hz), wood cracks, deep inhale, one full roar
  (S03 tail and S12).
- **Destruction:** wood snap and crunch, rock impacts, guardrail scrape, sheet-metal crash,
  transformer arc buzz, asphalt crack, rockfall.
- **Impact (S08):** low thud, glass crack, sudden drop in engine and rain level, rising
  low tone, then sound slams back in at the cut to S09.
- **Music:** restrained original score or CC0/CC-BY music. Low drone and single sustained
  strings for tension; one percussive hit at S10; near-silence in S12 before a final low
  pulse under the title.
- **Mix targets:** stereo (final), loudness about −16 LUFS integrated for web delivery,
  true-peak −1 dBTP. Dialogue: none.

## 10. Asset requirements (summary; details in `ASSET_MANIFEST.md`)

| Group | Required for | Minimum quality | Source rule |
|---|---|---|---|
| G-Wagon | All shots | Correct proportions, separate wheels, clean topology for body deformation, PBR paint/glass/trim | Free, CC-BY/CC0; restyled in-house |
| Monster | S03–S06, S09–S11 (and S12 silhouette) | Original design, 500k–2M tris for hero frames, rig with 60+ bones, procedural/PBR hide materials | Built in-house (base mesh + sculpt), no paid assets |
| Zombie | S07–S08 | Humanoid, rigged, realistic proportions, skin and cloth shaders at close range | Free CC0/CC-BY; restyled to photoreal |
| Forest and terrain | All shots | Instanced conifers, undergrowth, forest floor, rock cut, tunnel hillside | Free models (Poly Haven CC0) + procedural |
| Trees and rocks (destructible) | S04–S06, S10–S11 | Fracturable trunks and boulders with interior wood/stone detail | Procedural + CC0 |
| Highway | All shots | 1.3 km spline road, wet asphalt, markings, roadside props | Built in-house + Poly Haven textures |
| Textures | All | 2K minimum for visible surfaces, 4K for road and vehicle hero close-ups; PBR (albedo, roughness, normal, AO, height) | Poly Haven / ambientCG CC0 |
| Decals | S06, S08–S10 | Blood, impact cracks, tire marks, road damage | CC0 or authored in-house |
| HDRIs | Lighting and reflections | Night forest/overcast sky; pre-dawn sky | Poly Haven CC0 |
| Audio | All shots | 48 kHz WAV, clean loops, no clipping | CC0/CC-BY (Freesound, etc.) |

## 11. Physics and destruction requirements

- **Vehicle:** mass about 2,500 kg; tires grip wet asphalt; visible suspension travel over
  debris; swerve with body roll and recovery; S10 jump: about 0.4 s airborne, 0.5–0.8 m
  maximum wheel clearance, hard landing with suspension bottoming and camera shake.
- **Monster:** every footfall or knuckle strike shifts the ground and the camera; trees snap
  at a hinge point, leave a splintered stump, and fall as rigid segments with secondary
  debris.
- **Road rupture (S10):** slabs tilt and lift from a crack line; rubble pieces 0.1–1.2 m;
  dust and asphalt grit spray; no floating pieces, no interpenetration with the car.
- **Zombie impact (S08):** an 80 kg body meets the front of a 2.5 t vehicle at about
  30 m/s. The result is a violent deflection, not a clean pass-through: body lifted, rolled
  over the bonnet and into the windshield base, blood mist and spray, glass crack, vehicle
  yaw of 5–8 degrees. The zombie does not survive; the vehicle keeps moving.
- **Rigid body and particle simulations are baked** and deterministic (fixed seed). No
  unbaked simulation is allowed in a final render.

## 12. Continuity rules

1. The road, forest and props are one world ("BLACKPINE CORRIDOR") with fixed road
   stations (see `SHOT_LIST.md`). All shots use the same world coordinates.
2. Screen direction: the G-Wagon always travels screen-left to right, or toward camera on
   the same side of the road. The monster stays behind it until S09, when it appears in
   the car's rear-view direction (screen right to left offset allowed as established by S07).
3. The zombie is on the centre/right of the lane as the car approaches, in the fog, 250 m
   after the roadside stop.
4. Damage states: clean (S01–S07), blood + cracked windshield (S08–S11), dirt and spray
   increasing through the film. Damage never decreases.
5. Rain is continuous through S01–S10. Fog thickens in S09–S10 from smoke and dust. S11
   transitions to lighter rain and pre-dawn haze.
6. Headlights are always on from S01 to S12 (tail lights visible in S12).

## 13. Definition of done for the film

THE LAST MILE is done when:

1. All 12 shots render at 1920×1080 / 24 fps / Cycles and are assembled into one continuous
   84 s film with sound.
2. Every shot passes `QUALITY_STANDARDS.md` (both Agent 1 and Agent 2 sign off).
3. A full-frame inspection of the final master is complete: no missing textures, no
   floating objects, no broken frames, no visible repetition, no obvious continuity error.
4. The repository contains all scripts, manifests and docs needed to rebuild the film from
   scratch on free infrastructure.

---

*End of Project Bible v1.0.*
