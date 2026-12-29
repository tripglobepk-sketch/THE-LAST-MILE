# THE LAST MILE — ASSET MANIFEST

| Field | Value |
|---|---|
| Version | 1.0 (Foundation, Mission 0) |
| Owner | Agent 1 (register, licenses). Agent 2 may update technical columns only. |
| Last updated | 2026-12-29 |
| Status | Research register, in build. Real sources downloaded: the G-Class model `VEH_GWAGON_01` (CC-BY, D-028) and `TEX_ASPHALT_02` (Poly Haven CC0). Agent 1 builds in `blender/` (D-027). Outputs (`build/`, `assets/`) are not committed. |

## Rules

1. **Everything is free.** CC0 preferred. CC-BY 4.0 allowed with credit. No paid assets, no
   "free with account only" unless the owner accepts the login step, no NC / ND licenses,
   no pirated or ripped models.
2. **No download without a row.** An asset must have a row here before it is fetched.
   Source URL and license must be filled.
3. **Every download is verified.** Fetch script + SHA-256 + license text stored beside the
   asset (`assets/<category>/<ASSET_ID>/LICENSE.txt`). Agent 2 updates `Download status`.
4. **No binaries in git by default.** `assets/` is ignored by `.gitignore`; the register and
   fetch scripts are committed.
5. **Trademarks.** A real vehicle (G-Wagon) is shown as a story fact. No endorsement is
   implied. See Decision D-013.
6. **Quality beats quantity.** One hero asset that passes photoreal review is worth more
   than five unverified downloads.

## Status vocabulary

| Status | Meaning |
|---|---|
| `TO_BUILD` | Original asset built in-house by scripts. No external download. |
| `RESEARCH` | Candidate sources identified or to find. Not downloaded. License row complete. |
| `CANDIDATE` | URL + license identified. Not downloaded. Needs test import. |
| `DOWNLOADED` | File fetched, checksum recorded. Not yet validated. |
| `VALIDATED` | Checksum, format, textures, license verified. Approved for production use. |
| `REJECTED` | Tested and refused (reason recorded). |
| `BLOCKED` | Download needs a login or permission the agent does not have. |

**Research date:** 2026-12-29. Web sources change: Agent 2 must re-check license and
availability at download time and record the result.

---

## 1. Vehicle

**Category: vehicle** — local root `assets/vehicle/`

| Asset ID | Category | Name | Source URL | License | Download status | File format | Texture status | Rig status | Animation status | Blender compatibility | Quality assessment | Local repository path |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VEH_GWAGON_01 | vehicle | **CHOSEN — real model**: "Gelandewagen G-Class v57" (1:43 print model, detailed assembled exterior) by Anatoliy Larsen (Vorobej72) | https://www.thingiverse.com/thing:4807995 (login-free mirror: https://archive.org/download/thingiverse-4807995/_4807995.zip) | Archive.org record: CC-BY 4.0; author `LICENSE.txt`: "cc-sa" → **conflict, D-029**; credit the author | **DOWNLOADED** (zip 25.9 MB; STL sha256 `bcc4c346…6b9f0e`) | STL, single mesh, 417,932 tris, no UVs | None in the file — materials built in Blender (gloss black paint, dark glass, rubber, rim, headlight LED, tail light) | Wheels split off as 4 objects (spin about X); no armature | None | Blender 4.2.23: import + align + scale **PASS** (D-028) | Real G-Class exterior: spare wheel, 5-spoke rims, tire tread, roof rails, mirrors, grille, star, wipers. Limits: print facets, no interior, heuristic glass. See `docs/asset_research/GWAGON_REAL_MODEL.md` | `assets/vehicle/VEH_GWAGON_01/src_thingiverse_4807995/` + `blender/vehicle/gwagon/gwagon_real.py` |
| VEH_GWAGON_01 | vehicle | Mercedes-Benz G-Class (G63 AMG)-style hero SUV — primary candidate "Mercedes Benz G-class AMG Brabus Model" | https://sketchfab.com/3d-models/mercedes-benz-g-class-amg-brabus-model-1480dab3f0c74dc0a262154ec508e7e0 | CC-BY 4.0 (credit author) | RESEARCH | Sketchfab download (glTF/FBX/blend) | Unknown — listing says detailed interior; check maps | Listing says "ready for animation"; no rig confirmed | None | Likely 4.x (glTF); TO VERIFY | Listing: about 517k tris, "ultra realistic"; must pass close-up review after rain/wet restyle | assets/vehicle/VEH_GWAGON_01/ |
| VEH_GWAGON_01 | vehicle | "Mercedes G-Wagon" by shirurkiran | https://sketchfab.com/3d-models/mercedes-g-wagon-810d626be3ec4a5c84f6fadfcb2842ac | CC-BY 4.0 | RESEARCH | Sketchfab download | PBR (listed) | Listed as rigged | None | TO VERIFY | About 258k tris; listing flags "Generated with AI" → check mesh quality and topology carefully | assets/vehicle/VEH_GWAGON_01/ |
| VEH_GWAGON_01 | vehicle | "Mercedes Benz G class W263" by Lexyc16 | https://sketchfab.com/3d-models/mercedes-benz-g-class-w263-1a2a52b16cad4e618af347461817895c | CC-BY 4.0 | RESEARCH | Blend (and Sketchfab formats) | Unknown | None | None | Made in Blender 2.82a → old version; re-open in 4.2 needed | Low detail (about 12.5k tris), 19k downloads; useful as scale/blockout fallback only | assets/vehicle/VEH_GWAGON_01/ |
| VEH_GWAGON_01 | vehicle | "G WAGEN" by Tshwanelo (BlendSwap) | https://blendswap.com/blend/21811 | CC-BY 4.0 | RESEARCH | .blend (Blender 2.7x) | Materials + some node setups (listed) | None | None | Built for Blender 2.7x → needs material rebuild in 4.2 | Old, not rigged; fallback only | assets/vehicle/VEH_GWAGON_01/ |
| VEH_GWAGON_RIG_01 | vehicle | Hero vehicle rig, damage states, lights and wipers (in-house) | — (original work in `blender/vehicle/`) | Project-owned | TO_BUILD | .blend built by script | Restyle to PBR wet look | Wheel/suspension/body rig to be built | Baked drive/impact/jump actions | Blender 4.2 LTS | Depends on chosen base model | assets/vehicle/VEH_GWAGON_RIG_01/ + `blender/vehicle/` |
| VEH_GWAGON_BLOCKOUT_01 | vehicle | Scripted G-Class blockout (in-house) | — (original work: `blender/vehicle/gwagon/gwagon_blockout.py`) | Project-owned | **BUILT** (blockout) | .blend built by script, 22,424 tris | Procedural studio materials | None | None | Blender 4.2.23 | Fast proxy and fallback when the real STL is missing; built on the old estimate 1.98 × 4.866 × 1.97 m | `blender/vehicle/gwagon/gwagon_blockout.py` → `build/vehicle/previews/gwagon_studio_*.png` |

