# VEH_GWAGON_01 — REAL G-CLASS MODEL EVALUATION (T-005)

| Field | Value |
|---|---|
| Owner | Agent 1 — Creative Director (register, licence, design verdict) |
| Date (UTC) | 2026-12-29 |
| Task | T-005 (G-Wagon candidate evaluation), T-014 (resolve G-Wagon source) |
| Decision | **Use the real model.** D-028 (accepted), D-029 (licence flag) |
| Status | Imported, aligned, scaled, material-restyled and rendered in Blender 4.2.23 on the Agent 1 VM |

---

## 1. What was chosen, and why

The Mission 1 search (Agent 2, `AGENT2_ASSET_CANDIDATES.md`) blocked every
Sketchfab / BlendSwap / Polyy.AI candidate behind a login or a 403. The
in-house blockout (`blender/vehicle/gwagon/gwagon_blockout.py`) proved the
shot math but reads as a box with wheels. A better source exists that needs
no login:

| Field | Value |
|---|---|
| Asset | "Gelandewagen G-Class" (v57), 1:43 multi-part 3D-print model |
| Author | Anatoliy Larsen (Vorobej72) |
| Original page | https://www.thingiverse.com/thing:4807995 |
| Login-free mirror | https://archive.org/details/thingiverse-4807995 |
| Download URL | https://archive.org/download/thingiverse-4807995/_4807995.zip (25,911,116 bytes) |
| Licence on archive.org record | CC-BY 4.0 (`https://creativecommons.org/licenses/by/4.0/`) |
| Licence text inside the author's zip | "licensed under cc-sa" (README/License.txt) |
| File used | `files/Gelandewagen_G-Class_v57.stl`, 20,896,684 bytes, sha256 `bcc4c3469cd754134ada0ec85296c907dd9dc17d118eab595120ddef9a6b9f0e` |
| Other files in zip | Front bumper guard, roof panel, side panels, spare wheel, engine, wheels — separate print parts; **not needed**, the v57 STL is the complete assembled vehicle |

**Licence note (D-029):** the archive.org record and the author's own LICENSE.txt
do not agree (CC-BY 4.0 vs "cc-sa"). The film uses the model with full credit
to the author. Share-alike would apply to a distributed modified model, not
to a film that shows it. The owner should confirm the licence before public
release. Both author files are kept beside the download (git-ignored) and
quoted here.

Fetch: `python3 blender/vehicle/gwagon/fetch_gwagon_real.py` (no login, no key).

## 2. What the file really contains (Blender 4.2.23 import)

| Item | Measured |
|---|---|
| Mesh objects | 1 (single fused mesh, **417,932 triangles**) |
| Materials / UVs / textures | **none** (3D-print STL: 1 default material, no UV map) |
| Rig / armature / animations | none |
| Detail present | spare wheel on the rear door, 5-spoke alloy rims, tire tread blocks, wheel-arch flares, roof rails, wing mirrors, door seams and handles, side steps, bonnet vents, wipers, front bumper, round headlights with bowls, tail-light blocks, grille slats, three-pointed star |

So: real exterior geometry of the vehicle; the look must be built by materials
and lighting (this is exactly the restyle work Agent 1 owns).

## 3. Alignment and scale (script: `blender/vehicle/gwagon/gwagon_real.py`)

1. Flip 180° about Z: the STL nose points to −Y; the film needs +Y forward (D-011).
2. Scale uniformly to **length 4.87 m** (STL is 112.67 mm long → scale 0.043225).
3. Axles from the tire contact patches (ground vertices): front y = +1.50 m,
   rear y = −1.42 m → wheelbase **2.91 m**; shift y so the axles sit at ±1.455.
4. Tires rest on Z = 0; X centred.

Measured after alignment (`GWAGON_REAL_MEASURE`):

| Dimension | Model | `QUALITY_STANDARDS.md` S-02 (old text) | Verdict |
|---|---|---|---|
| Length | **4.87 m** | 4.87 m | matches |
| Body width (below glass line) | **1.97 m** | 1.98 m | matches (1 cm) |
| Width over mirrors | **2.29 m** | "1.98 with mirrors" | **spec was wrong**; real G-Class mirrors add ~0.30 m → S-02 and PROJECT_BIBLE 6.1 corrected by D-028 |
| Height | **2.01 m** | 1.97 m | +4 cm; roof rails on the model; accepted (D-028) |
| Wheelbase | **2.91 m** | 2.89 m | +2 cm; accepted |

