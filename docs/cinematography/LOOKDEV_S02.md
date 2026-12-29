# S02 — "THE BLACK WAGON" LOOK-DEVELOPMENT REPORT

| Field | Value |
|---|---|
| Owner | Agent 1 — Creative Director |
| Date (UTC) | 2026-12-29 (v1.1: photoreal pass, session 5 — see §7) |
| Shot | S02 THE BLACK WAGON — 150–290 m road, camera station 220, 7.0 s, 168 frames (f.169–336) |
| Scene script | `blender/shots/S02_THE_BLACK_WAGON/lookdev_s02.py` |
| Kit | `blender/environment/corridor_kit/corridor_kit.py` (facade over `corridor_base.py`, `corridor_geom.py`, `corridor_fx.py`, `corridor_trees.py`) |
| Vehicle | `VEH_GWAGON_01` — **real G-Class model** (`blender/vehicle/gwagon/gwagon_real.py`, D-028) |
| Gate status | **Look-dev only. QG-C is not passed.** No shot `.blend` is built by the film pipeline yet. Current realism reference: `build/shots/previews/S02_photoreal_1080p_r2.png` (1920×1080, 48 spp, local only) |

---

## 1. What this scene is

A single still frame that proves the S02 look on the Agent 1 VM: a wet two-lane
road through the Blackpine forest at night, in rain and fog, a black G-Class
coming at the camera with its headlights on, the forest wall behind, a cloud
glow in the sky. It is a **reference picture** for the M5 look-dev target and
for Agent 2's pipeline, not a deliverable frame of the film.

## 2. Scene contents (build: 155 objects in session 3; 174 objects in the photoreal pass)

| Element | How it is made |
|---|---|
| Road | 140 m ribbon (station 150–290 m) placed with `scripts/scene_generation/world_helper.py` (`CORRIDOR.world`), lane markings, gravel verges, 4 reflector posts (stations 200 and 250) |
| Wet asphalt | Poly Haven `asphalt_02` 2K maps (diffuse, normal GL, roughness; AO and displacement downloaded but not wired yet) under a procedural puddle mask (large-scale noise → roughness and normal flattening, darker diffuse) |
| Forest | **Real Poly Haven `fir_tree_01` (CC0) instances** (`forest_strip` replaced by `corridor_trees.real_forest_strip`, D-036); procedural conifers (`forest_strip`) kept as fallback |
| Fog and air | World volume fog (density 0.0050 in the photoreal pass, cold blue-grey), plus rain: one static mesh of 1,400 streak cards around the car front (no animation yet) |
| Sky | Cloud glow: large cold area light high above the car (2600 W, 12 m), a faint moon rim (sun 2.0) and a soft cool sky-fill area light from the camera side (90 W) |
| Car | Real G-Class: body, dark glass, rubber, rims, headlight LED lens discs, tail lights; placed at station 220, lateral +1.75 m, heading along the road |
| Headlights | Two spot lights at the lamp anchors (±0.45, 2.30, 1.00) local — 750 W, 68° cone, blend 0.85, aimed down the road toward the camera side; emitted glow from the LED lens discs (strength 7). Tail: two red point lights, 30 W |
| Camera | 30 mm, f/2.8, local (2.60, 4.90, 0.55) looking at (−0.40, 0.50, 0.95) — 0.55 m off the deck, car front-right in frame, car body on the left third, headlights on the right third; focus at 2.3 m ahead of the car centre |
| Colour | AgX view transform, exposure 0.95; compositor: tight BLOOM (threshold 2.0, size 4, mix −0.78), faint FOG_GLOW, lens dispersion 0.012, distortion −0.010, vignette 0.30, grain 0.06 (`add_film_finish`, D-037) |

## 3. Iteration record (640×360, 24 spp unless noted, Cycles CPU, 2 vCPU)

| Run | Car | Change | Result (seen in the PNG) | Time |
|---|---|---|---|---|
| r1 | blockout | first pass | **Rejected** — exposure 1.25 + fog too dense, frame blown out, car lost | — |
| r2 | blockout | lower exposure/fog | **Good night mood** — black car, wet road, rain, forest | 25.6 s (480×270, 16 spp) |
| r3 | blockout | colour and light balance | **Accepted look reference for the blockout** | 82.7 s |
| r5 | real model | real car wired in, emissive lens discs at strength 60, bloom −0.25 | **Rejected** — headlight bloom is a white blob that hides the grille and bonnet | 64.3 s |
| r6 | real model | lens emission 16, bloom −0.60, exposure 1.05, fog 0.0055, headlight 420 W | **Accepted look-dev frame** — real G-Class body, spare-wheel line, roof rails, mirrors, rims visible; two round lamp cores with soft halos; rain streaks; wet reflections; red tail-light spill bottom left; forest and cloud sheen behind | 60.9 s |
| HD | real model | r6 settings at 1920×1080, 32 spp | **Accepted as the S02 look-dev reference (superseded by §7).** At 1080p the car holds up (grille slats, spare-wheel line, rims, mirror, roof rails, door reflections). **Defect seen:** the procedural conifers read as large low-poly facets behind the car — the first tree row must use the Poly Haven firs. Lamp halos still large | 741.1 s (12 min 21 s) |