**Notes (2026-12-29):** the Sketchfab / BlendSwap / Polyy.AI candidates above stay
**RESEARCH** (login or 403). **DONE:** the real G-Class from archive.org is the chosen
model (D-028) and is imported, aligned, scaled and rendered by
`blender/vehicle/gwagon/gwagon_real.py`. Model dimensions (4.87 × 1.97 body / 2.29 with
mirrors × 2.01 m, wheelbase 2.91 m) replace the old estimate in `PROJECT_BIBLE.md` 6.1
and `QUALITY_STANDARDS.md` S-02. Source → `assets/vehicle/VEH_GWAGON_01/src_thingiverse_4807995/`
(git-ignored); fetch with `python3 blender/vehicle/gwagon/fetch_gwagon_real.py`.

---

## 2. Monster

**Category: monster** — local root `assets/monster/`

| Asset ID | Category | Name | Source URL | License | Download status | File format | Texture status | Rig status | Animation status | Blender compatibility | Quality assessment | Local repository path |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHAR_COLOSSUS_01 | monster | THE COLOSSUS — original forest titan (knuckle-walking, bark-armoured, hump and spine sail, 16–18 m at shoulder). **Design sheet v1.0:** `docs/cinematography/COLOSSUS_DESIGN_SHEET.md` | — (original design; `blender/characters/colossus/`) | Project-owned | **BUILT (blockout)** — D-031 | `.blend` built by script (`colossus_blockout.py`), 7,424 tris, skin-modifier skeleton | Procedural hide/bark/moss/lichen + amber eyes in the blockout; final shaders with the sculpt | None yet (full body rig, 60+ bones) | Knuckle-run, arm sweep, ground slam, lunge, roar (posed in the animatic) | Blender 4.2.23: scale check **PASS** — shoulder 16.10 m, fore track 7.0 m, length 20.51 m | Blockout is enough for silhouette blocking (S03–S06, S09–S12). Known limits: skin creases at shoulders/hips, cone ridges, no fingers/lids. Sculpt + rig after QG-A | `blender/characters/colossus/colossus_blockout.py` → `build/characters/previews/colossus_studio_*.png` |
| CHAR_COLOSSUS_REF_01 | monster | Creature design reference set (anatomy: gorilla knuckle-walk, elk/moose antlers, old-growth bark, mossy boulders) | Public reference only (e.g. Wikimedia Commons / museum anatomy photos) — no model data | Reference use only (not shipped) | RESEARCH | JPG/PNG in `assets/reference/` | — | — | — | — | Agent 1 collects 10–15 references for the design sheet | assets/reference/CHAR_COLOSSUS_REF_01/ |
| CHAR_COLOSSUS_FX_01 | monster | Secondary motion: moss/branch fringe, saliva/breath vapour, shed bark | — (in-house) | Project-owned | TO_BUILD | Procedural + baked cards | — | — | — | Blender 4.2 LTS | Built with the rig | `blender/characters/COLOSSUS/` |

**Notes:** before locking the in-house build, Agent 2 does one 30-minute search for a free
rigged photoreal creature (CC0/CC-BY) that could serve as a base mesh. Record the result
here. A stylized low-poly creature is **not** acceptable for the COLOSSUS.

---

## 3. Zombie

**Category: zombie** — local root `assets/zombie/`