`GWAGON_REAL_SCALE_CHECK PASS` (length ±2 cm, body width ±5 cm, height 1.94–2.05 m,
all four wheels split off).

## 4. Restyle done in the script

| Region | Rule | Material |
|---|---|---|
| Default | everything else | `MAT_GWAGON_Paint_Black` — metallic 0.85, roughness 0.22, clear coat 1.0 |
| Side glass | recessed face just inside the body side plane (0.775 < |x| < 0.838 m, z 1.30–1.87, y −1.98…0.95) | `MAT_GWAGON_Glass_Dark` — dark tinted, coat 1.0, no transmission (D-006: no visible driver) |
| Windshield / rear glass | y 0.72–0.95 / −2.22…−2.02, z 1.30–1.88 | same |
| Tires | radial distance 0.255–0.435 m from an axle centre, |x| > 0.655 m | `MAT_GWAGON_Rubber` |
| Rims / hubs | same cylinder, r < 0.255 m | `MAT_GWAGON_Rim` |
| Headlights | front faces within 0.125 m of (±0.45, 1.00) + a 9.6 cm emissive lens disc in front | `MAT_GWAGON_Headlight_LED` (emission 16) |
| Tail lights | rear corners, 0.70 < |x| < 0.95, z 0.74–1.30 | `MAT_GWAGON_Taillight` (emission 22) |

Face counts: glass 11,483 · headlight faces (incl. added lens discs) · tail
1,084 · wheel faces 186,580 (moved to four `VEH_GWAGON_01_Wheel_<FL|FR|RL|RR>`
objects, each with its origin at the wheel centre and spin axis = local X).

Lamp helper empties: `VEH_GWAGON_01_HeadlightAnchor_L/R` at (±0.45, 2.28, 1.00)
and `VEH_GWAGON_01_TailAnchor_L/R` at (±0.82, −2.27, 1.00). Shot lights attach
to these anchors; they are the contract for every shot.

## 5. Evidence rendered on the Agent 1 VM

Blender 4.2.23, Cycles CPU, 2 vCPU, 24 samples, 960×540 (not committed; paths):

| File | Shows | Time |
|---|---|---|
| `build/vehicle/previews/gwagon_real_front34.png` | black gloss body, glass, grille bars, headlight bowls, rims, tires | 40.5 s |
| `build/vehicle/previews/gwagon_real_side.png` | profile, spare wheel, wheelbase, roof rails | 35.2 s |
| `build/vehicle/previews/gwagon_real_rear34.png` | spare wheel, tail-light faces, rear bumper | 46.1 s |
| `build/shots/previews/S02_lookdev_real_r6.png` | the car in the night-rain S02 look-dev scene (640×360, 24 spp) | 60.9 s |

## 6. Known limitations / next steps

1. **UVs: none.** Wet-paint effects that need UV space (rain beading mask,
   dirt gradient, blood decals in S08) need a UV unwrap or object-space masks.
   Object-space procedural masks (z-gradient for dirt, noise for beads) are the
   plan and need no UVs.
2. **Wheels spin from the origin, but mesh normals at the hub are print-derived.**
   Fine at 1080p; check in motion blur in S02.
3. **Star logo** is part of the grille mesh. In-story use is fine (D-013), not
   for marketing. For a clean front close-up the star can be flattened, or a
   blank roundel covered by geometry.
4. **No interior.** Glass is opaque dark; the driver is never shown (D-006).
5. **Glass boundary is heuristic** (geometric regions, not UV islands). Check
   for paint/glass leaks on the A-pillar and the rear door in the S02/S09 frames.
6. **Print facets** show as large flat reflections on the bonnet and doors.
   A light bevel/remesh or normal smooth pass is the next polish item.
7. The blockout (`gwagon_blockout.py`) stays as the fallback if the STL is
   missing, and as a lightweight proxy for fast animatic renders.
