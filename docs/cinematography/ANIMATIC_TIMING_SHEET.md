# THE LAST MILE — ANIMATIC TIMING SHEET (M3)

| Field | Value |
|---|---|
| Owner | Agent 1 — Creative Director |
| Version | 1.0 (2026-12-29) |
| Purpose | Station-space blocking and beat timing for the 84.0 s animatic (960×540, 24 fps), so Agent 2 can cut all 12 shots without guessing |
| Source | `SHOT_LIST.md` (canon; no duration, lens or camera move changes here), `world_helper.py` station frame, `STORYBOARD.md` |
| Status | Locked timings = the SHOT_LIST durations (D-005). Any change goes through `SHOT_LIST.md`, `STORYBOARD.md` and `PRODUCTION_STATE.md` together |

## 1. Conventions (use these in every animatic scene)

- **Frame of reference:** `CORRIDOR.point(station, lateral, height)` from `scripts/scene_generation/world_helper.py`. 1 unit = 1 m. Station 0 = S01 start; station 1200 = tunnel portal.
- **Lateral (m):** 0 = road centreline; **+1.75 = right-hand lane centre** (the car's lane, heading toward higher stations); −1.75 = oncoming lane; ±3.5 = edge lines; ±4.25 = asphalt edge; ±5.0 = verge outer edge; forest starts at ±7.5.
- **Height (m):** 0 = asphalt surface at the road centre. Verge/forest floor ≈ −0.05.
- **Camera local frame** (for cameras that ride the car, e.g. S02, S05, S07, S09): fx = right of the car, fy = forward (direction of travel = higher station), fz = up from the road, relative to the car origin (ground under the car centre).
- **Car `VEH_GWAGON_01`:** heading along the road at the lane centre unless a row says otherwise. 30 m/s = 1.25 m per frame. Clean in S01–S07; impact in S08; damaged in S08 (after 0.8 s), S09–S12.
- **Timing notation:** `t` = seconds from the start of the shot; `f` = local frame 0..N−1; `g` = global frame in the film (`SHOT_LIST.md`).
- **Animatic tiers:** S01, S02, S03, S12 use the blockout car (22k tris) or the real G-Class at LOD2; S04–S11 use the blockout car and the COLOSSUS blockout (7.4k tris). The Wanderer is the Grab3D GLB until T-006 passes.

## 2. Shot summary (locked durations)

| Shot | Global frames | Frames | Dur (s) | Lens | Camera stations | Car stations | Creature |
|---|---|---|---|---|---|---|---|
| S01 OPENING_DRIVE | 0001–0192 | 192 | 8.0 | 32 mm | aerial, 0→180 | 40→280 | — |
| S02 THE_BLACK_WAGON | 0193–0312 | 120 | 5.0 | 30 mm | 224.5 (riding car) | 220→370 | — |
| S03 SOMETHING_FOLLOWS | 0313–0480 | 168 | 7.0 | 40 mm | riding with car (locked to road), 265→475 | 265→475 | behind trees 300→460 |
| S04 THE_FOREST_PARTS | 0481–0672 | 192 | 8.0 | 28 mm | static, st. 420, lat +6.2, h 0.4 | 380→500 (passes at 1.2 s) | treeline 445→415 |
| S05 DEBRIS_STORM | 0673–0816 | 144 | 6.0 | 35 mm | riding, rear-right of car | 470→560 | — (shadow only) |
| S06 ROADSIDE_CARNAGE | 0817–0984 | 168 | 7.0 | 45 mm | static, st. 520, lat −5.75, h 1.3 | 520→585 (leaves frame) | verge 560→640 |
| S07 THE_WANDERER | 0985–1128 | 144 | 6.0 | 26 mm | on bonnet, car-local | 640→820 | Wanderer on lane 700→640 |
| S08 IMPACT | 1129–1248 | 120 | 5.0 | 75 mm | static, st. 710, lat +18.0, h 1.1 | 600→790 (impact at st. 710) | Wanderer at st. 710 |
| S09 BLOOD_AND_RAIN | 1249–1440 | 192 | 8.0 | 32 mm | riding, rear-left of car | 720→960 | 735→950 |
| S10 HIGHWAY_BREAKS | 1441–1656 | 216 | 9.0 | 22 mm | static, st. 830, lat −8.25, h 0.5, looks to st. 930 | 630→940 (jump 745→785) | 680→920 |
| S11 THE_LAST_MILE | 1657–1896 | 240 | 10.0 | 30 mm | hillside, st. 1010→1172, lat −18, h 4.0 | 1040→1200 (portal) | 1050→1200 |
| S12 TITLE_CARD | 1897–2016 | 120 | 5.0 | 50 mm | static, st. 1165, lat +4.0, h 1.6 + 0.3 push | in tunnel | eye only |

Car stations assume 30 m/s unless the row in §3 says otherwise. S06's static camera is on the forest-side shoulder; the action runs left to right behind it (camera looks toward stations 560–640).

## 3. Per-shot blocking and beats

### S01_OPENING_DRIVE — frames 0001–0192, 8.0 s

| Element | Start (t 0.0) | End (t 8.0) |
|---|---|---|
| Camera | st. 25, lat +12, h 28, look at car at st. 40 on lane centre | st. 160, lat +6, h 16, tilt 35° down, car at st. 280 |
| Car | st. 40, lane +1.75, 30 m/s | st. 280 (leaves frame right ≈ t 7.2) |

- Move: crane down 28→16 m with 6 m lateral drift (eased in/out); tilt 55°→35°; short hold at the end. Lens 32 mm, f/4, focus at the car.
- Key frame: g 0049 (t 2.0) car under 8% frame width; g 0145 (t 6.0) forest canopy wider than the car; g 0169–0192 (t 7.0–8.0) hold, car out of frame.
- Look: wet road, low fog band 4–10 m, reflector posts every 50 m on both verges, headlight cones in fog.

### S02_THE_BLACK_WAGON — frames 0193–0312, 5.0 s

| Element | Start (t 0.0) | End (t 5.0) |
|---|---|---|
| Camera | car-local (+2.50, +4.50, 0.55), look at car front-right | car-local (+3.00, +1.20, 0.70), pan 25° right as the car pulls ahead |
| Camera arc | slides to car-local (+3.50, 0.00, 0.65) at 90° profile by t 2.4 (f 58), | then eases back to front three-quarter by t 4.2 (f 101) |
| Car | st. 220, lane +1.75, 30 m/s | st. 370 (accelerates to ≈ 35 m/s from t 3.8) |
| Focus rack | front wheel / headlight at t 0.0–1.2 | door and rear quarter at t 1.2–2.6, front again at t 3.8 |

- The current look-dev still (`blender/shots/S02_THE_BLACK_WAGON/lookdev_s02.py`) is frame t 1.0 (g 217) of this arc: camera car-local (+2.60, +4.90, 0.55), look at (−0.40, +0.50, 0.95). Use it as the first-frame reference for the animatic.
- Markers: `ARC_START` f 0, `PROFILE` f 58, `ARC_BACK` f 101, `ACCEL` f 91 (t 3.8), `PAN_RIGHT` f 101–120.
- VFX to stub in the animatic: tire spray sheets (all four wheels), faint fog, rain. No damage.

### S03_SOMETHING_FOLLOWS — frames 0313–0480, 7.0 s

| Element | Start (t 0.0) | End (t 7.0) |
|---|---|---|
| Camera | st. 265+60 = 325, lat +10, h 14, riding at car speed, locked to the road behind the car | st. 475+60 = 535, h 15.5 (1.5 m lift); look back along the road, car lower right |
| Car | st. 265, lane +1.75, 30 m/s | st. 475 (small in frame, tail lights) |
| COLOSSUS | st. 340 behind the treeline on the left (lat −20), hidden | st. 460, shoulders and spines break the canopy at t 6.0 (g 0457), head swings to the road at t 6.6 (g 0471) |

- Beats: t 2.0–4.0 (f 48–96) canopy bends 8–15° in a moving wave; t 3.5 (f 84) first branch cracks; t 6.0 (f 144) back spines through the canopy; t 6.6 (f 158) head down, amber eye glints (two small emissive dots); no full-body reveal.
- Lens 40 mm, f/4, focus at the treeline mid-ground 60–90 m.

### S04_THE_FOREST_PARTS — frames 0481–0672, 8.0 s

| Element | Start (t 0.0) | End (t 8.0) |
|---|---|---|
| Camera | static at st. 420, lat +6.2, h 0.4, looking across the road at the treeline (lat −12) | same; pan right 35° at t 0.3–1.5 to follow the car, back left by t 2.6, tilt up 25° from t 4.0 to 6.5 |
| Car | st. 380, lane +1.75 | passes the camera at t 1.2 (st. 420), exits frame left at t 1.7 (st. 435); tail lights recede to st. 500 |
| COLOSSUS | st. 452, lat −12, hidden in the trees | bursts through the treeline at t 3.0 (st. 446), knuckles down on the verge at st. 432, t 3.2; braces, head lowers t 6.0, pushes off at t 7.2 (leaves frame toward the car) |
| Hero tree `ENV_TREE_PINE_040_Hero` | st. 438, lat −9, 30 m tall, 0.9 m trunk | trunk snaps at 1.5 m at t 4.0 (f 96); upper trunk falls across the road, hits asphalt at t 6.4 (f 154), bounces t 7.0 (f 168), settles t 7.6 |

- Lens 28 mm, f/2.8, focus on the treeline edge 12–30 m.
- Shake: knuckle strike t 3.0–3.4 (f 72–82), tree snap t 4.0–4.8 (f 96–115).

### S05_DEBRIS_STORM — frames 0673–0816, 6.0 s

| Element | Start (t 0.0) | End (t 6.0) |
|---|---|---|
| Camera | car-local (+2.2, −1.4, 0.25), look at the rear door / rear wheel | tracks to t 4.6 (f 110), then decelerates to 0 by t 5.0 and holds; car exits frame right at t 5.3 |
| Car | st. 470, lane +1.75, 30 m/s | st. 650; dip at t 3.0 (suspension −4 cm, roll 2° left), rear quarter slides 6° at t 3.2 and recovers by t 4.0 |

- Lens 35 mm, f/2.8, focus on the rear wheel / door.
- Debris (blockout cubes/spheres are enough for the animatic): stone 12 cm hits the lower door at t 2.4 (f 58); 6–10 small stones t 1.8–4.5; splinter 60 cm plants at t 3.6 (f 86), st. 505, lat +1.2.
- Cast-shadow cue: a broad soft darkening crosses the road at t 2.8–3.4 (the creature passing behind the camera).

### S06_ROADSIDE_CARNAGE — frames 0817–0984, 7.0 s

| Element | Start (t 0.0) | End (t 7.0) |
|---|---|---|
| Camera | static at st. 520, lat −5.75, h 1.3, initial look toward st. 600 (tail lights) | pan right 80° total: follow tail lights t 0–1.0, whip with the creature t 1.5–5.0, ease back 20° left onto the falling pole t 5.0–7.0 |
| Car | st. 540, lane +1.75, 30 m/s | leaves frame right at t 1.5 (st. 585) |
| COLOSSUS | st. 556, lat +9 (forest edge), 34 m/s, enters frame left at t 1.3 | leaves frame right at t 6.6 (st. 640) |

- Verge props (station, lateral): guardrail run st. 558–593, lat +8.2; chevron sign st. 579, lat +7.6; bus-stop shelter st. 590, lat +7.8; power pole 1 st. 603, lat +7.4 (sodium lamp 2700 K at 7.5 m); power pole 2 + transformer st. 615.
- Beats: guardrail sweep t 1.6–2.4 (f 38–58), sparks; sign fold t 2.6 (f 62); shelter roof tear t 3.3 (f 79); pole hit t 4.2 (f 101), transformer arc t 4.3–4.7 (f 103–113, 3–4 pulses); creature ducks the cable t 5.4 (f 130); hand plant on road st. 622, lat +1.0 at t 5.6 (f 134), shake; creature out t 6.6; debris settles by t 7.0.
- Lens 45 mm, f/4, focus on the furniture plane 12–20 m.

### S07_THE_WANDERER — frames 0985–1128, 6.0 s

| Element | Start (t 0.0) | End (t 6.0) |
|---|---|---|
| Camera | car-local (0.0, +3.2, 1.35) at the bonnet / windshield base, look forward along the car centreline, 26 mm | pushes in 0.8 m along the bonnet from t 4.5 to 6.0 (fy +3.2 → +4.0); damped heave ±2 cm |
| Car | st. 640, lane +1.75, 30 m/s | st. 820 |
| Wanderer `CHAR_WANDERER_01` | st. 712, lat +4.6 (right shoulder), hidden in fog | emerges at t 2.0 (st. 672, lat +3.0); limps toward the centre line; at t 3.0 (f 72) head turns to the lights (1.0 s); arms up t 3.8 (f 91); staggers left, stops at st. 648, lat +0.6 at t 4.4; at t 6.0 the car is 7 m from it (55% frame height) |

- Closing speed 30 − 1.1 ≈ 28.9 m/s: distance to the Wanderer at t 2.0 is 45 m, at 4.5 ≈ 15 m, at 6.0 ≈ 7 m. Sizes: 6% of frame height at t 2.2, 30% at 4.5, 55% at 6.0.
- Lens 26 mm, f/2.8, focus on the Wanderer (pull focus from 45 m to 7 m).
- Fog bank starts at st. 680 (≈ 55 m ahead of the car at t 0).

### S08_IMPACT — frames 1129–1248, 5.0 s (0.5× slow motion 0–4.4 s)

| Element | Start (t 0.0) | End (t 5.0) |
|---|---|---|
| Camera | static at st. 710, lat +18.0, h 1.1, looking across the lane at st. 710, lat 0 | locked-off; shake only at t 0.8, 2.4, 3.2 (8 mm, 0.3 s decay) |
| Car | enters at st. 600, lane centre → in slow time reaches the impact point st. 710 at t 0.8 (screen t 0.8 = story t 0.4) | impact at t 0.8; yaw 6° right at t 2.6, recovers by t 4.2; speed dips to 26 m/s, back to 30 at t 4.4; wipers start t 4.4, first sweep t 5.0; exits right ≈ st. 790 |
| Wanderer | st. 710, lane centre +0.3, turned half back to the car, t 0.0 | hit at t 0.8; torso rolls on the bonnet t 1.2–2.2; shoulders and head hit the windshield base t 2.4; slides off the far side t 2.6–3.2; lands on the road behind at st. 716, t 3.2; settles t 3.8 |

- Lens 75 mm, f/2.8, focus on the lane centre at st. 710 (impact point); 0.5 shutter for the slow-motion clarity.
- Markers: `IMPACT` g 1148 (t 0.8, f 19), `GLASS_HIT` g 1187 (t 2.4, f 58), `LAND` g 1206 (t 3.2, f 77), `SPEED_BACK` g 1235 (t 4.4, f 106).
- Note: animatic plays the same 120 frames; slow motion is a time-remap on the action, not on the frame rate.

### S09_BLOOD_AND_RAIN — frames 1249–1440, 8.0 s

| Element | Start (t 0.0) | End (t 8.0) |
|---|---|---|
| Camera | car-local (−2.5, −4.0, 1.6), look forward past the car, 32 mm | lag: distance grows to 5.2 m by t 2.0, then holds; 2° tilt up t 4.0–6.0; handheld sway 1 cm at 0.5 Hz |
| Car | st. 720, lane +1.75, 26 m/s → 32 m/s by t 3.0 | st. 964 |
| COLOSSUS | st. 745 (12 m behind the car at t 1.0), fog only at first | visible from t 1.0–1.5; knuckle-run 33 m/s; reach toward the camera at t 5.6 (forelimb passes 0.8 m left of the lens); head lowers t 6.6, roars t 7.0–8.0; gap grows to 26 m |

- Wipers: one sweep at t 0.6, 2.0, 3.4 (smear across the cracked glass).
- Knuckle-strike shakes at t 3.0, 3.8, 4.6, 5.4, 6.2, 7.0.
- Lens 32 mm, f/2.8, focus on the car's rear glass / tail lights 4–5 m; monster soft at 15–40 m.

### S10_HIGHWAY_BREAKS — frames 1441–1656, 9.0 s

| Element | Start (t 0.0) | End (t 9.0) |
|---|---|---|
| Camera | static at st. 830, lat −8.25 (left shoulder, forest side), h 0.5, looking up the road toward st. 930 | shake at t 2.0 (12 mm), 4.8 (8 mm), 6.8 (10 mm); tilt up 18° from t 7.2 to 8.8 |
| Car | st. 630, lane +1.75, 30 m/s | hits the first slab at st. 745, t 3.6; airborne t 3.6–4.8 (peak 0.6 m at t 4.2, nose up 6°); lands at st. 785, t 4.8; passes the camera at t 5.2–5.6; exits left at st. 940 |
| COLOSSUS | st. 680, lane centre, 60 m behind the car | forelimb slam at st. 770 at t 2.0 (f 48), crack line to the camera; second slam at st. 790 at t 6.8 (f 163); straightens t 7.2–8.8, chest fills the top of frame |

- Rupture zone: st. 745–790 (slabs 8° ramp at st. 745, crater at st. 770–790).
- Lens 22 mm, f/4, focus on the road at st. 845–860.

### S11_THE_LAST_MILE — frames 1657–1896, 10.0 s

| Element | Start (t 0.0) | End (t 10.0) |
|---|---|---|
| Camera | hillside at st. 1010, lat −18, h 4.0, looking at the portal (st. 1200) 70 m ahead | tracks 8 m/s along the hillside to st. 1172 (28 m from the portal) by t 7.5; push-in 6 m t 6.0–9.6; final stop t 9.8; shakes at t 3.4, 6.0, 6.6, 7.2 |
| Car | st. 1040, lane +1.75, 32 m/s | enters the portal at t 4.6 (st. 1200), tail lights hidden t 7.4 |
| COLOSSUS | bursts from the left treeline at st. 1080, t 3.0 | shoulder hits the hillside at st. 1185, t 3.4; forelimb into the portal mouth t 4.6–5.6; rock face breaks t 5.6; pulls the arm back t 5.8, roars; settles half-buried at st. 1190, lat −7 at t 8.8 |

- Portal: st. 1200, opening 11 m × 6 m, tunnel lights every 15 m (2700 K).
- Rockfall: boulders 0.3–2.5 m, 40–60 pieces, t 5.8–8.6; portal sealed t 8.4; dust rolls toward the camera.
- Lens 30 mm, f/4, focus on the portal (28–70 m).

### S12_TITLE_CARD — frames 1897–2016, 5.0 s

| Element | Start (t 0.0) | End (t 5.0) |
|---|---|---|
| Camera | static at st. 1165, lat +4.0, h 1.6, looking at the sealed portal (st. 1200) | 0.3 m push-in over the 5.0 s; no shake |
| Scene | rubble pile across the portal, dawn fog, wet road, last stones at t 0.6 and 1.4 | tail-light seep through the rock gap fades by t 1.5; eye glint blinks once at t 3.6 and stays |
| Title `THE LAST MILE` | title is the only on-screen text (D-016) | fade in t 1.8–2.4, hold to t 4.2, fade out with the frame t 4.2–4.8; fade to black t 4.4–5.0 |

- Lens 50 mm, f/4, focus on the rockfall (35 m).
- Markers (from `blender/shots/S12_TITLE_CARD/shot.json`): `TITLE_IN` g 1940 (f 43, t 1.79), `EYE_BLINK` g 1983 (f 86, t 3.58), `FADE_OUT` g 2003 (f 106, t 4.42). These match the SHOT_LIST beats; no change needed.
- Look-dev need (for the S12 build): the S02 corridor kit now supplies real CC0 firs, wet asphalt, roof-level fog, rain streaks and the film finish; S12 should reuse those. The hand-built portal stays (it is the sealed portal); the portal rockfall, dawn grading and title card are S12-specific.

## 4. What the animatic needs from each asset

| Asset | S01 | S02 | S03 | S04 | S05 | S06 | S07 | S08 | S09 | S10 | S11 | S12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `VEH_GWAGON_01` blockout | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | — |
| `CHAR_COLOSSUS_01` blockout | — | — | ✓ | ✓ | — | ✓ | — | — | ✓ | ✓ | ✓ | eye |
| `CHAR_WANDERER_01` GLB | — | — | — | — | — | — | ✓ | ✓ | — | — | — | — |
| Real firs `ENV_TREE_FIR_01` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | — | — | ✓ | — | ✓ | ✓ |

## 5. Open points for Agent 2

1. **Corridor kit for S12 and the animatic:** the S02 kit (real firs via `corridor_kit.load_fir_meshes`, wet asphalt, fog, rain, `add_film_finish`) is the reference look. Use the blockout tree (`corridor_geom.conifer`) or LOD2 firs in the animatic; the 170k-tri LOD1 firs are for look-dev stills.
2. **S02 is the first animatic shot to cut** (it has a look-dev still and a working camera solve). S12 is already blocked.
3. **T-006 (Wanderer) must pass before S07/S08 can be blocked with the rig.** Until then, use a capsule proxy at 1.75 m for the Wanderer in the animatic.
4. Timing is locked as written. If the animatic review (QG-A) changes a duration or a camera move, update `SHOT_LIST.md`, `STORYBOARD.md` and `PRODUCTION_STATE.md` in the same PR.

*End of animatic timing sheet v1.0.*