| Asset ID | Category | Name | Source URL | License | Download status | File format | Texture status | Rig status | Animation status | Blender compatibility | Quality assessment | Local repository path |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHAR_WANDERER_01 | zombie | "Animated Zombie Pack" by Quaternius (base candidate A) | https://quaternius.com/packs/animatedzombie.html | CC0 1.0 | CANDIDATE | FBX / OBJ / Blend | Atlas texture (listed) | Rigged (listed) | Many animations included (walk, etc.) | Blend/FBX → TO VERIFY in 4.2 | Stylized low-poly game asset. Needs full restyle (skin shader, cloth, proportions check) or use as motion reference only | assets/zombie/CHAR_WANDERER_01/ |
| CHAR_WANDERER_01 | zombie | "Stylized Zombie" by Grab3D (base candidate B) | https://grab3d.com/models/creatures/stylized-zombie | CC0 1.0 | CANDIDATE | BLEND (13 MB), GLB, FBX | 4K textures (listed) | Rigged (listed) | Walk + run (listed) | Blend → TO VERIFY | High triangle count (about 400k light / 800k full; listing may be AI-generated — verify topology and face close-up) | assets/zombie/CHAR_WANDERER_01/ |
| CHAR_WANDERER_01 | zombie | "Free Zombie 3D Models" by Vinish.Dev — zombie walker (base candidate C) | https://vinish.dev/free-3d-models/zombies | CC-BY 4.0 (credit) | CANDIDATE | GLB | PBR (listed) | Humanoid rig with Mixamo bone names (listed) | Up to 8 clips (listed) | GLB import in 4.2 → TO VERIFY | 60k–91k tris, 2.6–3.9 MB each; realistic-leaning, check license credit text | assets/zombie/CHAR_WANDERER_01/ |
| CHAR_WANDERER_01 | zombie | "[FREE] 3D Zombies Pack" by Polyy.AI — 16 rigged zombies (base candidate D) | https://polyyai.itch.io/3d-zombies-pack | CC0 1.0 | CANDIDATE | GLB | PBR (listed) | 52-bone Mixamo-style rig (listed) | 5 clips each: idle, shamble, drag, reach, attack | GLB → TO VERIFY | Low-poly (about 11k tris avg) — likely too low for close-up; good motion reference | assets/zombie/CHAR_WANDERER_01/ |
| CHAR_WANDERER_01 | zombie | "Big Rigged Low Poly Zombie" by animater10 (BlendSwap) (fallback) | https://blendswap.com/blend/16076 | CC-BY 4.0 | RESEARCH | .blend (Blender 2.7x) | Basic | Rigged (creator's first rig) | None | Old → needs rebuild | Low-poly, weak rig; fallback only | assets/zombie/CHAR_WANDERER_01/ |
| CHAR_WANDERER_RIG_01 | zombie | Wanderer restyle: skin/cloth shaders, wet look, limp walk, impact shape keys | — (in-house on top of chosen base) | Project-owned | TO_BUILD | .blend built by script | Wet skin, torn rain-soaked cloth, bruising | IK-ready humanoid | Walk limp, turn to light, shield eyes, flinch; S08 impact | Blender 4.2 LTS | Must pass close-up slow-motion frame review | assets/zombie/CHAR_WANDERER_RIG_01/ + `blender/characters/` |

**Notes:** one zombie only in the film (the brief). Choose by close-up test, not by model
count.

---

## 4. Environment

**Category: environment** — local root `assets/environment/`

