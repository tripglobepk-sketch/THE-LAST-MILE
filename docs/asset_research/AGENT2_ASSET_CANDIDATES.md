# AGENT 2 — FREE ASSET CANDIDATES AND DOWNLOAD PLAN (Mission 1)

| Field | Value |
|---|---|
| Owner | Agent 2 — Technical Director |
| Date | 2026-12-29 |
| Status | Research complete for the login-free sources. Four assets downloaded and three inspected |
| Register | `ASSET_MANIFEST.md` (Agent 1 owns licenses; Agent 2 owns technical columns) |
| Rule | Nothing is bought. No login is bypassed. A download that needs an account is marked `BLOCKED` and never faked |

Every fact below was checked in this session with a real request or a real
Blender 4.2.23 import. Where something was not checked, it says so.

---

## 1. What was actually downloaded and inspected

| Asset | Source | File | Bytes | SHA-256 | Inspection |
|---|---|---|---|---|---|
| `CHAR_WANDERER_01` candidate (Grab3D "Stylized Zombie", rigged) | https://grab3d.com/dl/stylized-zombie-rigged/stylized-zombie-rigged.glb | GLB | 14,155,080 | (see `SHA256SUMS` below) | **Imported and inspected in Blender 4.2.23** |
| `ENV_TREE_FIR_SAPLING_01` (Poly Haven `fir_sapling`) | https://dl.polyhaven.org/file/ph-assets/Models/blend/2k/fir_sapling/fir_sapling_2k.blend | .blend | 12,383,763 | `80e41096cffc50caf229e6f1bb7d35cc3de82c9b026945b52f7c5cebe6451985` | **Imported and inspected** |
| `ENV_ROCK_BOULDER_01` (Poly Haven `boulder_01`) | https://dl.polyhaven.org/file/ph-assets/Models/blend/2k/boulder_01/boulder_01_2k.blend | .blend | 5,370,331 | `13d651c28c309476cd89bbf8fbc722327b8a8597a467a70fc1f7c46454a38a04` | **Imported and inspected** |
| `HDRI_NIGHT_FOREST_01` candidate (Poly Haven `kloppenheim_07`, 2K HDR) | https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/2k/kloppenheim_07_2k.hdr | .hdr | 6,651,450 | `04eae86b996143caafef09e9fa07bd1463d35b8a93289a101ed7714ad7035ddb` | Downloaded; not yet used in a scene |
| `AUD_RAIN_AMBIENCE_01` (OpenGameArt CC0 `amb_rain_loop_1`) | https://opengameart.org/sites/default/files/amb_rain_loop_1.ogg | OGG | 1,593,741 | `ae578791d46218d180a0e3aebefb5d621dbdd3f1627899c25210379f57d480b0` | Downloaded; `ffprobe` reports 88.6 s, 144 kbps |

`SHA256SUMS` reference for the downloaded files:

```
882dec718fe84383e45affb57b82fa981621b3ddcef0aabaf38c08b6271a8357  zombie_grab3d.blend    (Blender 5.0 format, unusable in 4.2)
ae578791d46218d180a0e3aebefb5d621dbdd3f1627899c25210379f57d480b0  amb_rain_loop_1.ogg
13d651c28c309476cd89bbf8fbc722327b8a8597a467a70fc1f7c46454a38a04  boulder_01_2k.blend
80e41096cffc50caf229e6f1bb7d35cc3de82c9b026945b52f7c5cebe6451985  fir_sapling_2k.blend
04eae86b996143caafef09e9fa07bd1463d35b8a93289a101ed7714ad7035ddb  kloppenheim_07_2k.hdr
```

These files stay outside git (`assets/` is ignored by `.gitignore`). They are
re-fetched by URL. Machine-readable inspection reports are committed as
`docs/asset_research/inspect_*.json`.

## 2. Inspection findings (facts from Blender 4.2.23)

### 2.1 Grab3D "Stylized Zombie" (rigged) — the only tested zombie candidate

