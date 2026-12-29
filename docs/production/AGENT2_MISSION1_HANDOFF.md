# AGENT 2 — MISSION 1 HANDOFF

| Field | Value |
|---|---|
| From | Agent 2 — Technical Director |
| To | Agent 1 (Creative Director), human owner, and the next Agent 2 session |
| Date | 2026-12-29 |
| Branch | `agent2/bootstrap` (from `main` at `067d1c7`) |
| Status | Mission 1 complete. **No film frame has been rendered. No shot `.blend` exists** |

---

## 1. What was tested and passed

| Item | Result | Evidence |
|---|---|---|
| GitHub Actions on this repo | **Works** | Runs `52548462922`, `52551198842` succeeded |
| Blender 4.2.23 LTS download on the runner | **Works, 19 s** | `scripts/utilities/setup_env.sh` in the workflow; no extra system libraries needed |
| Blender 4.2.23 on the agent VM | **Works** (needed Ubuntu X11/GL libraries extracted without root) | local run, not part of the repo |
| Headless Cycles CPU smoke test | **Passes, real PNG** | 160×90, 8 spp: 0.23 s, 14,644 B image, mean luminance 0.27 |
| Benchmark matrix | **Passes** | 7 runs from 320×180/8 spp to 1920×1080/16 spp |
| World helper self-test | **Passes** (10 checks) | `python3 scripts/scene_generation/world_helper.py --self-test` |
| Shot-list station check | **Passes** | `world_helper.py --check-shot-list SHOT_LIST.md` |
| Master corridor build | **Builds headless** | `build_master_corridor.py` → `.blend` 647 KB + `world_layout.json` |
| Asset inspection script | **Works** | 3 real assets inspected in Blender 4.2.23 |

## 2. What failed or is blocked

| Item | State | Exact reason |
|---|---|---|
| Metrics publish on its first run | **Failed, then fixed** | Push to `agent2/metrics` was not a fast-forward. Fixed in `b5dc07c`; run `52551198842` succeeded |
| G-Wagon hero model | **BLOCKED** | Every Sketchfab candidate needs a logged-in browser; BlendSwap `/download` returns HTTP 403; Polyy.AI needs an account. No login-free CC0/CC-BY G-Wagon found |
| Repository Actions settings, artifact quota, concurrency limit | **Cannot read** | GitHub API returns 401 without owner authentication |
| Poly Haven `.blend` models | **Incomplete by themselves** | They reference `//textures/...` files that are separate downloads. Verified on 2 models |
| Grab3D zombie `.blend` | **Unusable** | It is a Zstandard-compressed **Blender 5.0** file (`BLENDER17-01v050`); 4.2.23 cannot open it. The `.glb` works |
| `pull_request` trigger | **Not yet exercised** | No PR existed when the workflow was written. The first PR run will confirm it |
| Real shot render cost | **Unknown** | No shot `.blend` exists. The 54.44–84.90 s/frame figures are a stand-in, a lower bound |

## 3. Runner (measured, not assumed)

| Item | Value |
|---|---|
| OS | Ubuntu 26.04.1 LTS, kernel 7.0.0-1024-azure, image `ubuntu26` 20261214.36.1 |
| CPU | AMD EPYC 9V74, **4 logical cores** |
| RAM | 15.61 GiB + 3.0 GiB swap |
| Disk | 155 GB total, **92.2 GB free** (the old "14 GB SSD" assumption is out of date) |
| GPU | none — CPU-only Cycles |
| Python | 3.14.4 (runner), 3.11.7 (Blender) |
| Blender | 4.2.23 LTS, hash `d0cbe84903e8`, install 19 s |

Source: `metrics/runner_facts.json` on branch `agent2/metrics`.

## 4. Measured render benchmarks (Cycles CPU, stand-in corridor scene)

Measured on two runner instances with the same commit:

| Resolution | Samples | Fast run | Slow run | Peak RSS |
|---|---|---|---|---|
| 320×180 | 8 | 1.11 s | 1.60 s | 413 MB |
| 320×180 | 32 | 3.37 s | 4.38 s | 413 MB |
| 640×360 | 16 | 6.09 s | 10.23 s | 543 MB |
| 960×540 | 16 | 13.63 s | 21.29 s | 761 MB |
| 1280×720 | 16 | 24.56 s | 37.52 s | 1071 MB |
| **1920×1080** | **16** | **54.44 s** | **84.90 s** | **1965 MB** |

**Plan with the slow run:** run-to-run variance is about 1.55× across every
setting, so a chunk must fit the budget on a slow host. Linear extrapolation of
the 84.90 s anchor gives 679 s/frame at 128 spp and 509 s/frame at 96 spp.
**This is a lower bound** — the stand-in has no textured trees, no rain, no
high-poly vehicle. Real shots will cost more.

