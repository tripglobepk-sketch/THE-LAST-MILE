# S12 — "TITLE CARD" LOOK-DEVELOPMENT REPORT (Agent 2)

| Field | Value |
|---|---|
| Owner | Agent 2 — Technical Director / VFX-Render Engineer |
| Date (UTC) | 2026-12-29 |
| Shot | S12 TITLE_CARD — frames 1897–2016, 5.0 s, camera station 1165, portal at station 1200 |
| Scene script | `blender/shots/S12_TITLE_CARD/lookdev.py` (look test) |
| Blockout / contract | `blender/shots/S12_TITLE_CARD/build.py` + `shot.json` — unchanged |
| Gate status | **Look-dev only. QG-C is not passed. One still frame, not the film** |

---

## 1. What this is, and what it is not

This is a look-dev still for S12: the sealed tunnel portal at station 1200 in the
pre-dawn, seen from 35 m with the shot camera (50 mm, f/4, 1.6 m above the road,
4 m right of the centreline). It exists to find a look that reads like a real
photograph, and to measure its cost on the 2-vCPU agent VM.

It is **not** a film frame and **not** the final video:

- The film has 12 shots and 2016 frames. Only S12 has any scene at all.
- No other shot is built. There is no animatic, no sound mix, no title, no fade.
- The title and the fade to black are left out on purpose: Agent 1's PR #2 review
  note says they stay out until the S02 look-dev is accepted.

## 2. Scene contents

| Element | How it is made |
|---|---|
| Road | 1120–1214 m ribbon via `world_helper` (corridor kit `road_ribbon`) |
| Wet asphalt | Poly Haven `asphalt_02` 2K maps + puddle mask, wet coat (kit `wet_asphalt_material`) |
| Lane lines, verge, posts | kit `road_markings`, `gravel_material`, `reflector_post` at 1132 / 1158 / 1185 |
| Portal | concrete jambs + lintel (`concrete_wall_004` 2K maps + blotch grime + bevel), dark tunnel mouth box |
| Rock face | displaced wall around the portal (`rock_face_03` 2K maps, 3 fbm octaves + strata + ledges), ridge height 8–10 m |
| Rockfall | Poly Haven `boulder_01` (LOD1 blocks + LOD2 small stones, 67 instances): 22 blocks in the mouth, 12 in a spill fan, 26 small stones on the road, 9 half in the rock face |
| Tail-light seep | small red emissive + 6 W red point light at a gap in the pile |
| Eye glint | 2.6 cm amber emissive sphere at 1200.4, −2.55, 4.72 (in the dark above the pile) |
| Sky | world gradient: warm horizon band → cool blue-grey → deep zenith; World Volume Scatter fog |
| Light | low warm sun from ahead-left (9 W/m²), 3000 W cool soft area above the road, 320 W camera-side fill |
| Mist | noise-modulated Principled Volume box, 1.8 m high, over the road in front of the portal |
| Rain | 900 thin streaks, own dim material (no white dashes against the sky) |
| Camera | `CAM_S12_A`: station 1165, lateral 4.0, height 1.6, aim 1200 / 4.4 m, 50 mm, f/4, focus on the rockfall |
| Grade | AgX, Medium High Contrast, exposure 2.1, compositor bloom (threshold 1.0, size 6, mix −0.75) |

All inputs are CC0 (Poly Haven) or procedural. Textures and the boulder model
are fetched, never committed:

```
bash scripts/asset_validation/fetch_free_assets.sh --dest assets/textures \
    --only TEX_ASPHALT_02,TEX_CONCRETE_WALL_04,TEX_ROCK_FACE_03
bash scripts/asset_validation/fetch_free_assets.sh --dest build/assets --only ENV_ROCK_BOULDER_01
```

```
blender -b --factory-startup --python-exit-code 1 \
    --python blender/shots/S12_TITLE_CARD/lookdev.py -- \
    --out build/shots/S12_TITLE_CARD_lookdev.blend \
    --render build/shots/previews/S12_lookdev_1080.png \
    --res 1920x1080 --samples 24
```

## 3. Iteration record (640×360, 16 spp, Cycles CPU, 2 vCPU, unless noted)

| Run | Change | What was seen in the PNG | Time |
|---|---|---|---|
| r1 | first pass: portal boxes, boulder pile, fog, one sky area light, exposure 0 | **Rejected** — far too dark; only the portal, pile, a lane line, a reflector post and the eye glint read | 46.9 s |
| r2 | exposure 1.4, sky 12000 W, brighter world, taller hill grid from station 1184 | **Rejected** — washed-out flat grey; hill wall started as a hard slab mid-frame; arch tube read as a dome | 43.6 s |
| r3 | rock wall replaces the hill grid; concrete texture + bevel; ridge conifers; exposure 1.0 | **Rejected** — too dark; ridge out of frame (no sky); near conifer read as a big faceted cone | 42.4 s |
| r4 | ridge lowered to 8–9 m and × trees to 4.5–8 m; horizon brightened; exposure 1.55 | Composition right; ridge trees read as **stacked cones** | 43.4 s |
| r5 | ridge conifers removed; low warm sun from ahead-left; grime streaks; exposure 1.45 | **Rejected** — murky; sky gone; concrete looked like vertical planks | 41.7 s |
| r6 | aim 4.4 m; exposure 1.95; warm sun 9; brighter concrete | Sky band back; readable portal + rockfall + wet road. At **1080p / 24 spp**: wing walls read as a plank fence, concrete frame as flat boards, rain as white dashes in the sky, edge trees as stacked cones | 39.3 s (and 481.8 s at 1080p / 24 spp) |
| r7 | wing walls and kit conifers removed; concrete grime changed to blotches (no vertical streak); sky ramp with warm horizon → cool → zenith; dim rain material; exposure 2.1 | Cleaner read: rock face wraps the portal, boulder pile reads as real rock, wet road reflections and reflector posts read well. **Defect seen at 1080p:** one "hillside rock" block floated in mid-air at the left, and rain dashes still showed against the sky | 38.5 s (1080p / 24 spp: 441.8 s) |
| r8 | floating face rocks removed; rain count 700, lower volume (5 m), dimmer material | **Accepted as the S12 look-dev still.** The floating rock is gone; rain sits low and faint; the frame reads as a real location in low light for a moment, then the clean concrete and plain sky show it is CG (see §4) | 36.2 s (1080p / 24 spp: 446.6 s) |

