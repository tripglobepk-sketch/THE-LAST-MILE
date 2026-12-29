# THE LAST MILE — RENDER CALIBRATION (Mission 1)

| Field | Value |
|---|---|
| Owner | Agent 2 — Technical Director |
| Status | Measured on a GitHub-hosted runner. Stand-in scene only, **not** a film shot |
| Source data | `metrics/*.json` on branch `agent2/metrics` (published by the Technical Smoke workflow) |
| Workflow | `.github/workflows/technical-smoke.yml` |
| Runs | smoke + benchmarks: https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52548462922 · runner facts + metrics publish: https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52551198842 |

---

## 1. Runner (verified from the runner)

Read from `metrics/runner_facts.json`, written on the runner itself.

| Item | Value |
|---|---|
| Label | `ubuntu-latest` |
| OS | **Ubuntu 26.04.1 LTS** (codename `resolute`), kernel `7.0.0-1024-azure` |
| Runner image | `ubuntu26`, version `20261214.36.1` |
| CPU | **AMD EPYC 9V74 80-Core Processor**, exposed as **4 logical cores** |
| Memory | **15.61 GiB** total, 3.0 GiB swap |
| Disk | 155.0 GB total, **92.2 GB free** on `/` at job start |
| GPU | **none** (CPU-only Cycles; no CUDA/OPTIX device used) |
| Python | **3.14.4** on the runner image; **3.11.7** bundled in Blender |
| Blender | **4.2.23 LTS**, build hash `d0cbe84903e8`, from `download.blender.org` |
| Blender install time | **19 s** (download 350 MB + extract, cold runner, no cache) |
| Extra system libraries needed | **none** (the bootstrap script's `ldd` check found no missing library on this image) |
| Peak process RSS | **1.96 GB** at 1920×1080 with the probe scene |

Note: `TECHNICAL_SPECIFICATION.md` §1.2 said "14 GB SSD" (from GitHub docs at
Mission 0). The measured runner reports 92.2 GB free, so disk is **not** the
tight constraint it was assumed to be. Artifact storage (500 MB account-wide)
remains the real limit.

## 2. Smoke test (Mission 1 acceptance)

| Item | Value |
|---|---|
| Test | `scripts/rendering/blender_smoke_test.py --scene smoke` |
| Scene | new scene, cube, camera, area light, dark floor |
| Engine / device | Cycles / CPU |
| Resolution | 160×90 |
| Samples | 8, adaptive 0.03, OpenImageDenoise |
| Render time | **0.23 s** |
| Output | real PNG, 14,644 bytes, mean luminance 0.27, not black |
| Result | PASS |

A second smoke run at 320×180 / 32 spp took **1.11 s**.

## 3. Render cost probe (the important numbers)

The probe scene (`--scene corridor`) is a stand-in for the BLACKPINE CORRIDOR: an
8.5 m asphalt ribbon, 260 instanced low-poly conifers, 40 instanced rocks, a car
proxy, a volumetric fog box and two headlight spots. It is **deliberately
cheaper** than the real shot scenes: it has no textured trees, no scattered
undergrowth, no high-poly vehicle, no rain particles.

Measured twice, on two different runner instances, with the same commit:

| Resolution | Samples | Run 52548462922 | Run 52551198842 | Peak RSS | PNG size |
|---|---|---|---|---|---|
| 320×180 | 8 | 1.11 s | 1.60 s | 413 MB | 48 KB |
| 320×180 | 32 | 3.37 s | 4.38 s | 413 MB | 48 KB |
| 640×360 | 16 | 6.09 s | 10.23 s | 543 MB | 180 KB |
| 960×540 | 16 | 13.63 s | 21.29 s | 761 MB | 399 KB |
| 1280×720 | 16 | 24.56 s | 37.52 s | 1071 MB | 701 KB |
| **1920×1080** | **16** | **54.44 s** | **84.90 s** | **1965 MB** | **1.56 MB** |

**Important finding: run-to-run variance is about 1.55× on every single setting**
(the second instance was uniformly slower by the same factor, so it is a host /
neighbour effect, not a scene effect). Planning therefore uses the **slower**
number, 84.90 s at 1080p and 16 samples, and a chunk must still fit the budget
on a slow host. Any render plan that only fits on a fast host is not safe.

Scaling behaviour: time grows almost linearly with pixel count between 320×180
and 1080p (36× the pixels → 49–53× the time), and linearly with samples at this
sample count (8→32 spp at 320×180 is 1.11→3.37 s on run 1, i.e. 3.0×).

Memory is a real constraint only above 1080p: 1.96 GB at 1080p with a 1.2 M
triangle-ish stand-in scene. The real forest scene will be several times heavier.

## 4. What this means for chunk sizes

Linear extrapolation of the **slow-run anchor (84.90 s at 16 spp)** to the tier
sample counts:

| Tier | Samples | Estimated s/frame | Frames per 75 min chunk |
|---|---|---|---|
| A | 128 | 679 | 6 |
| B | 96 | 509 | 8 |
| C | 96 | 509 | 8 (7 for a 60 min target) |

For comparison, the fast-run anchor (54.44 s) gives 435 / 327 / 327 s per frame,
which would allow 10 / 13 / 13 frames. The production numbers use the slow run.

**These numbers are a lower bound, not a production estimate.** Reasons:

1. The probe scene is much cheaper than a real shot. Expect the real 1080p scene
   to cost 2–5× more per frame at equal samples: textured 500 k-triangle trees,
   instanced undergrowth, rain, volumetrics lit by headlights, a detailed vehicle.
2. Adaptive sampling does not scale perfectly linearly with the maximum sample
   count, but assuming it does over-estimates time, which is the safe direction.
3. Denoising cost is included but small at these sizes.

Conservative planning values for Mission 2 (to be replaced by per-shot
measurement as each shot is built):

| Tier | Shots | Start samples | Start frames/chunk | Expected chunk wall time |
|---|---|---|---|---|
| A (heavy) | S02, S04, S06, S07, S08, S09, S10, S11 | 128 | **6** | 45–90 min |
| B | S01, S03, S05 | 96 | **8** | 45–80 min |
| C | S12 | 96 | **12** | 60 min |

Rule: a chunk must stay under 75 minutes of render time on the measured runner,
and no job may set `timeout-minutes` above 330. When a real shot is measured,
`scripts/rendering/chunk_math.py` recomputes the numbers from its own metrics.

## 5. Film-level arithmetic (honest version)

- 2016 frames at tier A cost alone: 2016 × 679 s ≈ **380 h of CPU time, serial**
  (243 h if every host runs at the fast-run speed).
- At 6 frames per chunk that is 336 chunk jobs. GitHub runs them in parallel
  only up to the account's concurrent-job limit; the limit for this account is
  **not yet measured**. Plan on a small number of parallel jobs (2–4) until it is.
- Therefore a full 1080p, 128-sample render is a multi-day effort with many
  manual batches, not one workflow run. This is why the pipeline is built around
  small chunks, resume, and per-shot validation.
- Cheaper options exist and are Agent 1's creative call (recorded as a proposal,
  not a decision): 64 samples on tier B shots, 960×540 cheap passes for
  animation checks, Eevee for the animatic, tighter volumetrics.

