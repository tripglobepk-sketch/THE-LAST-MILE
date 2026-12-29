# THE LAST MILE — RENDER PIPELINE ARCHITECTURE

| Field | Value |
|---|---|
| Owner | Agent 2 — Technical Director |
| Status | Design for Mission 2+. Mission 1 implemented only the smoke test and cost probe |
| Companion | `TECHNICAL_SPECIFICATION.md` §6–§11 (normative), `docs/production/RENDER_CALIBRATION.md` (measured numbers) |

This document is the working design of the future production renderer. Where it
and `TECHNICAL_SPECIFICATION.md` differ, the specification wins until
`DECISIONS.md` records a change.

---

## 1. Principles

1. **Small and recoverable.** A render job renders at most one chunk of one
   shot. Losing a job costs minutes, not hours.
2. **No giant job.** No job is ever responsible for all 2016 frames.
3. **Deterministic.** Same `.blend` + same settings + same seed = same frame
   within sampling noise.
4. **Nothing generated in git.** Frames, caches, `.blend` outputs and videos go
   to artifacts, then Releases. Git holds scripts, configs, manifests and docs.
5. **Fail loudly.** A missing frame, a black frame or a short file count stops the
   job with a non-zero exit code.
6. **Measure, do not guess.** Chunk sizes come from `chunk_math.py` and real shot
   probes, not from optimism.

## 2. Building blocks (one responsibility each)

| Component | Path | Job |
|---|---|---|
| Environment bootstrap | `scripts/utilities/setup_env.sh` | Install and verify Blender 4.2.23 LTS, idempotent |
| World helper | `scripts/scene_generation/world_helper.py` | Station ↔ world, lane/offset helpers |
| Master layout | `scripts/scene_generation/build_master_corridor.py` | Build `MASTER_BLACKPINE_CORRIDOR` |
| Shot builder (M3) | `blender/shots/<Shot ID>/build.py` | Build one shot `.blend` headless |
| Shot manifest | `blender/shots/<Shot ID>/shot.json` | Frames, camera, lens, markers, events, tier |
| Renderer | `scripts/rendering/render_frames.py` (M5) | Render frames in a range, resume, stats |
| Frame validator | `scripts/quality_control/check_frames.py` (M2) | Count, size, resolution, not black, not NaN |
| Plan builder | `scripts/rendering/make_render_plan.py` (M5) | `render_plan.json` from shot manifests + measured cost |
| Chunk calculator | `scripts/rendering/chunk_math.py` | Measured seconds/frame → frames per chunk |
| Metrics probe | `scripts/rendering/blender_smoke_test.py` | Smoke test and cost probe (Mission 1) |
| Assembly | scripts in `scripts/rendering/` (M8) | FFmpeg concat, ffprobe gate |
| Workflows | `.github/workflows/*.yml` | See section 5 |

## 3. Data flow

```
shot.json + measured cost
        │
        ▼
 make_render_plan.py ──► render_plan.json ──► artifact "render-plan"
        │
        ├── chunk S08_IMPACT-000 ─► job: checkout, setup_env, download blend-S08_IMPACT,
        │                                 render frames, validate, upload frames-S08_IMPACT-000
        ├── chunk S08_IMPACT-001 ─► (same job template, different frame list)
        └── …
        │
        ▼
 assemble job: download all frames-* artifacts, verify against render_plan.json,
               write render_manifest.json, ffprobe gate, upload/prepare Release
```

Rules taken from the specification (do not relax them):

- One `.blend` per shot per job; a chunk never spans two shots.
- Global frame numbers in file names: `renders/frames/<Shot ID>/<Shot ID>_<frame:04d>.png`.
- Chunk artifact name: `frames-<Shot ID>-<chunk:03d>`.
- Frame artifacts: `retention-days: 1`, compressed. Assemble immediately.
- Release assets hold the film and `.blend` deliverables (2 GB per asset limit).
- `render_plan.json` schema `tlm-render-plan/1` and `render_manifest.json` schema
  from specification §8 are the contract between plan, render and assembly.

## 4. Preview and final settings

| Use | Resolution | Engine | Samples | Where |
|---|---|---|---|---|
| Look-dev / animatic | 960×540 | Eevee allowed | n/a | local or `qa-frames.yml` |
| Look test | 1280×720 | Cycles CPU | 32–48 | `qa-frames.yml` |
| Final | 1920×1080 | Cycles CPU | tier A 128, B 96, C 96 + OIDN | `render-film.yml` |

Time remap (S08 0.5×) is done in the animation, not in the renderer. The renderer
only ever renders `scene.frame_set(f)` for the frames it is told.

## 5. Workflow set (final)