Image quality notes from viewing r6 and the 1080p frame:
- The car reads as a real G-Class: gloss black paint, hard reflections on the
  doors and bonnet, visible grille slats, round lamps, dark glass.
- The lamp halos are still large (bloom size 6). If the final frame is too
  hazy, lower the bloom mix to −0.7 or the lens emission to 12.
- The cloud glow behind the trees is faint but gives separation to the forest
  wall; good.
- Rain streaks are visible against the dark trees; none cross the car body
  where they would read as scratches.
- At 1080p the trees behind the car are clearly faceted (tiered cones with 14
  segments). This is the main visual defect of the frame.

## 4. Known limitations (honest list — session 3 frame)

1. **Fog is a volume but the forest is cards/cones.** The trees in frame are
   procedural conifers, not the Poly Haven photoreal firs. Fix: use the downloaded Poly Haven scots pine and sapling for the first row. **(Fixed in §7, D-036.)**
2. **Wet road is one material, no standing water sheen in the ruts.** Fine at
   S02's angle; check at 1080p.
3. **Headlight glare is partly compositor bloom.** It is not a physical lens
   model. It is acceptable for the look, but the lamp core is an added disc
   with its own emission — if the bloom is reduced too far, the visible lamp
   source is still real.
4. **No car motion blur** in this still (single frame, no frame timing).
5. **No spray from the tires** yet.
6. **Rain is a static mesh** (no falling animation, no per-streak motion blur).
7. **Model limits** — print facets, no interior, heuristic glass boundary
   (see `docs/asset_research/GWAGON_REAL_MODEL.md` §6).
8. **This is Agent 1's look-dev script, not the shot build.** The shot
   `.blend` for S02 must be produced by Agent 2's `blender/shots/.../build.py`
   pipeline (T-015) and pass `validate_blend.py`.

## 5. Measured render cost on the Agent 1 VM (2 vCPU, Cycles CPU, no GPU)

| Resolution | Samples | Time | Notes |
|---|---|---|---|
| 480×270 | 16 | 25.6 s | blockout car |
| 640×360 | 24 | 60.9 s | real car, r6 |
| 1920×1080 | 32 | 741.1 s (12 min 21 s) | real car, HD |
| 960×540 | 24 | 108–114 s | photoreal pass (real firs) |
| 1920×1080 | 32 / 48 | 610.6 s / 837.9 s | photoreal pass r1 / r2 |