## 4. What looks right, and what still looks CG (hours honest list)

What works at 1080p:
- The Poly Haven boulder pile reads as real rock: irregular shapes, wet
  highlights, contact with the road, small stones scattered on the asphalt.
- The wet asphalt reads well: lane lines, puddles, reflections of the posts and
  the sky; the road has depth toward the portal.
- Reflector posts with amber reflectors give scale and a real-world cue.
- The dark tunnel mouth behind the pile and the small eye glint read as intended
  (the glint is small and amber, not a lamp).

What still looks CG and must be fixed before QG-C:
1. **Concrete portal.** Jambs and lintel are clean slabs. The 2K board texture is
   faint at 1080p; there are no formwork seams, cracks, water stains, chipped
   edges or moss. They look like extruded boxes with a bevel.
2. **Rock face.** Reads as painted streaks in places; one tile seam is visible
   on the right; the ridge silhouette is too even. The fbm displacement is not
   enough for a close look at 50 mm.
2b. **Floating rock fixed in r8.** The r7 1080p still had one boulder hanging in
   mid-air at the left, because the face rocks were placed by station and the
   rock face leans back. r8 removes them; a real scatter pass must follow the
   surface.
3. **No forest / no trees.** The kit conifers read as stacked cones, so r7 and
   r8 have none. r7 also had rain dashes in the sky; r8 lowers and dims the
   rain volume. The Poly Haven fir meshes (with maps) are the next step; S12 needs
   foreground and mid-ground conifers for depth and scale.
4. **Sky is a plain gradient.** No cloud structure, no HDRI; the "dawn sky upper
   left" is a dark blue band with only a hint of warm horizon.
5. **No motion yet.** Fog, mist, rain, dust, the two settling stones and the eye
   blink are static. Rain is one static streak mesh (no falling animation).
6. **Fog and mist are simple volumes.** No wind drift, no dust motes, no light
   shafts.
7. **No title, no fade.** Left out on purpose (Agent 1 note 2).
8. **Not the shot build.** `build.py` + `validate_blend.py` still describe the
   blockout. `lookdev.py` is a look test; it has not been gated by
   `validate_blend.py` and is not in the `build-shots.yml` matrix.

## 5. Measured cost (agent VM: 2 vCPU, 4 GiB, Cycles CPU, no GPU)

| Run | Resolution | Samples | Time | Bytes |
|---|---|---|---|---|
| r1 | 640×360 | 16 | 46.9 s | 203,784 |
| r2 | 640×360 | 16 | 43.6 s | 238,072 |
| r3 | 640×360 | 16 | 42.4 s | 225,242 |
| r4 | 640×360 | 16 | 43.4 s | 246,909 |
| r5 | 640×360 | 16 | 41.7 s | 220,780 |
| r6 | 640×360 | 16 | 39.3 s | 227,567 |
| r6 | 1920×1080 | 24 | 481.8 s (8 min 2 s) | 1,990,983 |
| r7 | 640×360 | 16 | 38.5 s | 238,857 |
| r7 | 1920×1080 | 24 | 441.8 s (7 min 22 s) | 2,062,526 |
| r8 | 640×360 | 16 | 36.2 s | 236,865 |
| r8 | 1920×1080 | 24 | 446.6 s (7 min 27 s) | 2,035,679 |

These are **agent-VM numbers, not GitHub runner numbers** (T-016 stays open).
Scaling check: 1080p has 9× the pixels of 640×360 and 24/16 the samples, so the
r8 1080p time is close to 9 × 1.5 × 36 s. The film setting for tier C is 96
samples, i.e. 4× the r8 samples: expect roughly 30+ minutes per frame on this VM.
That is why the film needs small chunks and a light build (instancing, lighter
trees), and why no frame of this look-dev pass was rendered at 96 spp.

## 6. What is still needed for "a real-life shot" (and the whole film)

For S12 to pass QG-C:
1. Replace the concrete and rock face with a weathered, broken portal (texture +
   decals or sculpted detail), and check at 1080p from this camera.
2. Add Poly Haven fir meshes for the forest edges and the ridge.
3. Use a real pre-dawn HDRI or a cloud sky, not a 4-stop gradient.
4. Animate fog drift, dust, rain, the two stones, the eye blink; then the title
   and fade after Agent 1 accepts the look.
5. Strip the cost to a runner-fit chunk plan and dispatch the test render.

For the finished film (84 s, 2016 frames), none of this exists yet: 11 other
shots, the COLOSSUS sculpt/rig, the Wanderer deformation test and animation, the
car shots, simulation, sound, edit and release. A single session cannot produce
a finished photoreal film. This report gives the first honest step: one 1080p
still where the light, the rockfall and the wet road start to read as real, and
a written list of what still does not.

*End of S12 look-dev report.*