| Asset ID | Category | Name | Source URL | License | Download status | File format | Texture status | Rig status | Animation status | Blender compatibility | Quality assessment | Local repository path |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ENV_HWY_CORRIDOR_01 | environment | BLACKPINE CORRIDOR road: 1.3 km two-lane spline road, markings, shoulders, drain grates (in-house) | — (original; built by `scripts/scene_generation/`) | Project-owned | TO_BUILD | .blend built by script | Uses TEX_ASPHALT_02 + road-marking shader | None | None | Blender 4.2 LTS | Station helper + road mesh; wet look via `NG_WetSurface_01` | assets/environment/ENV_HWY_CORRIDOR_01/ + `blender/environment/` |
| ENV_FOREST_01 | environment | Conifer forest set (pine, spruce, fir variants, undergrowth, ferns, dead logs) — instanced | https://polyhaven.com/models (search: pine, fir, forest) | CC0 1.0 (Poly Haven license page: https://polyhaven.com/license) | RESEARCH | .blend / glTF from Poly Haven API | PBR sets per model | None | Wind sway via shader/geometry nodes | Blender 4.2 LTS | Exact model IDs to confirm; pick 2–3 high-detail trees + 2 low-detail far variants | assets/environment/ENV_FOREST_01/ |
| ENV_TREES_HERO_01 | environment | Hero/breakable trees for S04: `ENV_TREE_PINE_040_Hero` + 2 backups (in-house augmented) | Based on ENV_FOREST_01 models | CC0 + project-owned edits | TO_BUILD | .blend | PBR + interior wood texture | Hinge/fracture setup | S04 tree snap and fall (baked) | Blender 4.2 LTS | Must have splintered-stump detail and inner wood; min 30 m tall, 0.9 m trunk | assets/environment/ENV_TREES_HERO_01/ |
| ENV_ROCKS_01 | environment | Boulders, rock-cut cliff pieces and road rubble source set | https://polyhaven.com/models (search: rock, boulder) + in-house fracture prep | CC0 1.0 + project-owned | RESEARCH | .blend / glTF | PBR sets | None | Rigid body (S10, S11) | Blender 4.2 LTS | Need 3–4 large boulders and 6–8 fracture-ready chunks; photogrammetry level detail | assets/environment/ENV_ROCKS_01/ |
| ENV_ROADSIDE_01 | environment | Roadside furniture: W-beam guardrail (35 m run), chevron curve sign, "ROUTE 9" marker, reflector posts (in-house) | — (original) | Project-owned | TO_BUILD | .blend | PBR metal/galvanized, wet | None | Guardrail peel, sign fold (S06, baked) | Blender 4.2 LTS | Real-world dimensions; deformed versions for S06 | assets/environment/ENV_ROADSIDE_01/ |
| ENV_SHELTER_01 | environment | Bus-stop shelter with roof panel and bench, sodium lamp pole | — (original) | Project-owned | TO_BUILD | .blend | Metal, glass, wet concrete | None | Roof panel tear-off (S06) | Blender 4.2 LTS | Roof panel separate mesh for destruction | assets/environment/ENV_SHELTER_01/ |
| ENV_POLE_01 | environment | Wooden power poles x2 (10 m), sagging cable, pole-mounted transformer | — (original) | Project-owned | TO_BUILD | .blend | Wood, porcelain, painted metal; wet | Breakable at base for S06 | Pole snap and cable drop (baked) | Blender 4.2 LTS | Transformer must read clearly in sodium light and after arc flash | assets/environment/ENV_POLE_01/ |
| ENV_TUNNEL_01 | environment | Tunnel portal, concrete frame, 120 m tunnel bore with wall lights, rock hillside above | — (original) | Project-owned | TO_BUILD | .blend | Wet concrete, rock face, warm tunnel light | None | Rockfall pieces (S11, S12) | Blender 4.2 LTS | Portal 11 m x 6 m; rock face pre-fractured for collapse | assets/environment/ENV_TUNNEL_01/ |
| ENV_HILLSIDE_01 | environment | Rock cut and hillside terrain around the tunnel approach (station 880–1200) | — (original) | Project-owned | TO_BUILD | .blend | Rock, moss, wet soil | None | Static (destruction pieces separate) | Blender 4.2 LTS | Must support dawn sky lighting and fog | assets/environment/ENV_HILLSIDE_01/ |
| ENV_SKY_01 | environment | World sky/atmosphere setup: night overcast (S01–S10), pre-dawn (S11–S12) | — (original shader) + HDRI_NIGHT_FOREST_01 / HDRI_DAWN_01 | Project-owned + CC0 | TO_BUILD | .blend world shader | — | — | Animated per shot | Blender 4.2 LTS | Volumetric fog/haze built in; keep cost low | assets/environment/ENV_SKY_01/ |

**Notes:** Poly Haven models/HDRI IDs are not yet confirmed one by one. A simple API query
(no login) can list candidates; Agent 2 records exact IDs, sizes and licenses here before
download.

---

## 5. Textures

**Category: textures** — local root `assets/textures/`

| Asset ID | Category | Name | Source URL | License | Download status | File format | Texture status | Rig status | Animation status | Blender compatibility | Quality assessment | Local repository path |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TEX_ASPHALT_02 | textures | Asphalt 02 — PBR set (road surface) | https://polyhaven.com/a/asphalt_02 | CC0 1.0 | **DOWNLOADED** (2K JPG: diff, nor_gl, rough, ao, disp — CC0) | JPG/PNG maps (2K/4K) | albedo, normal, rough, AO (height/disp if offered) | n/a | n/a | 4.2 (image textures) | 2K JPG set, 5 maps; loaded into the wet-asphalt look-dev shader in `blender/environment/corridor_kit/corridor_kit.py` | assets/textures/TEX_ASPHALT_02/ |
| TEX_CONCRETE_DAMAGED_01 | textures | Concrete Floor Damaged 01 — tunnel/portal concrete, shelter base | https://polyhaven.com/a/concrete_floor_damaged_01 | CC0 1.0 | RESEARCH (known to exist) | JPG/PNG maps | albedo, normal, rough, AO, displacement | n/a | n/a | 4.2 | Proven in prior project | assets/textures/TEX_CONCRETE_DAMAGED_01/ |
| TEX_METAL_PLATE | textures | Metal Plate — guardrail, shelter, pole hardware | https://polyhaven.com/a/metal_plate | CC0 1.0 | RESEARCH (known to exist) | JPG/PNG maps | albedo, normal, rough, metallic, AO | n/a | n/a | 4.2 | Proven in prior project; add galvanized/wet variants | assets/textures/TEX_METAL_PLATE/ |
| TEX_CORRUGATED_IRON_02 | textures | Corrugated Iron 02 — shelter roof, tunnel service door | https://polyhaven.com/a/corrugated_iron_02 | CC0 1.0 | RESEARCH (known to exist) | JPG/PNG maps | albedo, normal, rough, AO | n/a | n/a | 4.2 | Proven in prior project | assets/textures/TEX_CORRUGATED_IRON_02/ |
| TEX_BARK_01 | textures | Tree bark (conifer) | https://polyhaven.com/textures (candidates: bark sets) | CC0 1.0 | RESEARCH | JPG/PNG maps | albedo, normal, rough, AO, height | n/a | n/a | 4.2 | Choose set that matches ENV_FOREST_01 trees; 2K min | assets/textures/TEX_BARK_01/ |
| TEX_FOREST_FLOOR_01 | textures | Forest floor: wet soil, needles, moss | https://polyhaven.com/textures or https://ambientcg.com | CC0 1.0 | RESEARCH | JPG/PNG maps | albedo, normal, rough, AO | n/a | n/a | 4.2 | Must read under low blue light; blend with grass/needle scatter | assets/textures/TEX_FOREST_FLOOR_01/ |
| TEX_GRAVEL_01 | textures | Gravel and road dirt (verge, roadside) | https://polyhaven.com/textures or https://ambientcg.com | CC0 1.0 | RESEARCH | JPG/PNG maps | albedo, normal, rough, AO | n/a | n/a | 4.2 | Wet/dry variants | assets/textures/TEX_GRAVEL_01/ |
| TEX_WOOD_SPLINTER_01 | textures | Fresh broken wood (tree interiors, splinters, shelter beams) | https://polyhaven.com/textures or https://ambientcg.com | CC0 1.0 | RESEARCH | JPG/PNG maps | albedo, normal, rough | n/a | n/a | 4.2 | Pale broken wood, not weathered; key for S04 | assets/textures/TEX_WOOD_SPLINTER_01/ |
| TEX_ROADMARK_01 | textures | Worn road paint (white line, edge line, yellow variants) | — (in-house shader/decal) | Project-owned | TO_BUILD | Procedural + decals | Animated wear mask | n/a | n/a | 4.2 | Must look worn and wet, not painted-on | assets/textures/TEX_ROADMARK_01/ |

