# THE LAST MILE — TECHNICAL SPECIFICATION

| Field | Value |
|---|---|
| Version | 1.0 (Foundation, Mission 0) |
| Owner | Agent 2 — Technical Director (implementation). Agent 1 wrote this baseline. |
| Status | Baseline architecture. Agent 2 must verify every item marked **TO VERIFY**. |
| Companion docs | `PROJECT_BIBLE.md`, `SHOT_LIST.md`, `QUALITY_STANDARDS.md`, `DECISIONS.md` |

**Verification legend**

| Tag | Meaning |
|---|---|
| **VERIFIED** | Confirmed by inspection in this session, or by a measured run of the team's own prior project (`hollywood-zero-budget-superhero-fight`) |
| **DOCS** | Stated in official GitHub documentation (checked 2026-12-29) |
| **TO VERIFY** | Not yet tested here. Agent 2 must test and record the result |

This document designs the pipeline. Agent 2 implements it. Where this spec and a measured
test disagree, the measurement wins and `DECISIONS.md` records the change.

---

## 1. Environment baseline (inspected 2026-12-29, Agent 1 session)

### 1.1 Agent workspace VM (this Freebuff chat environment)

| Item | Result | Tag |
|---|---|---|
| OS | Linux x86_64 container | VERIFIED |
| CPU / RAM | 2 vCPU / 4.0 GiB | VERIFIED |
| Disk free | 8.0 GB on `/workspace` | VERIFIED |
| Git | 2.43.0; worktree of `/workspace/repo.git`; no remote; no push credential in env | VERIFIED |
| GitHub access | Through the connected GitHub app only (account `tripglobepk-sketch`). No `gh` CLI, no SSH key, no token | VERIFIED |
| Python | 3.12.3 (system) | VERIFIED |
| FFmpeg | 7.0.2 static (auto-installed) | VERIFIED |
| Blender | **Not installed** in this VM | VERIFIED |
| GitHub Actions | Repo exists; no workflow has run yet; Actions status **TO VERIFY** | TO VERIFY |
| Other tools | curl, wget, jq, unzip, node, npm available | VERIFIED |

The Agent 1 VM is a **documentation and coordination** environment. It is not sized for
Cycles rendering (2 cores, 4 GB RAM, 8 GB disk, no Blender). Production rendering is
designed for GitHub Actions runners and other machines with Blender 4.2 LTS.

### 1.2 GitHub-hosted runner facts (for a **public** repository)

