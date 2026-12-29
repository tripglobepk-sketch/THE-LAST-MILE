# THE LAST MILE — SHOT BUILD AND RENDER LOOP

| Field | Value |
|---|---|
| Owner | Agent 2 — Technical Director |
| Status | Working. Proven locally on `S12_TITLE_CARD` on 2026-12-29; the same loop runs in `build-shots.yml` |
| Scope | One shot, one chunk, one validation pass. Not the film render |

This is the operating manual for the smallest complete unit of the pipeline:
**build a shot → validate the `.blend` → render frames → check the frames →
assemble a short clip.** The film render (`render-film.yml`) is only this loop
repeated by a matrix and followed by assembly.

---

## 1. Commands

```bash
# 0. environment (installs Blender 4.2.23; sets BLENDER_BIN)
bash scripts/utilities/setup_env.sh

# 1. build one shot .blend (never committed; build output)
"$BLENDER_BIN" -b --factory-startup --python-exit-code 1 \
  --python blender/shots/S12_TITLE_CARD/build.py -- \
  --out build/shots/S12_TITLE_CARD.blend

# 2. validate the .blend against its shot.json (24 checks, exits non-zero on fail)
"$BLENDER_BIN" -b build/shots/S12_TITLE_CARD.blend --factory-startup --python-exit-code 1 \
  --python scripts/quality_control/validate_blend.py -- \
  --shot-json blender/shots/S12_TITLE_CARD/shot.json \
  --out build/shots/S12_TITLE_CARD.validation.json

# 3. render one chunk (start/end are global film frame numbers)
"$BLENDER_BIN" -b build/shots/S12_TITLE_CARD.blend --factory-startup --python-exit-code 1 \
  --python scripts/rendering/render_frames.py -- \
  --shot S12_TITLE_CARD --start 1897 --end 1902 --out-dir renders/frames \
  --width 480 --height 270 --samples 8 --chunk 0

# 4. check the frames (count, PNG header, size, luminance, no black, no jump)
python3 scripts/quality_control/check_frames.py \
  --shot S12_TITLE_CARD --frames-dir renders/frames \
  --start 1897 --end 1908 --width 480 --height 270 \
  --allow-black 2003:2016 --out renders/frames/S12_TITLE_CARD/check.json

# 5. assemble and verify one short clip
ffmpeg -v error -y -framerate 24 -start_number 1897 \
  -i "renders/frames/S12_TITLE_CARD/S12_TITLE_CARD_%04d.png" -frames:v 12 \
  -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p \
  renders/preview/S12_TITLE_CARD_test.mp4
ffprobe -v error -select_streams v:0 \
  -show_entries stream=width,height,r_frame_rate,codec_name -of default=nw=1 \
  renders/preview/S12_TITLE_CARD_test.mp4
```

In CI, `.github/workflows/build-shots.yml` runs steps 1–2 on every push that
touches a shot or the validators, and steps 1–5 when a human runs the workflow
with `render_test` on.

---

## 2. Files and contracts

| File | Direction | Contract |
|---|---|---|
| `blender/shots/<Shot ID>/shot.json` | source | frame range, fps, camera name/lens/station, tier, resolution, samples, markers, event frames |
| `blender/shots/<Shot ID>/build.py` | source | builds the scene headless from the world helper; prints `SHOT_BUILD_OK`; writes `<Shot ID>_build.json` |
| `build/shots/<Shot ID>.blend` | build output | 1920×1080, 24 fps, Cycles CPU, 16-bit PNG path, one camera, markers |
| `scripts/quality_control/validate_blend.py` | gate | scene name, frame range, fps, resolution, engine, one camera + lens, markers, finite transforms, no missing external file; prints `VALIDATE_BLEND_OK` |
| `scripts/rendering/render_frames.py` | renderer | `renders/frames/<Shot ID>/<Shot ID>_<frame:04d>.png`; skips valid existing frames; `render_stats_chunk_<n>.json`; prints `RENDER_FRAMES_OK` |
| `scripts/quality_control/check_frames.py` | gate | exist, size, PNG header resolution, mean luminance, black frames (with allowed ranges), luminance jump; prints `CHECK_FRAMES_OK` |

Naming, frame numbers and marker names come from `TECHNICAL_SPECIFICATION.md` §5
and §8. Do not rename them without a specification change.

---

## 3. Measured results (agent VM, not a GitHub runner)

The agent VM has **2 vCPU and 4 GiB RAM**, so these numbers are only a lower
bound for what a 4-core runner will do. They are recorded so the loop has real
evidence, not as production estimates.

| Step | Result |
|---|---|
| Build `S12_TITLE_CARD.blend` | 805,612 bytes, 41 objects (37 meshes, 3 lights, 1 camera) |
| `validate_blend.py` | 24 checks, 0 failed |
| Chunk 0, frames 1897–1902, 320×180, 8 spp + OIDN | 6 frames, 18.9 s wall, **3.14 s/frame** |
| Chunk 1, frames 1903–1908, same settings | 6 frames, 18.6 s wall, **3.10 s/frame** |
| Resume (chunk 0 run again) | 6 kept, 0 rendered, 0.0 s |
| `check_frames.py`, frames 1897–1908 | 12/12 ok, 0 missing, 0 bad, 0 black |
| Negative test (one frame deleted) | `CHECK_FRAMES_FAILED`, exit 1, missing frame named |
| Assembly | H.264, 320×180, 24/1, 12 frames |
| Frame size at 320×180, 8-bit | about 230 KB per PNG |

These are **blockout frames**, not look-dev frames. The scene is flat and hazy
on purpose: it has no textures, no hero assets and no rain. Do not judge the
film's look from it.

---

## 4. What this loop does not prove yet

1. Real per-frame cost at 1920×1080 with 96–128 samples, on a 4-core runner.
   The chunk sizes in `RENDER_CALIBRATION.md` §4 are still the stand-in probe's
   numbers (D-022). T-016 stays open until S12 and one hero shot are measured.
2. The `render-test` job has not run on GitHub Actions yet. The push run
   [52567680111](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52567680111)
   passed build and validation on a 4-core runner in 32 s, but the test render
   needs an authenticated `workflow_dispatch`. The first dispatch is the proof;
   record its URL in `PRODUCTION_STATE.md` §11.
3. Chunk failure recovery across jobs: resume is proven inside one job. Re-running
   a failed job alone keeps its artifact only if the artifact step uploads what
   already exists (it does, because frames are written to disk and uploaded with
   `if: always()`).
4. Audio, titles and the fade are not in the loop yet. S12's fade is only a
   marker and a manifest entry; the picture is still constant exposure.
5. 16-bit output is set in the `.blend`, but the test render uses 8-bit for
   size. The film render must keep 16-bit.