**Not yet in the register:** rock/cliff texture (extend TEX_GRAVEL_01 or add TEX_ROCK_01),
car paint (in-house procedural), glass (in-house), blood (in-house + decals), skill/skin
from zombie base asset. Add rows before download.

---

## 6. Decals

**Category: textures (decals)** — local root `assets/textures/DECALS/`

| Asset ID | Category | Name | Source URL | License | Download status | File format | Texture status | Rig status | Animation status | Blender compatibility | Quality assessment | Local repository path |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DECAL_GLASS_CRACK_01 | textures | Windshield spider-crack (radial + concentric, with reveal mask) | — (in-house, generated by `scripts/scene_generation/` or hand-painted) | Project-owned | TO_BUILD | PNG 2K RGBA + mask | alpha + roughness + sparkle | n/a | Reveal 2.4 s (S08), static after | 4.2 (image plane + shader) | Must look like laminated auto glass: fine white fracture lines, slight rainbow edge, no hole | assets/textures/DECALS/DECAL_GLASS_CRACK_01/ |
| DECAL_BLOOD_SMEAR_01 | textures | Wiper smear over crack (red-brown streak, wet edge) | — (in-house) | Project-owned | TO_BUILD | PNG 2K RGBA + mask | alpha, gloss variation | n/a | Drag across glass (S09, 3 sweeps) | 4.2 | Must read as dark red liquid, not paint; wet highlights | assets/textures/DECALS/DECAL_BLOOD_SMEAR_01/ |
| DECAL_BLOOD_SPLAT_01 | textures | Impact splatter for bonnet, grille, road (2–3 variants) | https://ambientcg.com (CC0 decal sets) or in-house | CC0 1.0 / Project-owned | RESEARCH | PNG 2K RGBA | alpha, rough | n/a | Static after S08 | 4.2 | Dark red, not orange; matte on asphalt, glossy on paint | assets/textures/DECALS/DECAL_BLOOD_SPLAT_01/ |
| DECAL_ROAD_CRACK_01 | textures | Asphalt crack lines and depth mask (S10 rupture guidance) | — (in-house) | Project-owned | TO_BUILD | PNG 4K RGBA | alpha, depth | n/a | Animated reveal along crack line | 4.2 | Crack geometry must match the 3D slab fracture | assets/textures/DECALS/DECAL_ROAD_CRACK_01/ |
| DECAL_TIRE_WEAR_01 | textures | Wet tire tracks and rubber marks | — (in-house) | Project-owned | TO_BUILD | PNG 2K RGBA | alpha, gloss | n/a | Static per shot | 4.2 | Subtle; do not over-darken asphalt | assets/textures/DECALS/DECAL_TIRE_WEAR_01/ |

---

## 7. HDRIs

**Category: environment (HDRI)** — local root `assets/environment/HDRI_*/`

| Asset ID | Category | Name | Source URL | License | Download status | File format | Texture status | Rig status | Animation status | Blender compatibility | Quality assessment | Local repository path |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HDRI_NIGHT_FOREST_01 | environment | Overcast night sky / forest ambience (low light, heavy cloud) | https://polyhaven.com/hdris (night / overcast candidates; exact ID to confirm) | CC0 1.0 | RESEARCH | .hdr or .exr, 2K–4K | — | n/a | n/a | 4.2 | Must be dark and neutral-cool; no city lights; used for fill and reflections | assets/environment/HDRI_NIGHT_FOREST_01/ |
| HDRI_DAWN_01 | environment | Pre-dawn blue-grey sky with soft horizon glow | https://polyhaven.com/hdris (sunrise/dawn candidates; exact ID to confirm) | CC0 1.0 | RESEARCH | .hdr or .exr, 2K–4K | — | n/a | n/a | 4.2 | Horizon glow must match S11/S12 colour script | assets/environment/HDRI_DAWN_01/ |
| HDRI_STUDIO_01 | environment | Neutral studio HDRI for asset QA and material checks | https://polyhaven.com/hdris (studio candidates; exact ID to confirm) | CC0 1.0 | RESEARCH | .hdr or .exr, 1K–2K | — | n/a | n/a | 4.2 | Only for QA turntables; never in the film | assets/environment/HDRI_STUDIO_01/ |
| HDRI_RAIN_NIGHT_01 | environment | Optional: night sky with visible cloud texture for reflections | https://polyhaven.com/hdris | CC0 1.0 | RESEARCH | .hdr or .exr | — | n/a | n/a | 4.2 | Optional; only if HDRI_NIGHT_FOREST_01 is too flat | assets/environment/HDRI_RAIN_NIGHT_01/ |