| Workflow | Trigger | Jobs | Notes |
|---|---|---|---|
| `technical-smoke.yml` (exists, Mission 1) | push to `agent2/**`, PR to `main`, manual | `smoke`, `publish-metrics` | Keep while the pipeline is being built; it is cheap (~3 min) |
| `validate-assets.yml` (M2) | PR touching assets/scripts | `validate-assets` | Runs `validate_assets.py` |
| `build-shots.yml` (M3) | `workflow_dispatch`, PR touching `blender/`/`scripts/` | `build` (matrix) → `validate-blend` | Artifact `blend-<Shot ID>` per shot |
| `render-film.yml` (M5) | `workflow_dispatch`, tag `render-v*` | `plan` → `render` (matrix) → `assemble` → `release` | `concurrency` keyed by ref + plan version, `cancel-in-progress: false` |
| `qa-frames.yml` (M5) | `workflow_dispatch` | `qa` | Stills and contact sheets |

Shared rules for all workflows:

- `permissions: contents: read` at workflow level; `contents: write` only on a
  job that must write (release, or the metrics publisher).
- Every job has `timeout-minutes` (build 45, render ≤ 330, assemble 60, release 15).
- `set -euo pipefail` in every shell step.
- Validation is a script in `scripts/`, not inline YAML.
- No secrets. No token echo. No `continue-on-error` on a quality gate.
- Every run writes a short summary to `$GITHUB_STEP_SUMMARY`.

## 6. Resume, checkpoint and retry

1. The chunk is the checkpoint. A chunk is complete only when every expected
   frame exists and passes `check_frames.py`.
2. `render_frames.py` skips frames that already exist and pass validation, so a
   re-run inside the same job resumes.
3. A failed chunk is re-run alone with "Re-run failed jobs". Successful jobs'
   artifacts stay valid for their retention window.
4. `render_stats.json` per chunk: per-frame seconds, samples, device, peak memory
   and the Blender version. It is used to re-tune chunk sizes.
5. A missing-frame check runs before assembly: the set of frame numbers in
   `render_plan.json` must equal the set received.

## 7. Storage and quota (measured and documented limits)

| Resource | Limit | Consequence for the pipeline |
|---|---|---|
| Artifact storage, GitHub Free | 500 MB per account, shared with Packages | 16-bit 1080p PNGs are ~1.5 MB each; 100 frames ≈ 150 MB. Keep retention at 1 day and assemble right after each batch |
| Artifact retention | set per upload | `retention-days: 1` for frames; 3 days for the small smoke artifact |
| Release asset size | 2 GB per asset | H.264 master fits easily; a ProRes master may need splitting |
| Runner disk | 14 GB free on the standard runner (documented) | Shot `.blend` + caches + frames for one chunk must fit. Measure `.blend` size at the first shot build |
| Job time | 6 h hard limit; we cap at 330 min | Chunks sized for ≤ 75 min |
| Workflow run lifetime | 35 days including waiting | Not a constraint for short runs |

**Measured artifact size from Mission 1:** the full smoke artifact (8 PNGs,
~3 MB, plus logs and JSON) is small. A 1080p 8-bit probe PNG was 1.56 MB. Final
frames are 16-bit, so budget ~2–3 MB per frame and check the account storage
page before the first large batch.

## 8. Assembly and release

1. `assemble` downloads every `frames-<Shot ID>-<chunk>` artifact.
2. It verifies counts and checksums against `render_plan.json`, writes
   `render_manifest.json`.
3. It builds `concat.txt` with `duration 0.041666667` per frame.
4. `ffmpeg` builds the H.264 master exactly as in specification §11.
5. `ffprobe` gate: 1920×1080, 24/1, 2016 frames, 84.0 s ±0.05, h264, yuv420p.
6. The `release` job uploads the master and the `.blend` deliverables to a GitHub
   Release for tag `render-v<ver>`. It is the only job with `contents: write`.

## 9. What is deliberately not built in Mission 1

- No distributed renderer, no queue, no database. GitHub Actions matrix + small
  chunks is enough for 2016 frames.
- No render of film frames. No shot `.blend` exists yet.
- No asset fetch automation beyond the download plan in
  `docs/asset_research/AGENT2_ASSET_CANDIDATES.md`.
- No VDB/volume cache strategy until a measured test proves it fits time and size.

## 10. Mission 2 implementation order (proposed)

1. `validate_assets.py` + `fetch_free_assets.sh` for the verified login-free
   candidates.
2. `build-shots.yml` + one trivial shot build (`SHOT_S12` blockout) to prove the
   build → artifact → validate loop.
3. A real shot probe: build `S02` blockout with the world helper, measure it with
   `blender_smoke_test.py`-style timing, then re-run `chunk_math.py`.
4. `render_frames.py` + `check_frames.py`, then a 2-chunk test render of one
   shot at low samples.
5. Only then connect the full film plan.