| Item | Value | Tag |
|---|---|---|
| Standard Linux label | `ubuntu-latest` (Ubuntu 24.04 image) | DOCS |
| CPU / RAM / SSD | 4 vCPU / 16 GB RAM / 14 GB SSD (public repo; private repo = 2 vCPU / 8 GB) | DOCS |
| Cost | Free and unlimited for standard runners on public repos | DOCS |
| Job execution limit | 6 hours per job (hard limit on hosted runners) | DOCS |
| Workflow run limit | 35 days including waiting | DOCS |
| Artifact storage (GitHub Free plan) | 500 MB per account, shared with Packages | DOCS |
| Default artifact/log retention | 90 days (public repo; can be set to 1 day) | DOCS |
| Prior measured result (team's own project) | 1280×720, Cycles CPU, 32 samples, dusty rooftop: 20-frame chunks took 12.9–45.5 min; slowest job = 45.5 min | VERIFIED (measured) |
| **Measured runner (2026-12-29, run 52551198842)** | **Ubuntu 26.04.1 LTS**, image `ubuntu26` 20261214.36.1, **AMD EPYC 9V74, 4 logical cores**, **15.61 GiB RAM**, 3.0 GiB swap, **92.2 GB free disk**, Python 3.14.4. No GPU | **VERIFIED (measured on the runner)** |
| Blender install on the runner | 19 s for the 350 MB download + extract; no extra system libraries needed | **VERIFIED** |
| Stand-in corridor probe at 1080p | 16 samples + OIDN, CPU: **54.44 s/frame** on one runner instance, **84.90 s/frame** on another (same commit). Peak RSS 1.96 GB. **Run-to-run variance about 1.55×** | **VERIFIED (measured, not a film shot)** |
| This film's real 1080p cost per frame | Unknown until a real shot is built; the stand-in is a lower bound | **TO VERIFY per shot** |

**Budget rule:** artifact storage is the tight limit (500 MB account-wide, shared with
other projects in this GitHub account). Frame artifacts are large. Therefore: frame
artifacts use `retention-days: 1`, are compressed, and are deleted or overwritten by the
next run. Do not store final frames in artifacts or git. The final film goes to a GitHub
Release.

### 1.3 Software versions (pin these)

| Tool | Version | Where | Tag |
|---|---|---|---|
| Blender | 4.2 LTS, portable Linux x64 build `4.2.23` (`blender-4.2.23-linux-x64.tar.xz`, 350,707,672 B) | Installed by `scripts/utilities/setup_env.sh` into `$HOME/lm_tools` (override with `LM_TOOLS_DIR`) | **VERIFIED**: downloaded on the runner and on the agent VM; `blender --version` = `4.2.23 LTS`, build hash `d0cbe84903e8`. It is the newest 4.2.x on `download.blender.org` |
| MPFB (MakeHuman plugin) | 2.0.18 (zip from extensions.blender.org) | Optional, only if used for the zombie base mesh | Prior use; TO VERIFY for this film |
| FFmpeg | 7.x (runner: `apt-get install ffmpeg` or static build) | Assembly job | TO VERIFY on runner |
| Python | Blender 4.2 bundles Python **3.11.7**; the runner image provides **3.14.4**; the agent VM provides 3.12.3. Pipeline scripts use only the bundled Python inside Blender plus stdlib, or system `python3` outside it | — | **VERIFIED** |
| GitHub Actions actions | `actions/checkout@v4`, `actions/upload-artifact@v4`, `actions/download-artifact@v4` (pinned as in prior project) | Workflows | Prior use |

Blender is **not** committed to git. A bootstrap script installs it in each job (about 1–3
min; the prior project measured a run where the download failed 5 times, so the script
needs retries and a fallback URL).

---

## 2. Blender project organization

### 2.1 Source of truth

1. **Scripts + docs are the source of truth.** The `.blend` files are build outputs: rebuilt
   by scripts from the repository content and the fetched assets.
2. No `.blend` file is committed to git unless it is a small (< 25 MB) hand-authored library
   file with a compatible license. Build outputs go to workflow artifacts and Releases.
3. Any binary that a shot needs to render must either (a) be built by a script in the
   pipeline, or (b) be registered in `ASSET_MANIFEST.md` with a fetch script, URL, license
   and checksum.

### 2.2 Repository directories (Blender side)

| Directory | Contents | Built by |
|---|---|---|
| `blender/environment/` | Environment library: road, forest, tunnel, props (script sources live in `scripts/scene_generation/`) | Agent 2 |
| `blender/characters/` | Monster and zombie rigs, actions, deformation tests | Agent 2 |
| `blender/vehicle/` | G-Wagon rig, damaged states, wheel/suspension controls | Agent 2 |
| `blender/animation/` | Reusable action libraries and animation build helpers | Agent 2 |
| `blender/destruction/` | Fracture sets, rigid-body setups, debris libraries | Agent 2 |
| `blender/lighting/` | Lighting rigs, world shaders, render presets | Agent 2 |
| `blender/shots/` | Per-shot build scripts/manifests (one folder per `S##_*`); built `.blend` outputs are **not** stored here | Agent 2 |

`.gitkeep` files hold the empty folders until work starts. Folders may contain small
`.blend` libraries or `.py` build modules; the rule in 2.1 applies.

### 2.3 Scene and file naming

| Thing | Pattern | Example |
|---|---|---|
| Shot scene | `SHOT_<Shot ID>` | `SHOT_S08_IMPACT` |
| Shot build file | `blender/shots/<Shot ID>/build.py` | `blender/shots/S08_IMPACT/build.py` |
| Shot `.blend` output | `build/shots/<Shot ID>.blend` (ignored by git) | `build/shots/S08_IMPACT.blend` |
| Master world layout scene | `MASTER_BLACKPINE_CORRIDOR` | — |
| Asset library file | `LIB_<group>_<name>.blend` | `LIB_ENV_ROADSIDE.blend` |
| Collections | `COL_<TYPE>_<NAME>` | `COL_VEH_GWAGON_01`, `COL_FX_S10_Debris` |
| Render preset | `RENDER_<tier>` (`A`, `B`, `C`) | `RENDER_A` |
| World shader | `WORLD_<shot or MASTER>` | `WORLD_S11_DAWN` |

### 2.4 Object naming

Pattern: `{TYPE}_{ASSET}_{NN}_{PART}` (uppercase, underscores, no spaces).
`TYPE` is one of: `ENV` (environment/static prop), `VEH` (vehicle), `CHAR` (character or
creature part), `FX` (effect object/debris), `LGT` (light), `CAM` (camera), `RIG`
(armature/control), `SIM` (simulation domain/rigid body), `REF` (reference, never
rendered), `TXT` (text/title).

Examples: `VEH_GWAGON_01_Body`, `VEH_GWAGON_01_Wheel_FL`, `CHAR_COLOSSUS_01_Jaw`,
`CHAR_WANDERER_01_Armature`, `ENV_TREE_PINE_040_Hero`, `ENV_HWY_ROAD_01`,
`ENV_TUNNEL_01_Portal`, `FX_S10_Slab_012`, `LGT_S06_Arc`, `CAM_S08_A`,
`RIG_COLOSSUS_01_Root`, `SIM_S10_RoadBreak`.

Sub-objects that deform keep the same asset and part names. Do not rename after the
animation is baked (baked caches reference names).

### 2.5 Material, texture and decal naming

- Materials: `MAT_<Family>_<Variant>_<NNN>` — e.g. `MAT_Asphalt_Wet_001`,
  `MAT_GWagon_Paint_Black_01`, `MAT_Colossus_Hide_01`.
- Texture files: `TEX_<ASSET>_<MAP>_<RES>.<ext>` where `MAP` is one of
  `albedo|normal|rough|metal|ao|height|alpha` and `RES` is `1k|2k|4k|8k`.
- Decals: `DECAL_<family>_<NN>` — e.g. `DECAL_Blood_Smear_01`,
  `DECAL_Glass_Crack_02`, `DECAL_Road_Crack_01`.
- Shader node groups: `NG_<purpose>_<NN>` — e.g. `NG_WetSurface_01`, `NG_FogVolume_01`.
- Every material has a custom property `tlm_asset_id` (the owning asset ID from
  `ASSET_MANIFEST.md`), so the validator can trace textures to licenses.

### 2.6 Camera naming

- Render cameras: `CAM_S<shot>_<letter>` — e.g. `CAM_S08_A`. One camera per shot is the
  final render camera; alternates are `_B`, `_C` and stay in the scene for look tests.
- Camera data block: `CAMD_S<shot>_<letter>`. Lens: `LENS_S<shot>_<letter>`.
- Timeline markers: `CAM_START`, `CAM_MID`, `CAM_END`, `IMPACT`, `CUT` (shot-local names
  with the global frame as the marker frame).
- Shot camera registry: `blender/shots/cameras.json` (Agent 2 creates) maps each shot to
  its active camera, frame range, lens and render tier.

### 2.7 Animation and action naming

- Actions: `ACT_<VEH|CHAR>_<Subject>_<Purpose>[_<NN>]` — e.g. `ACT_GWAGON_Drive_Clean`,
  `ACT_GWAGON_Jump_S10`, `ACT_COLOSSUS_Gallop_Loop`, `ACT_WANDERER_Walk_Limp`,
  `ACT_WANDERER_Shield_01`.
- NLA tracks: `NLA_<Purpose>`. Shape keys: `SHAPE_<purpose>_<NN>`.
- Actions are baked to per-frame keys at 24 fps before a final render. No live constraints
  that depend on the frame handler or on another shot.

---

## 3. Conventions: units, axes, frames, resolution

| Rule | Value |
|---|---|
| Unit system | Metric, 1 Blender unit = 1 m, unit scale 1.0 |
| Axes | Z up. Roads and vehicles face **+Y** at rest (road spline runs generally along +Y at station 0, curving in X). -Y is "back". |
| Origin | World origin at road station 0, road centreline, asphalt surface (Z = 0). Ground terrain does not go below Z = -0.5 m. Real-world scale for every asset (G-Wagon 4.87 m long; zombie 1.75 m; trees 25–40 m). |
| Frame rate | 24 fps, `scene.render.fps = 24`, `fps_base = 1.0`. No frame dropping. |
| Frame range | Global film frames 0001–2016. Each shot keeps its global range (`SHOT_S02`: 193–312). Shot-local time `t` = (global frame − shot first frame) / 24. |
| Final resolution | 1920 × 1080, 100%, pixel aspect 1:1 |
| Preview resolutions | 480 × 270 (fast look), 960 × 540 (animatic / QA), 1280 × 720 (look test) |
| Color management | View transform AgX, look "AgX - Medium High Contrast" (final), exposure per shot in the shot config; display sRGB |
| Output format | Final frames: 16-bit PNG, RGB, color depth 16, compression 15. Preview: 8-bit PNG or JPEG quality 90 |
| Slow motion | Time remap at the animation level (S08: 0.5× for 0–4.4 s of screen time, then 1.0×), **not** a frame-rate change. All files stay 24 fps. |
| Motion blur | Cycles motion blur, shutter 0.5 default; S08 0.5; impact-heavy frames may use 0.3–0.4 per shot config |
| Render engine | Cycles for all final frames (device CPU on GitHub runners); Eevee only for animatic/look-dev previews, never in the final master |
| Cycles settings (starting point, Agent 2 tunes) | Samples 96–160 adaptive (threshold 0.03–0.05, min 16), max bounces 6 diffuse / 4 glossy / 4 transmission / 2 volume, clamp indirect 10, OpenImageDenoise (albedo + normal), persistent data on, tile 2048. **TO VERIFY** per tier |
| Determinism | Fixed seeds for sampling (`scene.cycles.seed`), simulations and noise. Re-renders must match within sampling noise. |

---

## 4. Asset directory conventions

| Rule | Value |
|---|---|
| Root | `assets/<category>/<ASSET_ID>/` where category is one of `vehicle, monster, zombie, environment, textures, materials, audio, reference` |
| Raw downloads | Kept in `assets/_downloads/` (ignored by git); extracted/processed files go to `assets/<category>/<ASSET_ID>/` (also ignored by git unless small and license-clean) |
| Fetch scripts | `scripts/asset_validation/fetch_<asset_id>.py` (or `.sh`): idempotent, checks SHA-256 against the value in `ASSET_MANIFEST.md`, fails loudly |
| Validation | `scripts/asset_validation/validate_assets.py` checks presence, checksum, format, texture maps, license field for every asset marked `DOWNLOADED` or required by the active build |
| Git policy | Binary assets are **not** committed by default. Small license/readme/checksum text files are committed (`LICENSE.txt`, `SOURCE.txt`, `SHA256SUMS`). Any exception needs a decision in `DECISIONS.md` |
| License files | Every downloaded asset keeps its license text beside it and is registered in `ASSET_MANIFEST.md` (CC0 preferred, CC-BY allowed with credit, no NC/ND, no paid) |
| Textures | Delivered as PNG/JPG/EXR at the resolution listed in the manifest; 2K default, 4K for road and vehicle hero close-ups; packed or referenced by relative path from `assets/` |
| HDRIs | EXR or HDR, 2K–4K, stored in `assets/environment/HDRI_<name>/` |

---

## 5. Animation interfaces (per-shot contracts)

Each animated subject exposes a small, documented control interface at its root empty, so
animation, physics and FX scripts can drive it without editing internals.

### 5.1 Vehicle — `VEH_GWAGON_01_ROOT` (empty, +Y forward)

| Custom property / channel | Type | Meaning | Units / range |
|---|---|---|---|
| `road_station` | float, driver | Distance along the road spline | m, 0–1300 |
| `lateral_offset` | float, driver | Offset from centreline, + = right | m, −3.5…3.5 |
| `speed_mps` | float, driver | Forward speed | m/s, 0–40 |
| `steer_deg` | float, driver | Front wheel steer angle | °, −35…35 |
| `body_pitch_deg`, `body_roll_deg`, `susp_heave_m` | float, driver | Body attitude relative to the chassis | °, °, m |
| `brake`, `wipers`, `headlights` | float, driver | 0–1 state; headlights are 1 for all shots | — |
| `damage_level` | float, driver | 0 = clean, 1 = full S08 damage, 2 = late damage | 0–2 |
| `wheel_spin_rad` | computed | Derived from distance travelled; wheels are separate objects `..._Wheel_FL/FR/RL/RR` with their own spin/steer pivots | rad |
| `windshield_crack`, `blood_smear`, `wiper_phase` | float, driver | Decal/shader animation controls | 0–1 |

Vehicle motion is authored in **road station space** (station + lateral offset), converted
to world space by the road spline helper. Scripts: `scripts/simulation/vehicle_*.py`
(Agent 2). All vehicle keys are baked at 24 fps.

### 5.2 Monster — `CHAR_COLOSSUS_01` (armature + root)

| Channel | Type | Meaning |
|---|---|---|
| Root motion | root bone / `RIG_COLOSSUS_01_Root` | Follows the road spline (`road_station`, `lateral_offset`) while visible on the road |
| `gait_phase` | driver | Procedural locomotion phase (knuckle-run); integer cycles per second tuned to speed |
| `reach_arm` | driver | 0–1 arm-reach cycle (S06 sweep, S09 reach, S11 lunge) |
| `head_aim` | target empty | Where the head looks (the car) |
| `jaw_open` | driver | 0–1 (roar) |
| `slam_fl`, `slam_fr` | driver | Forelimb slam events (with frame-accurate contact frames) |
| `eye_glow` | driver | 0–1 emissive strength (eye glint) |

Named contact frames (must exist as timeline markers and in the shot manifest):
`COL_FOOT_L`, `COL_FOOT_R`, `COL_HAND_L`, `COL_HAND_R` — used to place dust, shake and
sound.

### 5.3 Zombie — `CHAR_WANDERER_01` (armature)

`ACT_WANDERER_Walk_Limp` (loop), `ACT_WANDERER_Turn_Light`, `ACT_WANDERER_Shield`,
`ACT_WANDERER_Flinch`. Impact in S08: rig driven by a hand-keyed impact sequence or a
ragdoll bake starting at the contact frame; contact point stored on the shot manifest.
Shape keys: `SHAPE_torso_compress`, `SHAPE_head_snap`, `SHAPE_arm_fold`.

### 5.4 Optional driver

None. Glass is dark. If Agent 1 requests a silhouette, it is a static mesh rigid to the
seat, no facial animation.

### 5.5 Interface change rule

Any change to an interface name or unit is a breaking change. It goes through a PR,
updates this section, and is noted in the PR description with the affected shots listed.

---

## 6. Simulation baking

| System | Shots | Method (preferred → fallback) | Output / cache | Determinism |
|---|---|---|---|---|
| Vehicle on road | all | Scripted road-station motion + procedural suspension/roll curves → fallback: Bullet vehicle on a simplified collision mesh | Baked keys in the shot `.blend`; no external cache | Fully scripted, fixed |
| Tree snap and fall | S04 | Rigid body with a breakable joint at the hinge + pre-fractured top section → fallback: keyed rotation with matching easing + debris particles | `cache/<Shot ID>/tree_*.bphys` (or baked keys) | Fixed substeps + seed |
| Debris (stones, splinters) | S04, S05, S10, S11 | Rigid body instances (pre-fractured chunks, convex hulls), 24 fps bake, 1.0× time | `cache/<Shot ID>/debris_*.bphys` | Fixed substeps (e.g. 10), seed |
| Road rupture | S10 | Pre-fractured slab pieces on the road mesh, animated tilt/lift driven by a deterministic script (crack progress function) + rigid body rubble on top → fallback: fully keyed slabs with scripted shake | Baked keys + `debris_road_*.bphys` | Scripted, fixed |
| Zombie impact | S08 | Hand-keyed body impact (or ragdoll with tuned joint limits and linear damping), slow-motion bake; cloth strips as rigid pieces → cloth sim only if stable | Baked keys in shot `.blend` | Fixed |
| Blood spray / mist | S08, S09 (residual) | Particle system converted to mesh/sprite cards or geometry nodes with deterministic emission; liquid decals as animated textures | Baked cache or static mesh cards + keyed transforms | Seed fixed |
| Rockfall and dust | S11, S12 | Rigid body boulders (convex hulls), breakable rock face pieces, dust as volumetric/sprite cards | `cache/<Shot ID>/rockfall_*.bphys` | Fixed substeps + seed |
| Volumetric fog, smoke, sparks, rain | all / S06, S09–S12 | Volumetric shaders (noise-driven) and sprite/particle cards; **no VDB caches** unless a measured test proves they fit the time and size budget | In `.blend` | Noise seeds fixed |

**Rules**

1. Every simulation is baked before the shot `.blend` is saved and published as an
   artifact. Final renders never run simulations.
2. Cache directories (`cache/`) are ignored by git. Caches are rebuilt in the build job and
   passed to render jobs inside the `.blend` (preferred) or as a separate artifact (only if
   they exceed about 1 GB).
3. Every bake writes a small `cache_manifest.json`: shot, systems, frame range, substeps,
   seed, bake wall time, cache size.
4. Time budget: one shot's full build (geometry + bake) must finish in under 30 minutes on
   a 4-vCPU runner. If not, split the bake or move to keyed/procedural motion.
5. No interpolation across shot boundaries. The first and last frames of each shot are
   authored, not extrapolated.

---

## 7. Render chunking

### 7.1 Model

- The film is rendered **one shot `.blend` per job at a time**, in **chunks of contiguous
  global frames within a single shot**. A chunk never spans two shots.
- A chunk manifest is produced by the build job: `render_plan.json` with one entry per
  chunk (`chunk_id`, `shot_id`, `cam`, `frames`, `blend_artifact`, `blend_sha256`,
  `tier`, `samples`, `res`, `seed`, `expected_files`).
- Chunk size is set per shot from measured time per frame:

  | Tier | Target chunk wall time | Frames per chunk (measured starting point) | Job timeout |
  |---|---|---|---|
  | A (heavy: S02, S04, S06, S07, S08, S09, S10, S11) | ≤ 75 min | **6** (measured lower bound 10 on the stand-in scene) | 330 min |
  | B (S01, S03, S05) | ≤ 75 min | **8** (measured lower bound 13) | 330 min |
  | C (S12) | ≤ 60 min | **12** (measured lower bound 11 at 96 spp) | 330 min |

  **Recalibrated in Mission 1 from real runner measurements** (see
  `docs/production/RENDER_CALIBRATION.md`): a 1920×1080 Cycles CPU frame of a stand-in
  corridor scene costs **54.44 s at 16 samples on a fast instance and 84.90 s on a slow
  one** (peak RSS 1.96 GB). Planning uses the slow value: linear scaling to 128 samples
  gives 679 s/frame, i.e. 6 frames per 75-minute chunk on that cheap scene. The real shots
  will be heavier, so the production start values are conservative (6 tier A, 8 tier B,
  12 tier C) and every shot is re-measured before its chunk size is fixed.
  `scripts/rendering/chunk_math.py` does this calculation from measured JSON.
- Hard cap: no job is allowed to reach the 6-hour runner limit. Every job sets
  `timeout-minutes` (≤ 330) and renders with a resumable per-frame loop.
- Concern to verify: with instanced forest + volumetrics + 16 samples, 1080p Cycles CPU may cost
  2–10 min per frame. 16 frames × 6 min = 96 min, over the 75 min target. Agent 2 must
  measure a representative frame of S05, S08 and S10 first, then set
  `frames_per_chunk = floor(target_minutes / minutes_per_frame)`, minimum 4.

### 7.2 Frame and file naming

- Render output: `renders/frames/<Shot ID>/<Shot ID>_<global_frame:04d>.png`
  (example: `renders/frames/S08_IMPACT/S08_IMPACT_1129.png`).
- Chunk artifacts: `frames-<Shot ID>-<chunk:03d>` (for example `frames-S08_IMPACT-000`),
  retention 1 day.
- Contact sheets / QA: `renders/previews/<Shot ID>_contact_<n>.jpg`.
- The final film: `renders/final/THE_LAST_MILE_v<major>.<minor>.mp4` (released, not
  committed).

### 7.3 Pipeline jobs (proposed workflow layout; Agent 2 implements)

| Workflow file | Trigger | Jobs |
|---|---|---|
| `.github/workflows/validate-assets.yml` | PR touching `assets/`, `ASSET_MANIFEST.md`, `scripts/asset_validation/` | `validate-assets` |
| `.github/workflows/build-shots.yml` | `workflow_dispatch` (shot list input); optional on PR touching `scripts/` or `blender/` | `build` (matrix over requested shots) → `validate-blend` → artifact `blend-<Shot ID>` |
| `.github/workflows/render-film.yml` | `workflow_dispatch` (tier, sample override, shot filter, preview frames) and tag `render-v*` | `plan` → `render` (matrix over `render_plan.json`) → `assemble` → `release` |
| `.github/workflows/qa-frames.yml` | `workflow_dispatch` | Look-test and QA stills per shot (low samples) |

Only these workflows. Mission 0 does not add any workflow file (`.github/workflows/` holds
only `.gitkeep`). Agent 2 adds them in Mission 1 under a PR.

### 7.4 Chunk job steps (each render job)

1. `actions/checkout@v4` (shallow).
2. Install Blender only (no MPFB, no asset downloads) from a cache or the bootstrap script.
3. Download the shot `.blend` artifact (`blend-<Shot ID>`) and `render_plan.json`.
4. Render the chunk's frames with
   `blender -b <shot>.blend --python-exit-code 1 --python scripts/rendering/render_frames.py -- --shot <ID> --frames <list> --out renders/frames/<Shot ID> --res 1920x1080 --samples <n>`.
   The renderer must skip frames that already exist and pass validation (resume), and
   write per-frame timing to `render_stats.json`.
5. Validate: expected file count, every PNG size > 50 KB and readable, frame not black,
   dimensions 1920×1080, alpha/format correct. Fail the job if any frame fails.
6. Upload artifact `frames-<Shot ID>-<chunk:03d>` with `retention-days: 1` (compressed).
7. Write chunk status to the job summary (`$GITHUB_STEP_SUMMARY`).

### 7.5 Sample policy

- Final: tier A 128 samples (adaptive 0.03, min 16) + OIDN; tier B 96; tier C 96. **All TO
  VERIFY by timed test.**
- Preview/look tests: 16–24 samples, 960×540, Eevee allowed.
- Any reduction of final samples for a shot needs Agent 1 agreement (it is a quality
  decision) and a note in `DECISIONS.md`.

---

## 8. Render manifests

### 8.1 `render_plan.json` (written by the build/plan job, passed to render jobs)

```json
{
  "schema": "tlm-render-plan/1",
  "film": "THE LAST MILE",
  "version": "v0.1",
  "commit": "<git sha>",
  "fps": 24,
  "resolution": [1920, 1080],
  "total_frames": 2016,
  "shots": [
    {
      "shot_id": "S08_IMPACT",
      "scene": "SHOT_S08_IMPACT",
      "frames": [1129, 1248],
      "camera": "CAM_S08_A",
      "lens_mm": 75,
      "tier": "A",
      "blend_artifact": "blend-S08_IMPACT",
      "blend_sha256": "<sha256>",
      "samples": 128,
      "seed": 808,
      "chunks": [
        {
          "chunk_id": "S08_IMPACT-000",
          "frames": [1129, 1144],
          "expected_files": 16
        },
        {
          "chunk_id": "S08_IMPACT-001",
          "frames": [1145, 1160],
          "expected_files": 16
        }
      ]
    }
  ]
}
```

### 8.2 `render_manifest.json` (written by the `assemble` job after download)

Fields: schema, film, version, commit, fps, resolution, total_frames, shots[], and for each
shot: `shot_id`, `frames`, `chunks[]` with `chunk_id`, `artifact`, `artifact_sha256`,
`frames_received`, `first_frame_sha256`, `last_frame_sha256`, `total_bytes`, and for each
rendered file its `path`, `sha256`, `bytes`. The assemble job fails if any frame in the
plan is missing, duplicated or fails its checksum.

### 8.3 Other manifests

| File | Location | Written by |
|---|---|---|
| `build_manifest.json` (per shot) | shot artifact | build job: shot, commit, blender version, scripts hash, asset IDs and checksums used, frame range, cache sizes, build seconds |
| `cache_manifest.json` | inside shot artifact | build job (section 6) |
| `render_stats.json` (per chunk) | chunk artifact | render job: per-frame render seconds, peak memory, samples, engine, device |
| `assembly_manifest.json` | release | assemble job: inputs, ffmpeg command line, ffprobe JSON, output hashes |

---

## 9. Checkpointing and resume

1. **Chunk granularity is the checkpoint.** A chunk is either complete (all expected frames
   present and valid) or it is re-run. Partial chunks never enter assembly.
2. Every render/chunk script skips existing valid frames, so a re-run inside the same job
   resumes after a crash or timeout.
3. Failed chunks are retried with GitHub's "Re-run failed jobs" (keeps successful jobs'
   artifacts within their retention window). Do not re-run the whole workflow if only one
   chunk failed.