---

## 8. Audio

**Category: audio** — local root `assets/audio/`

| Asset ID | Category | Name | Source URL | License | Download status | File format | Texture status | Rig status | Animation status | Blender compatibility | Quality assessment | Local repository path |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AUD_ENGINE_V8_01 | audio | V8 engine loops: idle, low, mid, high, decel, tunnel echo | https://freesound.org (search: "V8 engine", CC0 filter) | CC0 1.0 (per file) | RESEARCH | WAV 48 kHz | n/a | n/a | Loops + pitch layers | n/a | Note: a G-Wagon V8 is a specific sound; an original layered recording is acceptable | assets/audio/AUD_ENGINE_V8_01/ |
| AUD_TIRES_RAIN_01 | audio | Tire hiss, wet road spray, rain on metal and glass, wiper sweep | https://freesound.org (CC0 filter) | CC0 1.0 | RESEARCH | WAV 48 kHz | n/a | n/a | Loops | n/a | Must loop cleanly; no recorded dialogue or music bleed | assets/audio/AUD_TIRES_RAIN_01/ |
| AUD_FOREST_01 | audio | Night forest ambience, wind, wet leaves, distant animals (sparse) | https://freesound.org (CC0 filter) | CC0 1.0 | RESEARCH | WAV 48 kHz | n/a | n/a | Loop | n/a | Low, wide bed; no birdsong that suggests daytime | assets/audio/AUD_FOREST_01/ |
| AUD_MONSTER_01 | audio | Monster vocal set: sub rumble, growl, inhale, full roar (layered and designed in-house) | https://freesound.org (CC0 animal/lion/elephant/walrus layers as raw material) | CC0 1.0 | RESEARCH | WAV 48 kHz | n/a | n/a | Triggered one-shots | n/a | Design (pitch-down, layering, sub layer) is in-house; final roar must be original | assets/audio/AUD_MONSTER_01/ |
| AUD_DESTRUCTION_01 | audio | Tree cracks, falling trunks, rock impacts, guardrail scrape, sheet metal, pole snap, transformer arc, glass crack, rockfall | https://freesound.org (CC0 filter) | CC0 1.0 | RESEARCH | WAV 48 kHz | n/a | n/a | One-shots | n/a | Layer per event; check that each clip is not clipped | assets/audio/AUD_DESTRUCTION_01/ |
| AUD_ZOMBIE_01 | audio | Wet exhale, shuffling steps, intake gasp | https://freesound.org (CC0 filter) or in-house voice/design | CC0 1.0 / Project-owned | RESEARCH | WAV 48 kHz | n/a | n/a | One-shots | n/a | No intelligible words; must not sound comic | assets/audio/AUD_ZOMBIE_01/ |
| AUD_MUSIC_01 | audio | Original score stems or CC0/CC-BY music: tension drone, hit at S10, title pulse | In-house (synth/DAW) preferred; CC0/CC-BY alternative from https://freesound.org or https://freemusicarchive.org | Project-owned / CC0 / CC-BY | TO_BUILD | WAV 48 kHz | n/a | n/a | Timeline-locked | n/a | No licensed film/TV music. Credit any CC-BY track | assets/audio/AUD_MUSIC_01/ |
| AUD_MIX_01 | audio | Final stereo mix, about −16 LUFS, −1 dBTP, 84.0 s | — (in-house) | Project-owned | TO_BUILD | WAV 48 kHz stereo | n/a | n/a | n/a | n/a | Mixed to picture after picture lock | assets/audio/AUD_MIX_01/ |

---

## 9. Summary and credits

| Category | Rows | CANDIDATE / RESEARCH | TO_BUILD (in-house) | DOWNLOADED | VALIDATED |
|---|---|---|---|---|---|
| Vehicle | 5 | 4 | 1 | 0 | 0 |
| Monster | 3 | 1 | 2 | 0 | 0 |
| Zombie | 6 | 5 | 1 | 0 | 0 |
| Environment | 10 | 2 | 8 | 0 | 0 |
| Textures | 9 | 8 | 1 | 0 | 0 |
| Decals | 5 | 1 | 4 | 0 | 0 |
| HDRIs | 4 | 4 | 0 | 0 | 0 |
| Audio | 8 | 6 | 2 | 0 | 0 |
| **Total** | **50** | **31** | **19** | **0** | **0** |

**Credit policy:** CC-BY assets get author name and URL in the film credits and in
`docs/production/CREDITS.md` (Agent 1 creates before release). CC0 assets are credited for
transparency. Tools: Blender (GPL), FFmpeg (LGPL/GPL), Poly Haven (CC0), Freesound
contributors (per-file license).

---

---

## 10. Agent 2 technical addendum (Mission 1, 2026-12-29)

Agent 1's rows above are unchanged. This section records what Agent 2 actually
fetched, imported and measured. Full detail: `docs/asset_research/AGENT2_ASSET_CANDIDATES.md`,
reports in `docs/asset_research/inspect_*.json`. License and source columns remain
Agent 1's responsibility; the license values below repeat what the source page says.