## 6. Shot-level measurements so far (2026-12-29)

These are **agent-VM numbers**, not runner numbers: the agent VM has 2 vCPU and
4 GiB RAM. They prove the loop and give a lower bound only.

| Shot | Scene | Resolution | Samples | Seconds/frame | Notes |
|---|---|---|---|---|---|
| S12_TITLE_CARD | blockout (road, portal, 28 rubble boxes, fog, 3 lights) | 320×180 | 8 + OIDN | **3.10–3.14** | 12 frames in two chunks; 18.9 s and 18.6 s wall |

Do **not** scale this to 1080p/96 spp and call it a plan. The scene is a blockout
with no textures, no rain, no hero asset, and the host has half the cores of a
runner. T-016 stays open until S12 and one heavy shot are measured at final
settings on a runner.

## 7. Open measurements still needed

| Item | Why it matters | How to get it |
|---|---|---|
| Real per-frame cost of S02, S05, S08, S10 | Sets the true chunk size | Build those shots, run the probe script on them |
| Concurrent-job limit for this account | Sets how many chunks run at once | Start 3–4 jobs that sleep, or observe the render matrix |
| Artifact quota usage | 500 MB account-wide (GitHub Free) | Check Settings → Billing → storage after chunk uploads |
| Full-shot `.blend` size | Must fit 14 GB runner disk and artifact limits | Measure at the first shot build |