4. Frame artifacts live for 1 day. Assembly runs immediately after the render matrix. If
   assembly is delayed, the render must be repeated; `render_plan.json` makes that cheap.
5. Long productions are split by **version tags** `render-v0.1`, `render-v0.2`: each tag
   renders the full film (or a shot subset) and publishes to a Release. The previous
   release stays as a fallback.
6. State of every run is recorded in the workflow summary and, by the acting agent, in
   `PRODUCTION_STATE.md` (section "Render runs").

---

## 10. GitHub Actions integration

### 10.1 Access and permissions (as found in Mission 0)

| Item | Status |
|---|---|
| Repository | `tripglobepk-sketch/THE-LAST-MILE`, public (Decision D-001) |
| Agent 1 access | GitHub app connection to `tripglobepk-sketch`; can create a repo, commit files, open PRs. No push credential for the local VM |
| Agent 2 access | Assumed same account/app for publishing, plus its own work environment. To be confirmed by Agent 2 |
| Actions enabled on the repo | **VERIFIED: enabled and working.** Runs `52548462922` (success), `52550008928` (smoke success, publish failure), `52551198842` (success). Detail in `docs/production/ACTIONS_ACCESS.md` |
| Actions settings / artifact quota / concurrency limit | **Cannot inspect (HTTP 401)**; the API needs owner authentication. Owner action listed in `docs/production/ACTIONS_ACCESS.md` §4 |
| Workflow token permission | Workflows set `permissions: contents: read` at workflow level; `contents: write` only on the release job and on the small metrics-publish job (`agent2/metrics` branch). Verified: the metrics push succeeded |
| Actions secrets | None required by design. No secret may be committed. Asset URLs are public |
| Billing risk | Public repo + standard runners = free (DOCS). Do not switch the repo to private: it changes the runner size to 2 vCPU / 8 GB and makes minutes billable |