### 10.1 Status changes to existing rows

| Asset ID | Old status | New status | Evidence |
|---|---|---|---|
| `CHAR_WANDERER_01` (Grab3D "Stylized Zombie", candidate B) | CANDIDATE | **DOWNLOADED + IMPORTED** | GLB 14,155,080 B, SHA-256 `882dec71…a8357`; Blender 4.2.23 import: 267,187 tris, 24 bones, `walk_Armature` 0–24, `run_Armature` 0–15, 3 packed images, no shape keys, bbox 1.90 × 2.00 × 2.72 m |
| `CHAR_WANDERER_01` (Vinish.Dev walker, candidate C) | CANDIDATE | **CANDIDATE — direct URL confirmed** | `https://vinish-models.pages.dev/zombies/zombie-walker.glb` answers HTTP 200 without login (not downloaded) |
| `CHAR_WANDERER_01` (Polyy.AI pack, candidate D) | CANDIDATE | **BLOCKED** | itchio page serves login prompts for the free download |
| `VEH_GWAGON_01` (Sketchfab candidates A/B/C) | RESEARCH | **BLOCKED** | Sketchfab downloads need a logged-in browser session; no anonymous download path exists |
| `VEH_GWAGON_01` (BlendSwap "G WAGEN") | RESEARCH | **BLOCKED** | `GET https://blendswap.com/blend/21811/download` returns HTTP 403 to an anonymous request |
| `ENV_FOREST_01` | RESEARCH | **CANDIDATE — IDs confirmed** | Poly Haven `fir_tree_01` (219 MB 2K .blend), `fir_sapling` (12.4 MB), `fir_sapling_medium`, `fern_02` (0.3 MB), `moss_01` (0.2 MB), `grass_medium_01` (1.8 MB), `dead_tree_trunk` (4.8 MB), `bark_debris_01` (12.5 MB), `dry_branches_medium_01` (0.8 MB) — all exist in the API, all CC0 |
| `ENV_ROCKS_01` | RESEARCH | **DOWNLOADED + IMPORTED** (one source piece) | `boulder_01` 2K `.blend` 5,370,331 B, SHA-256 `13d651c2…8a04`; 123,976 tris, 1.27 × 1.83 × 1.00 m; 3 external textures missing (download separately) |
| `HDRI_NIGHT_FOREST_01` | RESEARCH | **DOWNLOADED** | Poly Haven `kloppenheim_07` 2K HDR, 6,651,450 B, SHA-256 `04eae86b…ddb`; categories: outdoor/nature/night/overcast |
| `TEX_ASPHALT_02` … `TEX_CORRUGATED_IRON_02` | RESEARCH | **CANDIDATE — IDs confirmed** | All four exist on Poly Haven with the expected maps; `asphalt_02` 2K set is about 24 MB for 8 maps |
| `AUD_TIRES_RAIN_01`, `AUD_FOREST_01` | RESEARCH | **PARTLY DOWNLOADED** | OpenGameArt CC0 `amb_rain_loop_1.ogg`, 1,593,741 B, 88.6 s, SHA-256 `ae578791…80b0`. No login needed |

### 10.2 New rows added by Agent 2 (technical, all CC0 unless noted)