Scaling check: 1920×1080 has 9× the pixels of 640×360 and 32/24 samples, so a
pixel-proportional estimate is about 730 s; measured 741 s. On this VM a
single look-dev frame with the 417k-tri car and 140 m of forest costs about
6–7 min at 1080p / 16 spp and about 12 min at 32 spp. That is **not** a
production estimate — the film build will use instancing, lighter trees and
chunked runners (Agent 2's calibration stands).

## 6. What Agent 2 needs from this report

1. The real G-Wagon loads through `gwagon_real.build_gwagon_real()` (reads
   `assets/vehicle/VEH_GWAGON_01/src_thingiverse_4807995/...` — fetched by
   `fetch_gwagon_real.py`, not committed). Cache the `.blend` or append the
   object; import takes ~5 s.
2. Lamp anchors: `VEH_GWAGON_01_HeadlightAnchor_L/R` at local (±0.45, 2.28, 1.00),
   `VEH_GWAGON_01_TailAnchor_L/R` at (±0.82, −2.27, 1.00); use them for spot
   lights and tail glow.
3. Wheel objects `VEH_GWAGON_01_Wheel_<FL|FR|RL|RR>` have origins at the wheel
   centres, spin axis = local X.
4. The kit functions are plain bpy helpers; copy what is useful into the
   production build modules. Agent 1's `blender/` files are reference, not
   pipeline code (D-027).
5. Do not put the 417k-tri model into the animatic tier: use the blockout or a
   decimated copy (e.g. 15–25k tris) for 960×540 animatic frames.

## 7. Photoreal pass (session 5, 2026-12-29) — D-036, D-037

Goal: make the S02 still read as a real night film frame, not a CG render. The
first 1920×1080 still (§3, HD) read well for the car but had three CG tells:
a white bloom blob over the grille, a big lamp halo, and low-poly tree facets
behind the car.

### 7.1 What changed

| Area | Was (r6 / HD) | Now (photoreal) |
|---|---|---|
| Forest | procedural 14-segment conifer cones | **real Poly Haven `fir_tree_01` (CC0)** instanced via `corridor_trees.py`: LOD1 (69–177k tris) near the camera, LOD2 (31–71k tris) far, 3 variants, 15–24 m tall; procedural cones only as fallback. `assets/environment/ENV_TREE_FIR_01/` (1K blend + 20 texture PNGs, 263 MB, local only) |
| Glare | BLOOM threshold 1.0, size 6, mix −0.60 | BLOOM threshold 2.0, size 4, mix −0.78 + a faint FOG_GLOW (threshold 1.4, size 8, mix −0.88) |
| Lens | none | chromatic aberration (dispersion 0.012), barrel distortion (−0.010), vignette 0.30, fine grain 0.06, via `corridor_fx.add_film_finish` |
| Headlights | lens emission 16, spots 420 W, 55°, blend 0.45, aim z −0.085 | lens emission 7, spots 750 W, 68°, blend 0.85, aim (±0.06, 1.0, −0.16) — lower and wider so the beam lights the road and the mist, not the trees |
| Fill | cloud glow 3400 W + sun 1.1 | cloud glow 2600 W + sun 2.0 + a soft cool sky-fill area light 90 W from the camera side (wet door/glass sheen) |
| Fog / air | density 0.0055, exposure 1.05 | density 0.0050, exposure 0.95, transparent bounces 24 (alpha-cut fir twigs) |
| Road | paint 0.55 grey-bright, wetness puddle_bias 0.04 | road paint darker and more worn (worn 0.80, 0.30→0.065), puddle bias 0.09, coat rough 0.08 |
| Rain | 1800 streaks, 0.42 m × 6 mm, alpha 0.55 | 1400 streaks, 0.28 m × 3.5 mm, alpha 0.34, near-vertical slant |

Code: `blender/environment/corridor_kit/corridor_trees.py` (new), `corridor_fx.py`
(`add_film_finish`, `add_fog_glow`), `corridor_base.py` (rain alpha, road paint),
`corridor_kit.py` (exports), `blender/shots/S02_THE_BLACK_WAGON/lookdev_s02.py`
(new flags `--trees`, `--lens-emission`, `--spot-*`, `--sky-w`, `--fill-w`,
`--puddle-bias`, `--bloom-*`, `--dispersion`, `--distort`, `--vignette`, `--grain`,
`--clamp-indirect`; new defaults are the photoreal values).

### 7.2 Iteration record (viewed images)

| Run | Res / spp | Change | What I saw | Time |
|---|---|---|---|---|
| t1 | 640×360 / 16 | first real-fir + film-finish build (fog 0.009, exposure 1.0) | **Faceted trees gone; two round lamps readable**, beam visible on the right. **Rejected:** fog too heavy, the whole frame washed pale, the car flat | 34.7 s |
| t2 | 960×540 / 24 | fog 0.0050, glow 2600 W, exposure 0.95, headlights 750 W | **Accepted base.** Deep night blacks, wet road with reflections, real fir trunks behind, red tail light. Beam edge too hard (sharp triangle onto the trees); left side of the car still flat | 114.2 s |
| t3 | 960×540 / 24 | spots 68° / blend 0.85 / aim lower, sky fill 90 W, sky 2.0, puddles 0.09 | **Accepted.** Beam soft and low, lights the road and mist; gentle sheen on the wet doors; long road reflection streak; right-side firs read in the beam | 108.2 s |
| HD r1 | 1920×1080 / 32 | t3 + darker worn road paint (new default) | **Accepted, with defects.** Real firs hold up at 1080p (trunks, branches, texture), grille and star read, lamp bowls and rims read, wet road reflections hold. **Defects:** small red/green noise speckles on the wet road bottom-right (glossy fireflies after denoise); the white edge line at the lower left still reads bright and clean; the grey lamp bowl disc beside the left lamp looks slightly separate from its lit lens | 610.6 s |
| HD r2 | 1920×1080 / 48, clamp indirect 2.5 | r1 + 48 spp + tighter indirect clamp | **Accepted as the realism reference.** Cleaner grain and reflections; the car front still holds. **Defect remains:** faint colour speckles low-right on the road | 837.9 s |

Files (local only, git-ignored): `build/shots/previews/S02_photoreal_t1.png`,
`_t2.png`, `_t3.png`, `_1080p.png` (r1), `_1080p_r2.png` (reference),
`build/shots/SHOT_S02_photoreal.blend` (+ `.json`). Counts: 174 objects, build 7.4 s.

### 7.3 Honest limits (still not a real photograph, not a film frame)

1. **Still frame only.** No car motion, wheel spin, tire spray, rain animation or
   motion blur. The 5.0 s S02 shot is not built; the film video does not exist.
2. **Residual render defects** listed in §7.2 (road speckles, bright edge line,
   lamp bowl offset) are not fixed; the fix for speckles is likely more samples
   or a prefiltered clamp on the wet-road specular (not tested).
3. **The paint is clean CG gloss.** Real wet black paint has swirl marks, snow/
   road film and water beads; none are modelled (needs texture/micro-normal work).
4. **No wiper, driver, interior, spray or lens dirt.** The fog is a uniform
   homogeneous volume, not noise-driven, so it does not move.
5. **Real firs are instanced 2D-card twigs.** They hold at S02's framing; a close-up
   walk-through will show the alpha cards.
6. **Cost on the Agent 1 VM (2 vCPU):** 960×540/24 spp ≈ 108–114 s; 1080p ≈ 10–14 min
   per frame. That is a look-dev cost, not a production plan (Agent 2's chunking stands).

*End of S02 look-dev report.*