| Field | Result |
|---|---|
| File used | `stylized-zombie-rigged.glb` (the `.blend` download is unusable, see below) |
| Mesh objects | 2 |
| Triangles | **267,187** |
| Materials | 1 |
| Embedded images | 3 (base colour, metallic-roughness, normal) — packed in the GLB, no missing files |
| Armature | **24 bones** |
| Actions | `walk_Armature` frames 0–24, `run_Armature` frames 0–15 |
| Shape keys | none |
| Bounding box | 1.90 × 2.00 × 2.72 m — **not** production scale. Needs removal of a helper object and a scale to 1.75 m |
| Verdict | Usable base mesh with a real rig and a walk and run cycle. 24 bones is a game rig: no facial rig, no finger detail, likely no clean shoulder deformation for the S08 slow-motion close-up. Good for S07 (distance), risky for S08 |

**Important blocker found:** the `.blend` download from the same page is a
Zstandard-compressed file whose decompressed header is `BLENDER17-01v050` — a
**Blender 5.0** file. Blender 4.2.23 refuses it ("not a blend file"). Use the
**GLB** and import it. This is recorded so nobody wastes time on the `.blend`.

### 2.2 Poly Haven `fir_sapling` (CC0)

| Field | Result |
|---|---|
| Mesh objects | 3 |
| Triangles | 433,021 |
| Materials / images | 2 / 9 |
| Bounding box | 2.74 × 0.83 × 1.30 m — this is a **sapling**, not a 25–40 m forest tree |
| Missing external files | **9 textures** (`//textures/fir_sapling_*_2k.png`), because the Poly Haven `.blend` references textures that are separate downloads |

**Important finding:** a Poly Haven model `.blend` does **not** contain its
textures. The fetch script must download the texture maps as well (they are
separate entries in the Poly Haven files API) and place them in `textures/`
beside the `.blend`. Without that, materials render magenta.

### 2.3 Poly Haven `boulder_01` (CC0)

| Field | Result |
|---|---|
| Mesh objects | 4 |
| Triangles | 123,976 |
| Materials / images | 1 / 3 |
| Bounding box | 1.27 × 1.83 × 1.00 m |
| Missing external files | 3 textures (`boulder_01_diff_2k.jpg`, `nor_gl_2k.exr`, `rough_2k.exr`) |
| Verdict | Photogrammetry-grade rock, good for S10 rubble and S11 rockfall source pieces. Needs fracture preparation |

## 3. Category plan, in production priority order

### 3.1 G-Wagon (`VEH_GWAGON_01`) — **the hardest gap**