| Asset ID | Name | Source URL | License | Download status | Format | Textures | Rig | Animation | Blender compatibility | Quality assessment |
|---|---|---|---|---|---|---|---|---|---|---|
| `ENV_TREE_FIR_SAPLING_01` | Poly Haven Fir Sapling | https://polyhaven.com/a/fir_sapling | CC0 1.0 | **DOWNLOADED + IMPORTED** | .blend (2K) | 9 external maps, **missing until fetched separately** | none | none | **4.2.23 OK** | 433k tris, only 1.3 m tall; good undergrowth, not a canopy tree |
| `ENV_TREE_FIR_01` | Poly Haven Fir Tree 01 | https://polyhaven.com/a/fir_tree_01 | CC0 1.0 | CANDIDATE | .blend (2K) | external maps, separate | none | none | expected OK | 219 MB download; confirm mature height and trunk detail |
| `ENV_TREE_FIR_SAPLING_MED_01` | Poly Haven Fir Sapling Medium | https://polyhaven.com/a/fir_sapling_medium | CC0 1.0 | CANDIDATE | .blend (2K) | separate | none | none | expected OK | mid-size tree |
| `ENV_FERN_02` | Poly Haven Fern 02 | https://polyhaven.com/a/fern_02 | CC0 1.0 | CANDIDATE | .blend (2K) | separate | none | wind via shader | expected OK | 0.3 MB, cheap forest floor |
| `ENV_MOSS_01` | Poly Haven Moss 01 | https://polyhaven.com/a/moss_01 | CC0 1.0 | CANDIDATE | .blend (2K) | separate | none | none | expected OK | 0.2 MB ground cover |
| `ENV_GRASS_MEDIUM_01` | Poly Haven Grass Medium 01 | https://polyhaven.com/a/grass_medium_01 | CC0 1.0 | CANDIDATE | .blend (2K) | separate | none | none | expected OK | verge grass |
| `ENV_DEAD_TREE_TRUNK_01` | Poly Haven Dead Tree Trunk | https://polyhaven.com/a/dead_tree_trunk | CC0 1.0 | CANDIDATE | .blend (2K) | separate | none | none | expected OK | fallen logs for S04 |
| `ENV_BARK_DEBRIS_01` | Poly Haven Bark Debris 01 | https://polyhaven.com/a/bark_debris_01 | CC0 1.0 | CANDIDATE | .blend (2K) | separate | none | none | expected OK | S04 splinter source |
| `ENV_DRY_BRANCHES_01` | Poly Haven Dry Branches Medium 01 | https://polyhaven.com/a/dry_branches_medium_01 | CC0 1.0 | CANDIDATE | .blend (2K) | separate | none | none | expected OK | S04/S05 debris |
| `ENV_ROCK_BOULDER_01` | Poly Haven Boulder 01 | https://polyhaven.com/a/boulder_01 | CC0 1.0 | **DOWNLOADED + IMPORTED** | .blend (2K) | 3 external maps, missing until fetched | none | rigid body prep | **4.2.23 OK** | 124k tris, photogrammetry grade |
| `ENV_POLE_POLYHAVEN_01` | Poly Haven Modular Electricity Poles | https://polyhaven.com/a/modular_electricity_poles | CC0 1.0 | CANDIDATE | .blend (2K) | separate | none | breakable prep | expected OK | base for S06 `ENV_POLE_01/02` |
| `HDRI_NIGHT_OVERCAST_02` | Poly Haven Satara Night (no lamps) | https://polyhaven.com/a/satara_night_no_lamps | CC0 1.0 | CANDIDATE | .hdr / .exr 2K | n/a | n/a | n/a | n/a | clean dark sky variant |
| `HDRI_NIGHT_MOONLIT_01` | Poly Haven Narrow Moonlit Road | https://polyhaven.com/a/narrow_moonlit_road | CC0 1.0 | CANDIDATE | .hdr / .exr 2K | n/a | n/a | n/a | n/a | moonlit road reference and reflections |
| `HDRI_DAWN_02` | Poly Haven Aarfontein Dawn | https://polyhaven.com/a/aarfontein_dawn | CC0 1.0 | CANDIDATE | .hdr / .exr 2K | n/a | n/a | n/a | n/a | S11/S12 pre-dawn candidate; check the horizon glow against the colour script |
| `TEX_PINE_BARK_01` | Poly Haven Pine Bark | https://polyhaven.com/a/pine_bark | CC0 1.0 | CANDIDATE | JPG/PNG maps 2K | full set | n/a | n/a | n/a | matches the pine forest set |
| `TEX_FOREST_FLOOR_02` | Poly Haven Forest Ground 04 | https://polyhaven.com/a/forest_ground_04 | CC0 1.0 | CANDIDATE | JPG maps 2K | full set | n/a | n/a | n/a | needles and moss |
| `TEX_GRAVEL_02` | Poly Haven Gravel Floor | https://polyhaven.com/a/gravel_floor | CC0 1.0 | CANDIDATE | JPG maps 2K | full set | n/a | n/a | n/a | verge and rubble |
| `TEX_ROCK_MOSSY_01` | Poly Haven Mossy Rock | https://polyhaven.com/a/mossy_rock | CC0 1.0 | CANDIDATE | JPG maps 2K | full set | n/a | n/a | n/a | S10/S11 rock face |
| `TEX_ASPHALT_AMBIENTCG_01` | ambientCG Asphalt 033 (backup) | https://ambientcg.com/view?id=Asphalt033 | CC0 1.0 | CANDIDATE | ZIP of maps, 2K–4K | full set | n/a | n/a | n/a | backup if Poly Haven asphalt fails the wet test |
| `AUD_RAIN_AMBIENCE_01` | OpenGameArt amb_rain_loop_1 | https://opengameart.org/content/amb-rain-loop-1 | CC0 1.0 | **DOWNLOADED** | OGG 88.6 s | n/a | n/a | loop | n/a | clean rain bed for S01–S10 |
| `AUD_RAIN_ROOF_01` | OpenGameArt moderate rain on tin roof loop | https://opengameart.org/content/moderate-rain-tin-roof-loop | CC0 1.0 | CANDIDATE | OGG/WAV | n/a | n/a | loop | n/a | S02 rain on the car roof |
| `AUD_SPLASH_SFX_01` | OpenGameArt 40 CC0 water splash / slime SFX | https://opengameart.org/content/40-cc0-water-splash-slime-sfx | CC0 1.0 | CANDIDATE | OGG/WAV | n/a | n/a | one-shots | n/a | tyre spray and wet impacts |

### 10.3 Technical notes for everyone

1. **Poly Haven `.blend` models do not contain their textures.** Fetch the maps
   from the Poly Haven files API into `textures/` beside the `.blend`, or the
   materials render magenta. Verified on `fir_sapling` and `boulder_01`.
2. **The Grab3D `.blend` is a Blender 5.0 file** (decompressed header
   `BLENDER17-01v050`) and cannot be opened in 4.2.23. Use the **GLB**.
3. **The tested zombie is not at production scale** (2.72 m bounding box with a
   helper object). Cleanup is required before any shot use.
4. **Sizes that matter for disk and artifacts:** `fir_tree_01` 219 MB, a 2K
   texture set about 24 MB, the zombie GLB 14 MB. Nothing from `assets/` goes
   into git.

---

*End of Asset Manifest v1.0. Update statuses as assets are fetched and validated.*