### 10.2 Workflow rules (for Agent 2)

1. Trigger full renders by `workflow_dispatch` or tag `render-v*` only. Never on every push.
2. Use `concurrency` with `cancel-in-progress: false` for render runs, keyed by ref + plan
   version, so two renders never fight for artifact storage.
3. `permissions: contents: write` only on the release job; pin third-party actions to a
   full commit SHA (first-party `actions/*` may use `@v4`).
4. Set `timeout-minutes` on every job (build 45, render ≤ 330, assemble 60, release 15).
5. Upload frame artifacts with `retention-days: 1` and `compression-level: 6`; keep total
   artifact storage under the 500 MB account quota as far as possible by rendering in
   batches and assembling immediately. Do not leave old artifacts behind.
6. Every job prints a short summary and exits non-zero on validation failure. Never
   "continue on error" for a quality gate.
7. A quality gate is a script in `scripts/quality_control/`, not inline shell in YAML.
8. Before enabling any workflow, run one `ubuntu-latest` smoke job (confirm Actions
   enabled, Blender download works, one frame renders, artifact uploads).

### 10.3 Known limitations and risks

| Risk | Mitigation |
|---|---|
| GitHub Free artifact quota is 500 MB account-wide | 1-day retention, compressed artifacts, immediate assembly, chunk batching |
| Slow Blender download (failed 5× in the prior project's run) | Retry loop with 5 attempts, mirror or cache, pre-transfer to a release-less cache directory |
| 14 GB runner disk: `.blend` + caches + 16 PNG frames × 3 shots must fit | Measure `.blend` size (target < 3 GB), keep caches inside the `.blend` or small, use 8-bit PNG only for previews |
| 6-hour job limit | Chunks sized from measured minutes per frame; resume loop; timeout ≤ 330 min |
| No GPU on hosted runners | CPU-only Cycles. Keep volumetrics inexpensive; no multi-GB VDBs |
| Concurrent-job limit (plan-dependent; **TO VERIFY**) | Size the render matrix to the measured concurrency and split renders into batches |
| Actions disabled until first run | Agent 2 smoke test (item 8 above) |

---

## 11. FFmpeg assembly

1. Assemble job downloads every chunk artifact, verifies each frame against
   `render_plan.json`, and builds a concat list of PNGs:
   `file 'renders/frames/S01_OPENING_DRIVE/S01_OPENING_DRIVE_0001.png'` + `duration 0.041666667`
   per frame; final line repeats the last file. PNG frame numbers are global and strictly
   sequential 0001–2016 with no gaps.
2. **Picture encode (delivery master):**
   `ffmpeg -y -f concat -safe 0 -i concat.txt -i mix.wav -r 24 -c:v libx264 -preset slow -crf 15 -profile:v high -level 4.2 -pix_fmt yuv420p -tune film -c:a aac -b:a 320k -ar 48000 -ac 2 -movflags +faststart -shortest renders/final/THE_LAST_MILE_v<ver>.mp4`
3. **Archive master (optional, if storage allows):** ProRes 422 HQ,
   `-c:v prores_ks -profile:v 3 -pix_fmt yuv422p10le -c:a pcm_s24le`. Publish as a Release
   asset, not in git.
4. **Validation gate:** `ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_read_frames,codec_name,pix_fmt:format=duration,size -of json` must report 1920×1080, 24/1, 2016 frames, duration 84.0 s (±0.05), h264, yuv420p. The job fails if not.
5. Audio (if the mix is not ready): assemble video-only silent master and mark it
   "picture lock, no audio". Final release requires audio.
6. Fade in/out and the title are baked into the rendered frames (S12) or added in the edit
   decision recorded in `DECISIONS.md`; the FFmpeg step itself adds no creative look.

---

## 12. Validation and tests

| Script (Agent 2 builds) | Purpose | Runs in |
|---|---|---|
| `scripts/asset_validation/validate_assets.py` | Presence, checksum, format, textures, license fields | validate-assets workflow |
| `scripts/scene_generation/validate_blend.py` | Opens each shot `.blend` headless: required cameras/lights/collections exist, no missing files, no missing textures (`bpy.path.abspath`, packed or present), frame range, fps, resolution, unit scale, no orphan library links | build workflow |
| `scripts/quality_control/check_frames.py` | Per-frame checks: count, resolution, bit depth, not black, not blank, no NaN pixels, expected histogram range | render and assemble jobs |
| `scripts/quality_control/contact_sheet.py` | Contact sheets per shot for visual review | assemble job |
| `scripts/quality_control/quality_gate.py` | Film-level gate: frame count, duration, continuity checks (frame at shot boundaries), manifest consistency | assemble job |
| `scripts/utilities/verify_release.py` | Release asset checksums and ffprobe of final MP4 | release job |

`tests/` holds command-line smoke tests for the pipeline scripts (for example a 2-frame
render test). Tests use tiny inputs and never run a full render.

---

## 13. Open technical questions for Agent 2

| ID | Question | Default until answered |
|---|---|---|
| TQ-01 | Measured Cycles CPU time per frame at 1080p for tier A/B/C on `ubuntu-latest`? | **Answered partly (2026-12-29):** stand-in corridor scene 54.44 s/frame (fast instance) and 84.90 s/frame (slow instance) at 1920×1080 and 16 samples + OIDN. Real tier A/B/C shots not built yet, so their cost is still unknown. Chunk start values: 6 (A), 8 (B), 12 (C) |
| TQ-02 | `.blend` size per shot (with assets and caches) and does it fit artifact quota and 14 GB disk? | **Disk answer:** the runner reports **92.2 GB free**, so disk is not tight. `.blend` size still unknown (no shot built). Artifact quota (500 MB account-wide) is still the real limit |
| TQ-03 | Are GitHub Actions enabled and working on the new repo (smoke run)? | **Answered:** yes. Runs `52548462922` and `52551198842` succeeded |
| TQ-04 | Is a GitHub-hosted runner 4 vCPU/16 GB for this public repo as documented? | **Answered:** yes, measured on the runner: 4 logical cores of an AMD EPYC 9V74, 15.61 GiB RAM, Ubuntu 26.04.1, 92.2 GB free disk |
| TQ-05 | Does the Blender 4.2.23 portable download work from this repo's runner, and how long does it take? | **Answered:** yes, 19 s on a cold runner, no extra system libraries needed. The bootstrap script still keeps 5 attempts and a fallback mirror |
| TQ-06 | Which G-Wagon source model is chosen, and what is the restyle/rig plan? | Agent 1 + Agent 2 decide after test import |
| TQ-07 | Zombie base asset choice (CC0 vs CC-BY, restyle effort) | Agent 1 recommends, Agent 2 builds |
| TQ-08 | Monster build approach (scripted base mesh vs sculpt) and triangle budget | Target 0.5–1.5 M tris for close shots, lower for wide |
| TQ-09 | Road spline and world helper design (station → world transform) | Agent 2 owns; Agent 1 approves station values in `SHOT_LIST.md` |
| TQ-10 | Time remap implementation for S08 (0.5× then 1.0× within one 24 fps shot) | Baked keys with computed story time; verify visual result |
| TQ-11 | Artifact storage usage per full-film render vs the 500 MB account quota | Batch render by act, assemble and clean |
| TQ-12 | Whether ProRes archive master fits in Release limits (2 GB per file) | H.264 master is the required deliverable; ProRes optional |

---

*End of Technical Specification v1.0. Agent 2: verify the TO VERIFY items and update this
file, `DECISIONS.md` and `PRODUCTION_STATE.md` in your first PR.*
