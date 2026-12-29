# S02 — "THE BLACK WAGON" LOOK-DEVELOPMENT REPORT

| Field | Value |
|---|---|
| Owner | Agent 1 — Creative Director |
| Date (UTC) | 2026-12-29 |
| Shot | S02 THE BLACK WAGON — 150–290 m road, camera station 220, 7.0 s, 168 frames (f.169–336) |
| Scene script | `blender/shots/S02_THE_BLACK_WAGON/lookdev_s02.py` |
| Kit | `blender/environment/corridor_kit/corridor_kit.py` (facade over `corridor_base.py`, `corridor_geom.py`, `corridor_fx.py`) |
| Vehicle | `VEH_GWAGON_01` — **real G-Class model** (`blender/vehicle/gwagon/gwagon_real.py`, D-028) |
| Gate status | **Look-dev only. QG-C is not passed.** No shot `.blend` is built by the film pipeline yet |

---

## 1. What this scene is

A single still frame that proves the S02 look on the Agent 1 VM: a wet two-lane
road through the Blackpine forest at night, in rain and fog, a black G-Class
coming at the camera with its headlights on, the forest wall behind, a cloud
glow in the sky. It is a **reference picture** for the M5 look-dev target and
for Agent 2's pipeline, not a deliverable frame of the film.

## 2. Scene contents (build: 155 objects, ~7.5–8.0 s)

| Element | How it is made |
|---|---|
| Road | 140 m ribbon (station 150–290 m) placed with `scripts/scene_generation/world_helper.py` (`CORRIDOR.world`), lane markings, gravel verges, 4 reflector posts (stations 200 and 250) |
| Wet asphalt | Poly Haven `asphalt_02` 2K maps (diffuse, normal GL, roughness; AO and displacement downloaded but not wired yet) under a procedural puddle mask (large-scale noise → roughness and normal flattening, darker diffuse) |
| Forest | Procedural conifers (`forest_strip`), two scatter rows per side of the corridor (tall row + smaller near-verge row); forest floor in dark moss/needle browns |
| Fog and air | World volume fog (density 0.0055, cold blue-grey), plus rain: one static mesh of 1,800 streak cards around the car front (no animation yet) |
| Sky | Cloud glow: large cold area light high above the car (3400 W, 12 m), plus a faint moon rim (sun 1.1) |
| Car | Real G-Class: body, dark glass, rubber, rims, headlight LED lens discs, tail lights; placed at station 220, lateral +1.75 m, heading along the road |
| Headlights | Two spot lights at the lamp anchors (±0.45, 2.30, 1.00) local — 420 W, 55° cone, soft blend, aimed down the road toward the camera side; emitted glow from the LED lens discs (strength 16). Tail: two red point lights, 30 W |
| Camera | 30 mm, f/2.8, local (2.60, 4.90, 0.55) looking at (−0.40, 0.50, 0.95) — 0.55 m off the deck, car front-right in frame, car body on the left third, headlights on the right third; focus at 2.3 m ahead of the car centre |
| Colour | AgX view transform, exposure 1.05; compositor bloom (threshold 1.0, size 6, mix −0.60) |

## 3. Iteration record (640×360, 24 spp unless noted, Cycles CPU, 2 vCPU)

| Run | Car | Change | Result (seen in the PNG) | Time |
|---|---|---|---|---|
| r1 | blockout | first pass | **Rejected** — exposure 1.25 + fog too dense, frame blown out, car lost | — |
| r2 | blockout | lower exposure/fog | **Good night mood** — black car, wet road, rain, forest | 25.6 s (480×270, 16 spp) |
| r3 | blockout | colour and light balance | **Accepted look reference for the blockout** | 82.7 s |
| r5 | real model | real car wired in, emissive lens discs at strength 60, bloom −0.25 | **Rejected** — headlight bloom is a white blob that hides the grille and bonnet | 64.3 s |
| r6 | real model | lens emission 16, bloom −0.60, exposure 1.05, fog 0.0055, headlight 420 W | **Accepted look-dev frame** — real G-Class body, spare-wheel line, roof rails, mirrors, rims visible; two round lamp cores with soft halos; rain streaks; wet reflections; red tail-light spill bottom left; forest and cloud sheen behind | 60.9 s |
| HD | real model | r6 settings at 1920×1080, 32 spp | **Accepted as the S02 look-dev reference.** At 1080p the car holds up (grille slats, spare-wheel line, rims, mirror, roof rails, door reflections). **Defect seen:** the procedural conifers read as large low-poly facets behind the car — the first tree row must use the Poly Haven firs. Lamp halos still large; reduce bloom if the final shot looks hazy | 741.1 s (12 min 21 s) |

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

## 4. Known limitations (honest list)

1. **Fog is a volume but the forest is cards/cones.** The trees in frame are
   procedural conifers, not the Poly Haven photoreal firs. At 640×360 they read
   as forest silhouettes; at 1080p they read as low-poly facets behind the car.
   Fix: use the downloaded Poly Haven scots pine and sapling for the first row.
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

*End of S02 look-dev report.*