| Candidate | URL | License | Download availability | Status |
|---|---|---|---|---|
| Sketchfab "AMG Brabus" (Agent 1's first pick) | https://sketchfab.com/3d-models/mercedes-benz-g-class-amg-brabus-model-1480dab3f0c74dc0a262154ec508e7e0 | CC-BY 4.0 | **Requires a logged-in Sketchfab account in a browser** | **BLOCKED** for Agent 2 |
| Sketchfab "Mercedes Benz G class" (Billi 413k tris, 2k textures) | https://sketchfab.com/3d-models/mercedes-benz-g-class-ba2cc54ca9f54f28980d8a9d7f1389fa | CC-BY 4.0 | Login required; the description also points to FAB (paid) | **BLOCKED** |
| Sketchfab "G63 AMG Low Poly" (2.8k tris) | https://sketchfab.com/3d-models/mercedes-benz-g-class-g63-amg-low-poly-106dc455f32a4e11b3c466a2afc1daa3 | CC-BY 4.0 | Login required; far too low detail anyway | **BLOCKED / REJECTED** |
| BlendSwap "G WAGEN" | https://blendswap.com/blend/21811 | CC-BY 4.0 | `GET /blend/21811/download` returns **HTTP 403** to an anonymous request | **BLOCKED** (sign-in) |
| Meshy.ai community G-Wagon models | https://www.meshy.ai/tags/gwagen | "CC0 per ToS" for community models | Account needed to download; AI-generated topology, unverified | **BLOCKED / not recommended** |

No login-free CC0/CC-BY G-Wagon with good exterior geometry was found.

**Options, for Agent 1 to choose:**

| Option | Work | Quality | Risk |
|---|---|---|---|
| A. Owner downloads a CC-BY Sketchfab model in a browser and commits it via PR (allowed: binaries go to a Release or are fetched from a URL) | Low for Agent 2, one manual step for the owner | Highest chance of a convincing hero car | Needs the owner's 10 minutes; license row must be completed first |
| B. Agent 2 builds a scripted G-Class body in-house (lofted boxy body, separate doors, flares, grille, round headlights, spare wheel, wheels/suspension) | High (several sessions) | Very controllable, exactly the silhouette the film needs; no license risk | Does not capture real panel detail; needs care on the front end |
| C. Blockout now, swap the final mesh later | Low now | Keeps the pipeline moving | Must not be rendered as final |

**Recommendation (Agent 2):** ask the owner for one manual download (Option A)
but start Option B's blockout immediately, because every shot needs *a* car and
a blockout is needed for the animatic either way. This is written as a proposed
decision (D-022) and is Agent 1's call.

### 3.2 COLOSSUS (`CHAR_COLOSSUS_01`) — in-house confirmed

Searches found no login-free, photoreal, rigged giant creature with a clean
license. Free login-free creature packs (for example Quaternius "Ultimate
Monsters", page reachable, download through a Google Drive folder, CC0) are
**stylized low-poly** and are acceptable only as **rig/motion reference or
blockout**, never as the final COLOSSUS.

Plan: scripted base mesh + rig + procedural bark/moss hide, as already recorded
in `ASSET_MANIFEST.md` §2. The creature is silhouette-first: 16–18 m at the
shoulder, knuckle-run, long forelimbs, antler/branch crown. Detail budget goes to
S04, S08 and S09 close frames only.

### 3.3 Wanderer (`CHAR_WANDERER_01`)

| Candidate | URL | License | Download | Verified fate |
|---|---|---|---|---|
| Grab3D rigged zombie (GLB) | https://grab3d.com/dl/stylized-zombie-rigged/stylized-zombie-rigged.glb | CC0 (as listed) | **Direct, no login** | **DOWNLOADED + IMPORTED**: 267k tris, 24 bones, walk + run. Best technical candidate |
| Vinish.Dev zombie walker | https://vinish-models.pages.dev/zombies/zombie-walker.glb (12 variants listed at https://vinish.dev/free-3d-models/zombies) | CC-BY 4.0 | **Direct, no login**, HTTP 200 | Not downloaded. Mixamo bone names, up to 8 clips. Good CC-BY backup |
| Quaternius Animated Zombie Pack | https://quaternius.com/packs/animatedzombie.html | CC0 1.0 | Page reachable; download is a Google Drive folder (manual click) | Not downloaded. Stylized low-poly; motion reference only |
| Polyy.AI 16-zombie pack | https://polyyai.itch.io/3d-zombies-pack | CC0 | itchio page shows login prompts for the free download | **BLOCKED** (account) |
| BlendSwap "Big Rigged Low Poly Zombie" | https://blendswap.com/blend/16076 | CC-BY 4.0 | Sign-in required (same 403 pattern) | **BLOCKED** |

**Recommendation:** Grab3D rigged zombie as the base (needs cleanup: remove the
2 m helper object, scale to 1.75 m, verify shoulder deformation), Vinish.Dev
walker as the CC-BY alternative if Grab3D deforms badly in the S08 test.

### 3.4 Forest, trees, ground cover (all Poly Haven, CC0, verified to exist)

| Purpose | Poly Haven ID | Format | 2K `.blend` size | Notes |
|---|---|---|---|---|
| Mature conifer (hero tree source) | `fir_tree_01` | .blend | **219 MB** | Big. One download, then instance it. Confirm height before use |
| Sapling | `fir_sapling` | .blend | 12.4 MB | Tested; 433k tris; only 1.3 m tall |
| Sapling, larger | `fir_sapling_medium` | .blend | 12.4 MB | Not tested |
| Dead trunk | `dead_tree_trunk` | .blend | 4.8 MB | Forest floor dressing |
| Fern | `fern_02` | .blend | 0.3 MB | Undergrowth |
| Moss | `moss_01` | .blend | 0.2 MB | Ground cover |
| Grass | `grass_medium_01` | .blend | 1.8 MB | Verge |
| Bark debris | `bark_debris_01` | .blend | 12.5 MB | S04 splinters |
| Dead branches | `dry_branches_medium_01` | .blend | 0.8 MB | Forest floor |
| Rock | `boulder_01` | .blend | 5.4 MB | Tested; 124k tris |
| Power poles | `modular_electricity_poles` | .blend | 3.3 MB | Good base for S06 `ENV_POLE_01/02`; restyle and make it breakable |

The Poly Haven "pine forest" collection is the right family: all IDs above carry
the `collection: pine_forest` tag or belong to that set.

**Gap:** a 25–40 m trunk-detail tree for the S04 hero snap. `fir_tree_01` is the
only mature option found; if its trunk does not hold up at close range, the hero
tree is built in-house (trunk + branch cards) and dressed with `pine_bark`
texture.

### 3.5 Highway and roadside props

| Asset | Plan | Status |
|---|---|---|
| Road surface | In-house spline ribbon (built in Mission 1) + `asphalt_02` PBR | Road geometry **BUILT**, texture pending |
| Guardrail (W-beam) | In-house (box W-profile + posts); no free W-beam found in one pass | `TO_BUILD` |
| Chevron sign, ROUTE 9 marker, reflector posts | In-house | `TO_BUILD` |
| Bus shelter | In-house | `TO_BUILD` |
| Power poles + transformer | `modular_electricity_poles` (CC0) as a base, restyled and breakable | Candidate |
| Tunnel portal, bore, hillside, rock cut | In-house | `TO_BUILD` |

### 3.6 Materials and textures (Poly Haven, CC0, all verified to exist)

| Need | Poly Haven ID | 2K set size (approx) |
|---|---|---|
| Road asphalt | `asphalt_02` | **24 MB for 8 maps** at 2K |
| Worn asphalt variant | `asphalt_07`, `worn_asphalt` | similar |
| Tunnel / portal concrete | `concrete_floor_damaged_01` | similar |
| Guardrail / shelter metal | `metal_plate` | similar |
| Shelter roof | `corrugated_iron_02` | similar |
| Conifer bark | `pine_bark`, `bark_brown_01` | similar |
| Forest ground (needles, moss) | `forest_floor`, `forest_ground_04`, `moss_wood` | similar |
| Gravel verge | `gravel`, `gravel_floor`, `rocky_gravel` | similar |
| Rock face / cliff | `mossy_rock`, `rock_pitted_mossy`, `cliff_side` | similar |

**Important:** Poly Haven texture sets must be downloaded with a clear convention:
2K for most, 4K only for the road and hero vehicle. At ~24 MB per 2K set, 15
sets is about 360 MB of downloads — fine on disk, but it must never enter git.

Alternative source, also verified reachable without login: **ambientCG**
(`https://ambientcg.com/api/v2/full_json`). CC0. Verified IDs: `Asphalt033`,
`Road012A`, `Road007`, `Concrete049`. Use it when Poly Haven has no match.

### 3.7 HDRIs (Poly Haven, CC0, verified to exist)

| Use | Poly Haven ID | Category check | 2K size |
|---|---|---|---|
| Night, overcast, natural + faint artificial light | **`kloppenheim_07`** | outdoor / skies / nature / night / overcast | **6.65 MB HDR — downloaded** |
| Night, clear, no lamps (clean sky) | `satara_night_no_lamps` | outdoor / skies / nature / night / clear | not downloaded |
| Night, moonlit road feel | `narrow_moonlit_road` | outdoor / nature / night / clear | not downloaded |
| Dark, low contrast night | `moonless_golf`, `dikhololo_night` | outdoor / nature / night | not downloaded |
| Pre-dawn | `aarfontein_dawn` | outdoor / nature / sunrise-sunset | not downloaded |

Use the HDRI for sky fill and reflections only; the film's fog and headlight
looks are shader/volume work, not HDRI lighting.

### 3.8 Audio (OpenGameArt, CC0, no login)

| Need | Verified item | Download | Notes |
|---|---|---|---|
| Rain ambience loop | `https://opengameart.org/content/amb-rain-loop-1` → `amb_rain_loop_1.ogg` | **Direct, downloaded**, 88.6 s, CC0 | Clean loop bed for S01–S10 |
| Rain loop variant | `https://opengameart.org/content/rain-loopable` (`Rain OGG.zip`) | Direct link exists, CC0, not downloaded | Spare |
| Rain on metal / roof | `https://opengameart.org/content/moderate-rain-tin-roof-loop` | Direct, CC0 (checked in the same search) | S02 roof rain |
| Splash / slime SFX loops | `https://opengameart.org/content/40-cc0-water-splash-slime-sfx` | Direct, CC0 | Spray and blood wet hits |
| Engine, monster vocal, impacts, glass | Not yet sourced | — | Freesound has the material but needs an account; use OpenGameArt "CC0 SFX" packs and in-house sound design instead |

**Decision for Agent 1:** Freesound is login-gated. Either the owner downloads
the engine/impact layers, or the sound design is built from OpenGameArt CC0
packs plus in-house synthesis. Audio is not needed before picture lock.

## 4. Download plan (what the fetch script will do)

1. Read a small manifest (`scripts/asset_validation/free_asset_sources.json`,
   to be written with Agent 1's approved rows) with: asset id, URL, expected
   bytes, expected SHA-256, license id, and required texture maps.
2. Download to `assets/_downloads/<asset>/` with `curl -fL --retry`.
3. Verify size and SHA-256. Fail loudly on mismatch.
4. Extract or copy into `assets/<category>/<ASSET_ID>/`.
5. Fetch the separate Poly Haven texture maps into `textures/` beside the
   `.blend` so the materials resolve.
6. Run `scripts/asset_validation/inspect_asset.py` and store the JSON report.
7. Never write to git: `assets/` and `_downloads/` are ignored.

Checksums are recorded on the **first** verified download; from then on the
checksum in the manifest is the contract.

**Status (T-013, 2026-12-29).** Done as `scripts/asset_validation/fetch_free_assets.sh`,
with one change from the plan above: the manifest is a small table inside the script
instead of a separate JSON file, and the Poly Haven texture maps (step 5) are resolved
from the public files API `api.polyhaven.com/files/<slug>` so their URLs are never
hard-coded. The script does steps 2, 3 and 5 and writes `SHA256SUMS`; step 6 runs in
`.github/workflows/validate-assets.yml`. See §7.

## 5. Exact owner actions needed

1. Download one CC-BY G-Wagon model that passes the license rule (Sketchfab or
   BlendSwap with an account) and tell Agent 1 the author name and URL for the
   credits and the license row. This is the only blocking asset for M4.
2. Confirm whether the Freesound account route is acceptable for the audio
   layers, or whether audio must come from OpenGameArt CC0 and in-house design.
3. Confirm the Grab3D zombie license text (CC0 as displayed) before it becomes
   the production base.

## 5a. Intended shot usage of the verified candidates

| Candidate | Intended shots | Role |
|---|---|---|
| Grab3D zombie GLB | S07, S08, S09 (residual) | `CHAR_WANDERER_01` base mesh and walk/run cycles; needs cleanup and a deformation test |
| Vinish.Dev walker GLB | backup for S07/S08 | Alternative base if the Grab3D rig fails the close-up test |
| Poly Haven `fir_tree_01` | S01, S03, S04, S06, S09–S11 | Canopy tree source for instancing; also base for the S04 hero tree if the trunk holds up |
| Poly Haven `fir_sapling`, `fir_sapling_medium`, `fern_02`, `moss_01`, `grass_medium_01`, `dead_tree_trunk`, `dry_branches_medium_01` | S03, S04, S05, S10, S11 | Forest floor, verge and debris dressing |
| Poly Haven `bark_debris_01` | S04, S05 | Splinter and bark-chip source |
| Poly Haven `boulder_01` | S10, S11, S12 | Rubble and rockfall source pieces |
| Poly Haven `modular_electricity_poles` | S06 | Base for the S06 power poles and transformer |
| `kloppenheim_07` HDRI | S01–S10 | Night overcast sky fill and reflections |
| `aarfontein_dawn` HDRI | S11, S12 | Pre-dawn sky fill (check the colour against the S11/S12 lighting notes) |
| `asphalt_02` | all | Road surface material |
| `concrete_floor_damaged_01`, `metal_plate`, `corrugated_iron_02` | S06, S11, S12 | Tunnel and portal concrete, guardrail and shelter metal, shelter roof |
| `pine_bark`, `forest_floor`/`forest_ground_04`, `gravel`, `mossy_rock` | S03–S11 | Bark for the hero tree, forest floor, verge gravel, rock face |
| `amb_rain_loop_1.ogg`, `moderate-rain-tin-roof-loop`, splash pack | S01–S12 | Rain bed, rain on the roof and windscreen, splashes |

## 6. Assets that are still open

| Category | State |
|---|---|
| G-Wagon hero mesh | **RESOLVED by D-028** — real CC-BY model via archive.org, imported by Agent 1 |
| COLOSSUS | In-house build, not started |
| Wanderer base | Downloaded and inspected; needs cleanup and a deformation test |
| Forest set | 3 of 11 pieces downloaded and inspected; the mature tree is a 219 MB download |
| Textures | 0 of ~15 sets downloaded (sizes known) |
| HDRIs | 1 of 5 downloaded (night overcast), not yet in a scene |
| Audio | 1 of ~20 files downloaded (rain bed) |
| Guardrail, shelter, tunnel portal | In-house build; S12 portal blockout exists |

## 7. Fetch script and workflow (T-013)

`scripts/asset_validation/fetch_free_assets.sh` fetches the five assets in §1
from the login-free URLs. For a Poly Haven model it reads
`https://api.polyhaven.com/files/<slug>` and downloads the 2K `.blend` plus
every texture include, so the files land in the paths the `.blend` expects.

```
bash scripts/asset_validation/fetch_free_assets.sh --list
bash scripts/asset_validation/fetch_free_assets.sh --dest build/assets
bash scripts/asset_validation/fetch_free_assets.sh --dest build/assets --only ENV_ROCK_BOULDER_01
bash scripts/asset_validation/fetch_free_assets.sh --dest build/assets --verify-only
```

Measured on the agent VM (2026-12-29): `ENV_ROCK_BOULDER_01` and
`AUD_RAIN_AMBIENCE_01` = 5 files, 21,856,157 bytes; a second run with
`--verify-only` passed; a missing file exits 1 with
`FETCH_FAILED ... is missing`. The re-fetched boulder was opened in Blender
4.2.23 with `inspect_asset.py`: 4 mesh objects, 124,156 triangles, 1 material,
3 images, **`missing_external_files: []`** — the texture include fix works.

`.github/workflows/validate-assets.yml` runs the fetch, re-checks the files,
opens every `.blend`/`.glb` in Blender 4.2 and fails when a report shows a
missing external file.

Still not proven: `validate-assets.yml` has not run on a GitHub runner yet, and
the `fir_sapling` fetch has not been repeated with its texture includes.
