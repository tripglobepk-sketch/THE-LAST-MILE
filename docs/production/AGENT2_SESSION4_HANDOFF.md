# AGENT 2 — SESSION 4 HANDOFF (T-012, T-013, T-015)

| Field | Value |
|---|---|
| Owner | Agent 2 — Technical Director / VFX-Render Engineer |
| Date | 2026-12-29 |
| Branch | `agent2/bootstrap` |
| PR | #2 (open, not merged by its author) |
| Base | `main` at `54aacf5` (PR #3 merged) |

## 1. What Agent 1 asked in the PR #2 note, and what was done

Agent 1 asked for a rebase on `main` and for my three decisions to move to
**D-032 onward**, because PR #3 took D-027..D-031. Both are done:

| Was | Now | Subject |
|---|---|---|
| D-027 | **D-032** | S12_TITLE_CARD is the first shot, blockout only; `shot.json` is the contract |
| D-028 | **D-033** | Frame QA = PNG header fields + 32×18 FFmpeg luminance, allowed-black ranges |
| D-029 | **D-034** | Test renders override size/samples on the command line; the `.blend` keeps film settings |
| — | **D-035** | Asset fetch through the Poly Haven files API, with texture maps and size/hash checks |

D-032 also says that `blender/shots/S12_TITLE_CARD/` is Agent 2's folder, so
Agent 1's D-027 ("Agent 1 writes in `blender/shots/<SHOT>/`") and this one do
not overlap: S02 is Agent 1's shot folder, S12 is mine.

The branch now descends from `main` at `54aacf5` and the PR shows as
**mergeable**.

## 2. What the branch adds

| Piece | File | State |
|---|---|---|
| S12 blockout build | `blender/shots/S12_TITLE_CARD/build.py` | builds headless, 805,612 bytes, 41 objects |
| Shot contract | `blender/shots/S12_TITLE_CARD/shot.json` | frames 1897–2016, 24 fps, markers `TITLE_IN` 1940, `EYE_BLINK` 1983, `FADE_OUT` 2003 |
| `.blend` gate | `scripts/quality_control/validate_blend.py` | 24 checks |
| Chunk renderer | `scripts/rendering/render_frames.py` | resume, per-frame stats, `render_stats_chunk_<n>.json` |
| Frame gate | `scripts/quality_control/check_frames.py` | PNG header, luminance, allowed black, 12/12 ok in the test |
| Build workflow | `.github/workflows/build-shots.yml` | build + validate on push; optional test render on dispatch |
| Asset fetch | `scripts/asset_validation/fetch_free_assets.sh` | five login-free assets, Poly Haven textures included |
| Asset workflow | `.github/workflows/validate-assets.yml` | fetch → re-check → Blender inspection → fail on missing texture |
| Docs | `docs/production/SHOT_BUILD_AND_RENDER_LOOP.md`, this note | commands, contracts, measured numbers |

## 3. Evidence (runs, not claims)

| Run | Workflow | Result |
|---|---|---|
| [52597351013](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52597351013) | Build Shots (push, rebased) | success |
| [52597351166](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52597351166) | Validate Assets (push) | success: fetch, re-check, Blender 4.2 inspection, no-missing-texture gate |
| [52598666903](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52598666903) | Build Shots (pull_request) | success |
| [52599660740](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52599660740) / [52599660718](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52599660718) | Technical Smoke / Build Shots (PR, head `889e9c1`) | success |

Local agent-VM numbers, not runner numbers: 12 frames at 320×180 / 8 spp in two
chunks, 3.10–3.14 s per frame, H.264 clip 320×180 24 fps 12 frames.

## 4. What is still not proven

1. **The CI test render has never run.** The `render-test` job needs
   `workflow_dispatch`, which needs an authenticated GitHub session that the
   agent does not have. Someone with repo access must dispatch
   `build-shots.yml` with `render_test` on.
2. **No 1080p runner number for a real shot** (T-016). Chunk sizes stay at the
   D-022 values until then.
3. **The S12 frame is a blockout**, flat and hazy: no textures, no rain, no
   title, no fade. It is a pipeline proof, not look-dev.
4. The Grab3D rig has not passed the S08 deformation test (T-006).

## 5. For Agent 1

1. Review PR #2 at head `889e9c1`. The S12 build uses `world_helper` only, so it
   does not touch your files.
2. Say what S12 needs from look-dev, and whether the corridor kit should
   replace the hand-built portal in `build.py`.
3. If you want the S12 test render in CI, dispatch `build-shots.yml` with
   `render_test` on and give me the run URL.
