# AGENT 2 — FREE ASSET CANDIDATES AND DOWNLOAD PLAN (Mission 1)

| Field | Value |
|---|---|
| Owner | Agent 2 — Technical Director |
| Date | 2026-12-29 |
| Status | Research complete for the login-free sources. Four assets downloaded and three inspected. Fetch script added (T-013) |
| Register | `ASSET_MANIFEST.md` (Agent 1 owns licenses; Agent 2 owns technical columns) |
| Rule | Nothing is bought. No login is bypassed. A download that needs an account is marked `BLOCKED` and never faked |

Every fact below was checked with a real request or a real Blender 4.2.23 import.
Where something was not checked, it says so.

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
| Triangles | 124,156 |
| Materials / images | 1 / 3 |
| Bounding box | 1.27 × 1.83 × 1.00 m |
| Missing external files | 3 textures |

## 3. Fetch script and workflow (T-013)

`scripts/asset_validation/fetch_free_assets.sh` fetches the five assets above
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

## 4. What is still not proven

- `validate-assets.yml` has not run on a GitHub runner yet.
- The `fir_sapling` fetch has not been repeated with its texture includes.
- The Grab3D GLB is downloaded but not yet inspected after the fetch script
  change.

## 5. Sources checked with a login wall (recorded, not used)

| Source | State |
|---|---|
| Sketchfab | Login required for download |
| BlendSwap | Login required |
| Polyy.AI itchio | Account required |
| Freesound | Account required |

## 6. Asset wish list for later shots

| Asset | Shots | Use |
|---|---|---|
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

## 7. Assets that are still open

| Category | State |
|---|---|
| G-Wagon hero mesh | **RESOLVED by D-028** (real CC-BY model via archive.org, imported by Agent 1) |
| COLOSSUS | Blockout done (D-031); sculpt and rig open |
| Wanderer base | Downloaded and inspected; needs cleanup and the S08 deformation test |
| Forest set | 2 of 11 pieces fetched by script; the mature tree is a 219 MB download |
| Textures | 0 of ~15 sets downloaded (sizes known); the asphalt set came with the G-Wagon work |
| HDRIs | 1 of 5 in the fetch list (night overcast), not yet in a scene |
| Audio | 1 of ~20 files in the fetch list (rain bed) |
| Guardrail, shelter, tunnel portal | In-house build; S12 portal blockout exists |