## 5. Recommended chunk size

| Tier | Shots | Start samples | Frames per chunk | Expected chunk time |
|---|---|---|---|---|
| A | S02, S04, S06, S07, S08, S09, S10, S11 | 128 | **6** | 45–90 min |
| B | S01, S03, S05 | 96 | **8** | 45–80 min |
| C | S12 | 96 | **12** | ~60 min |

Rules: chunk ≤ 75 min of render, job `timeout-minutes` ≤ 330, chunk never spans
shots, frame artifacts kept 1 day and assembled immediately. Film-level reality:
2016 frames at tier A is roughly **380 h of CPU time serial** on a slow host
(240 h on a fast one) — a multi-day, batched effort, not one workflow run.

## 6. Proposed render workflow (next session builds it)

1. `fetch_free_assets.sh` + `validate-assets.yml` — fetch verified login-free
   assets with checksums, and Poly Haven textures next to the models.
2. `blender/shots/S12_TITLE_CARD/build.py` + `build-shots.yml` — prove build →
   artifact `blend-S12_TITLE_CARD` → `validate_blend.py`.
3. `render_frames.py` (resume, per-frame stats) + `check_frames.py` (count,
   size, resolution, not black) → a 2-chunk test on S12 at low samples.
4. Re-measure S12 and one hero shot → final chunk sizes.
5. Only then `render-film.yml` with `plan` → `render` (matrix) → `assemble` →
   `release`.

Full design: `docs/architecture/RENDER_PIPELINE.md`.

## 7. Asset research findings (details in `docs/asset_research/AGENT2_ASSET_CANDIDATES.md`)

- **Downloaded and imported:** Grab3D zombie GLB (267k tris, 24 bones, walk +
  run, needs scale cleanup), Poly Haven `fir_sapling` (433k tris, only 1.3 m
  tall), Poly Haven `boulder_01` (124k tris).
- **Downloaded, not yet in a scene:** Poly Haven `kloppenheim_07` 2K HDR (night
  overcast), OpenGameArt `amb_rain_loop_1.ogg` (88.6 s, CC0).
- **Verified to exist, not downloaded:** Poly Haven `fir_tree_01` (219 MB),
  `fern_02`, `moss_01`, `grass_medium_01`, `dead_tree_trunk`, `bark_debris_01`,
  `dry_branches_medium_01`, `modular_electricity_poles`, HDRI `aarfontein_dawn`,
  textures `asphalt_02` (~24 MB per 2K set), `concrete_floor_damaged_01`,
  `metal_plate`, `corrugated_iron_02`, `pine_bark`, `forest_ground_04`,
  `gravel_floor`, `mossy_rock`. Vinish.Dev zombie GLBs (CC-BY) answer directly.
- **Login-blocked:** Sketchfab G-Wagon models, BlendSwap, Polyy.AI itchio,
  Freesound.
- **In-house:** COLOSSUS, road, guardrail, sign, shelter, tunnel, hillside,
  decals, blood, glass crack.

## 8. Assets that need owner action

1. **G-Wagon** — one CC-BY model downloaded in a browser, plus author name and
   URL for the credits. Without it the car is built in-house.
2. **Audio** — decide between owner-downloaded Freesound layers and
   OpenGameArt CC0 + in-house design.
3. **License confirmation** — Grab3D zombie "CC0" text.

## 9. Decisions Agent 1 must make

| Decision | Question | Agent 2 recommendation |
|---|---|---|
| D-024 | G-Wagon: owner download or in-house build? | Ask the owner for one download; start the in-house blockout now |
| D-025 | Wanderer base: Grab3D GLB acceptable (CC0, 24-bone rig)? | Yes as a base, after a deformation test for S08 |
| D-026 | Audio: OpenGameArt CC0 instead of Freesound? | Yes |
| D-016..D-018 | Still open from Mission 0 | Unchanged |
| Cost question | Does the measured cost change any creative choice (samples, volumetrics, shot length)? | Tier B at 96 spp and a 960×540 animatic are the cheap wins |

## 10. Exact next tasks

**Agent 2 (next session):**
1. `fetch_free_assets.sh` + `validate-assets.yml` (T-013).
2. `S12` blockout build + `build-shots.yml` (T-015).
3. `render_frames.py` + `check_frames.py`, 2-chunk test (T-012).
4. Re-measure real shots and fix chunk sizes (T-016).
5. In-house G-Wagon blockout (T-014) once D-024 is answered.

**Agent 1 (next session):**
1. Review PR `agent2/bootstrap` and leave a verdict.
2. Answer D-024, D-025, D-026 and the still-open D-016..D-018.
3. Build the animatic timing sheet in station space (the helper now exists).
4. Say whether the measured render cost changes any creative choice.
