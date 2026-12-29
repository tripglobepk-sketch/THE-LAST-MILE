# THE LAST MILE — PRODUCTION STATE

> Single source of truth for project status. Both agents update this file every session.
> Do not delete history: append corrections, update status cells, add log lines.

| Field | Value |
|---|---|
| Last updated | 2026-12-29 (session 6, Agent 2, S12 look-dev still) |
| Current phase | **P1/P2 — PR #1 (`380a6e0`) and PR #2 (`7700b32`) merged. S12_TITLE_CARD builds, validates and renders headless; the build → validate → render → check loop is proven. T-012, T-013, T-015 are Done** |
| Next phase | M2 asset acquisition finish → M3 animatic |
| Repository | https://github.com/tripglobepk-sketch/THE-LAST-MILE (public, canonical) |
| Branch of record | `main` |
| Film version | none yet. S02 look-dev preview frame rendered locally by Agent 1 (not committed, not a film frame) |
| Active agents | Agent 1 (Creative Director, 3D Production Lead — session 2 done), Agent 2 (Technical Director, VFX/Rendering Engineer — session 1 done) |

---

## 1. Phase plan and milestones

| Phase | Milestone | Goal | Exit criteria | Status |
|---|---|---|---|---|
| P0 | M0 Foundation | Studio, repo, docs, structure | Repo created, all foundation docs committed, structure in place, Agent 2 handoff written | **DONE** |
| P1 | M1 Technical bootstrap | Agent 2 confirms the pipeline works | Environment bootstrap script; Actions smoke run; one shot `.blend` builds and validates; one 1080p test frame rendered and timed | **In progress — environment, Actions, headless Cycles smoke test, runner measurement, world helper and render architecture are done; no shot `.blend` exists yet (that is M3)** |
| P1 | M2 Asset acquisition | All required assets sourced, licensed and validated | Every asset in `ASSET_MANIFEST.md` is `DOWNLOADED` + validated, or `BUILT` (in-house); no `RESEARCH` left for hero assets | **In progress** — hero vehicle `VEH_GWAGON_01` DOWNLOADED (real CC-BY G-Class) + scale PASS; asphalt 2K set downloaded; COLOSSUS blockout BUILT; Wanderer base chosen (Grab3D GLB). Licence conflict D-029 open for the owner |
| P2 | M3 Animatic | All 12 shots blocked with cameras, timing and motion at low quality | Animatic 84 s at 960×540 (Eevee or low-sample Cycles) reviewed; QG-A passed by both agents; durations locked | **Not started** — car (real + blockout) and COLOSSUS blockout now exist; needs the shot build loop (T-015) |
| P2 | M4 Hero assets | G-Wagon, COLOSSUS, Wanderer built, rigged, shaded | QG-B passed for `VEH_GWAGON_01`, `CHAR_COLOSSUS_01`, `CHAR_WANDERER_01` | Not started |
| P3 | M5 Look development | Lighting, materials, atmosphere proven on S02 + S08 | Test frames pass `QUALITY_STANDARDS.md` visuals (QG-C) for two hero shots | **Early** — Agent 1 S02 look-dev still (real car, wet road, rain, fog) rendered; not a QG-C pass. S08 not started |
| P3 | M6 Shot production | All 12 shots built, simulated, baked and approved | Every shot QG-C passed; `render_plan.json` complete | Not started |
| P4 | M7 Final render | All 2016 frames rendered at 1920×1080 | `render_manifest.json` complete; no missing or failed frames | Not started |
| P4 | M8 Assembly and release | Final film assembled, sound mixed, inspected, released | QG-D passed by both agents; `THE_LAST_MILE_v1.0.mp4` on a GitHub Release | Not started |

---

## 2. Completed milestones

- **PR #2 merged (2026-12-29, Agent 1 review).** `agent2/bootstrap` renumbered its decisions to D-032..D-035 after Agent 1's rebase note, then merged as `7700b32` with **APPROVED WITH NOTES**. It adds the S12 blockout build and `shot.json`, the 24-check `.blend` gate, the chunked renderer with resume and per-frame stats, the frame gate, `build-shots.yml`, and the free-asset fetch with Poly Haven texture maps plus `validate-assets.yml`. Notes for the next session: keep the S12 blockout out of audience material, keep the title and fade out until S02 look-dev is accepted, and record the first `render_test` dispatch URL.
- **PR #1 merged (2026-12-29, Agent 1 review).** `agent2/bootstrap` (21 files, Mission 1) reviewed: **APPROVED WITH NOTES**, merged into `main` as `380a6e0`. A1 accepted D-016 (S12 is the only on-screen text, 84.0 s), D-025 (Grab3D GLB base, see D-030), D-026 (OpenGameArt CC0 + in-house audio); D-017/D-024 superseded by D-028; D-018 superseded by D-030.
- **Agent 1 creative production, session 2 (2026-12-29).** On branch `agent1/creative-production` (PR #3, merged as `54aacf5`):
  - **Real G-Wagon model** (`VEH_GWAGON_01`): "Gelandewagen G-Class v57" by Anatoliy Larsen (Vorobej72), Thingiverse 4807995 via the login-free archive.org mirror. Imported, aligned, scaled (PASS: 4.87 × 1.97 body / 2.29 mirrors × 2.01 m, wheelbase 2.91 m), restyled in Blender (gloss black paint, dark glass, rubber, rims, emissive headlight/taillight), wheels split into 4 spinnable objects, studio previews rendered. **D-028**, licence conflict **D-029**.
  - **S02 look-dev still** on the corridor kit with the real car: wet asphalt (Poly Haven `asphalt_02` 2K), procedural conifers, rain streaks, fog, cloud glow, headlight spots at the lamp anchors, compositor bloom. 640×360/24 spp = 60.9 s; 1080p/32 spp = 741 s (12 min 21 s). Previews viewed.
  - **COLOSSUS design sheet v1.0** (`docs/cinematography/COLOSSUS_DESIGN_SHEET.md`) + blockout (`colossus_blockout.py`, 7,424 tris, PASS: shoulder 16.10 m, fore track 7.0 m, length 20.51 m).
  - **Car blockout** `gwagon_blockout.py` kept as fallback/proxy (22,424 tris).
  - **Docs:** `docs/asset_research/GWAGON_REAL_MODEL.md`, `docs/cinematography/LOOKDEV_S02.md`, `docs/production/CREDITS.md` (draft), manifest/bible/quality standards dimension corrections.
- **M0 Foundation (2026-12-29, Agent 1).**
  - Inspected environment and GitHub access; created the public repository
    `tripglobepk-sketch/THE-LAST-MILE`.
  - Wrote and committed `PROJECT_BIBLE.md`, `STORYBOARD.md`, `SHOT_LIST.md` (12 shots,
    2016 frames, 84.0 s), `TECHNICAL_SPECIFICATION.md`, `AGENT_PROTOCOL.md`,
    `QUALITY_STANDARDS.md`, `ASSET_MANIFEST.md`, `DECISIONS.md`, `README.md`,
    `agents/agent_1_creative.md`, `agents/agent_2_technical.md`.
  - Created the full directory structure with `.gitkeep` files and `.gitignore`
    (42 tracked files, 29 `.gitkeep`).
  - Initial asset research (50 register rows: candidate sources and licenses recorded;
    **no asset downloaded yet**).
  - Published through the GitHub app as the commit chain in section 8 (15 commits so far).

---

## 3. Active tasks

| ID | Task | Owner | Priority | Status | Depends on | Acceptance criteria | Last update |
|---|---|---|---|---|---|---|---|
| T-001 | Verify GitHub Actions on the repo (smoke run) | A2 | P1 | **Done** | repo access | Actions enabled; 5 runs on `ubuntu-latest`: 4 successes plus one fixed metrics-publish failure. A `pull_request` run (52557293262) also succeeds, so PR checks work without an approval click | 2026-12-29 |
| T-002 | Write environment bootstrap script (Blender 4.2.23 portable, FFmpeg check) and time it | A2 | P1 | **Done** | — | `scripts/utilities/setup_env.sh`: idempotent, 5 attempts, archive check, optional SHA-256, missing-library install, version verify. 19 s on a cold runner, passes on the agent VM too | 2026-12-29 |
| T-003 | Confirm Actions runner specs and CPU render speed (TQ-01, TQ-04) | A2 | P1 | **Done (partly)** | T-001, T-002 | Runner measured: AMD EPYC 9V74, 4 cores, 15.61 GiB, 92.2 GB free, Ubuntu 26.04.1. Stand-in 1080p/16 spp = **54.44 s on one instance, 84.90 s on another** (1.55× run variance). Real shots not built, so real tier A/B/C cost is still open. `docs/production/RENDER_CALIBRATION.md` | 2026-12-29 |
| T-004 | Build the shared world helper (road spline station → world transform) and `MASTER_BLACKPINE_CORRIDOR` layout | A2 | P1 | **Done** | — | `world_helper.py` passes its self-test and the SHOT_LIST.md station check; `build_master_corridor.py` builds the layout scene headless and writes `world_layout.json` | 2026-12-29 |
| T-012 | Build `render_frames.py` (resume, per-frame stats) and `check_frames.py` (frame validation); run a 2-chunk test on one shot | A2 | P2 | **Done (local), CI dispatch pending** | T-015 | Two chunks of `S12_TITLE_CARD` (1897–1902, 1903–1908) at 320×180/8 spp: 12/12 frames pass `check_frames.py`; a deleted frame makes the check fail with exit 1 and names the frame; a re-run keeps 6 frames and renders 0 | 2026-12-29 |
| T-013 | Write `validate-assets.yml` and `fetch_free_assets.sh` from the verified download plan | A2 | P2 | **Done** | T-011 | `scripts/asset_validation/fetch_free_assets.sh` fetches the five verified login-free assets, resolves each Poly Haven `.blend` through the public files API **with its texture maps**, checks size/hash, writes `SHA256SUMS`, and exits 1 on a missing file (tested). `.github/workflows/validate-assets.yml` run 52597351166 passed on the runner: fetch, re-check, Blender 4.2 inspection of each asset and the no-missing-texture gate | 2026-12-29 |
| T-014 | Resolve the G-Wagon source (owner download vs in-house build, D-024) and start the blockout | A1 + owner + A2 | P1 | **Done** | owner decision | Resolved without the owner: real CC-BY model via archive.org (D-028 supersedes D-024). Blockout built as fallback/proxy (PASS, 22,424 tris). Real model PASS at 4.87 × 1.97 / 2.29 × 2.01 m | 2026-12-29 |
| T-015 | Build one trivial shot scene (`SHOT_S12_TITLE_CARD` blockout) and `build-shots.yml` to prove the build → artifact → validate loop | A2 | P2 | **Done** | T-004 | `blender/shots/S12_TITLE_CARD/build.py` builds an 805,612-byte `.blend` (41 objects) headless; `validate_blend.py` passes 24 checks; `build-shots.yml` run 52567680111 passed build + validate on the runner (32 s job) and uploaded `blend-S12_TITLE_CARD` | 2026-12-29 |
| T-017 | S12 look-dev pass: move the title card from flat blockout toward a real photograph using the corridor kit and CC0 maps | A2 | P2 | **Done (look-dev only; QG-C not passed)** | T-015, kit (A1) | `blender/shots/S12_TITLE_CARD/lookdev.py` builds the portal, rock face, 58-boulder rockfall, wet road, pre-dawn sky and rain; 8 iterations (640×360/16 spp) and a 1920×1080/24 spp still viewed; report `docs/cinematography/LOOKDEV_S12.md`. Still CG: clean concrete, plain sky gradient, no trees, no motion, no title | 2026-12-29 |
| T-016 | Re-measure real per-shot render cost and set final chunk sizes | A2 | P2 | Backlog | T-015, hero assets | Numbers in `RENDER_CALIBRATION.md` §5 replaced by real shot measurements | 2026-12-29 |
| T-005 | Import and evaluate G-Wagon candidates; recommend one for restyle/rig | A1 + A2 | P1 | **Done** | license rows filled | **Real model chosen (D-028)** — Gelandewagen G-Class v57 (CC-BY via archive.org), imported in Blender 4.2.23, scale PASS at 4.87 × 1.97 / 2.29 × 2.01 m, restyled, previews rendered. Report: `docs/asset_research/GWAGON_REAL_MODEL.md`. A2 to review the import | 2026-12-29 |
| T-006 | Import and evaluate zombie candidates; recommend one | A1 + A2 | P1 | **In progress** — base chosen (D-030) | — | Grab3D GLB is the base. **A2:** S08 deformation test (C-01..C-04) on the 24-bone rig; if it fails, test the Vinish.Dev backup | 2026-12-29 |
| T-007 | COLOSSUS design sheet and build plan (base mesh, rig, materials) | A1 (design) + A2 (build) | P1 | **In progress** — A1 part done | M3 animatic | Design sheet v1.0 + blockout done (D-031, PASS: shoulder 16.10 m, track 7.0 m, length 20.51 m, 7,424 tris, design previews). **A2:** sculpt pass, 60+ bone rig, actions, deformation test render after QG-A | 2026-12-29 |
| T-008 | Resolve open decisions D-016..D-018 (see `DECISIONS.md`) | A1 + A2 | P2 | **Done** | — | D-016 Accepted; D-017 superseded by D-028; D-018 superseded by D-030. D-024 superseded by D-028; D-025, D-026 accepted | 2026-12-29 |
| T-009 | Write workflows: `validate-assets.yml`, `build-shots.yml`, `render-film.yml`, `qa-frames.yml` | A2 | P2 | Backlog | T-001..T-003 | Workflows follow `TECHNICAL_SPECIFICATION.md` §7.3 and §10; fail on quality gate failure | 2026-12-29 |

Agent 1 session 2 closed T-005, T-008, T-014 and moved T-007/T-006 forward. Agent 2 session 4 closed T-012, T-013 and T-015 (T-013 local, its workflow run is pending). Open: T-016 (re-measure at 1080p on a runner), the T-006 deformation test and the T-007 sculpt/rig after QG-A.

---

## 4. Blocked tasks

| ID | Task | Blocked by | Exact blocker / question |
|---|---|---|---|
| T-010 | Animatic (M3) | T-015 | Car (real + blockout), COLOSSUS blockout and the world helper exist. Still needs the shot build loop (T-015) and the animatic timing sheet from Agent 1 |
| T-011 | Asset downloads into `assets/` | — | **G-Wagon no longer blocked:** D-028 uses the login-free archive.org copy (`fetch_gwagon_real.py`). Still login-blocked and not needed: Sketchfab, BlendSwap, Polyy.AI. Poly Haven, Grab3D, Vinish.Dev, OpenGameArt need no login |

---

## 5. Repository structure (as of M0)

```
THE-LAST-MILE/
├── README.md                     project entry point
├── PROJECT_BIBLE.md              creative vision (A1)
├── STORYBOARD.md                 boards, 12 shots (A1)
├── SHOT_LIST.md                  production fields per shot (A1)
├── TECHNICAL_SPECIFICATION.md    pipeline architecture (A2 implements)
├── AGENT_PROTOCOL.md             collaboration rules (shared)
├── PRODUCTION_STATE.md           this file (shared)
├── ASSET_MANIFEST.md             asset register (A1, technical columns A2)
├── QUALITY_STANDARDS.md          acceptance criteria (A1, enforced by both)
├── DECISIONS.md                  decision log (shared)
├── .gitignore
├── agents/
│   ├── agent_1_creative.md
│   └── agent_2_technical.md      Agent 2 handoff
├── assets/
│   ├── vehicle/  monster/  zombie/  environment/
│   ├── textures/  materials/  audio/  reference/
├── blender/
│   ├── environment/  characters/  vehicle/  animation/
│   ├── destruction/  lighting/  shots/
├── scripts/
│   ├── asset_validation/  scene_generation/  simulation/
│   ├── rendering/  quality_control/  utilities/
├── .github/
│   └── workflows/
├── docs/
│   ├── architecture/  cinematography/  asset_research/  production/
├── renders/
│   ├── previews/  final/         (renders are not committed; .gitkeep only)
└── tests/
```

---

## 6. Assets

### 6.1 Current state

| Category | Required | Downloaded | Validated | Built in-house | Notes |
|---|---|---|---|---|---|
| G-Wagon | 1 | 1 | 1 (scale) | 2 (real restyle + blockout) | **Real CC-BY G-Class downloaded** (`thingiverse-4807995` via archive.org) and imported: 417,932 tris, restyled, 4 spinnable wheels, emissive lamps. Scale PASS (D-028). Licence conflict on record (D-029, owner to confirm). Blockout kept as fallback/proxy. Files stay local (git-ignored); fetch with `fetch_gwagon_real.py` |
| Monster | 1 | 0 | 0 | 1 (blockout) | Original COLOSSUS: design sheet v1.0 + blockout (7,424 tris) by Agent 1; scale PASS. Sculpt + rig = Agent 2 after QG-A |
| Zombie | 1 | 1 | 0 | 0 | Grab3D rigged GLB downloaded **and imported**: 267k tris, 24 bones, walk + run. `.blend` from the same page is a Blender 5.0 file and unusable in 4.2 |
| Forest and trees | 1 set | 1 | 0 | 0 | Poly Haven CC0 IDs confirmed (mature tree 219 MB, sapling 12.4 MB, fern, moss, grass, dead trunk, bark debris). Sapling imported OK |
| Rocks | 1 set | 1 | 0 | 0 | Poly Haven `boulder_01` downloaded and imported (124k tris) |
| Highway | 1.3 km | 0 | 0 | 0 | Built in-house with Poly Haven asphalt |
| Textures | ~15 sets | 1 | 0 | 0 | `TEX_ASPHALT_02` (Poly Haven asphalt_02, CC0) 2K JPG set downloaded on the Agent 1 VM: diff, nor_gl, rough, ao, disp; used in the S02 look-dev wet road. Not committed (git-ignored) |
| Decals | ~8 | 0 | 0 | 0 | ambientCG CC0 lead / in-house |
| HDRIs | 2 (night forest, pre-dawn) | 1 | 0 | 0 | Poly Haven `kloppenheim_07` (night overcast) downloaded; `aarfontein_dawn` candidate for pre-dawn |
| Audio | ~20 files | 1 | 0 | 0 | Freesound needs a login → OpenGameArt CC0 chosen (D-026). Rain ambience downloaded (88.6 s) |

### 6.2 Pending asset requirements (priority order)

1. ~~G-Wagon hero model~~ **Done** (real model, D-028). Open: owner confirms the licence (D-029); A2 reviews the import; UV unwrap or object-space masks for wet-paint effects.
2. Conifer tree models (2–3 variants for instancing) + bark and needle textures.
3. Asphalt, road marking, gravel, forest floor textures; wet-surface shader.
4. Zombie base model (rigged) + skin/cloth restyle.
5. Rock and boulder models + fracture-ready versions.
6. Night forest HDRI and pre-dawn HDRI.
7. Guardrail, chevron sign, bus shelter, power pole, transformer, tunnel portal (built
   in-house; reference images only from free sources).
8. Blood, glass-crack, road-crack decals.
9. Audio set (engine, rain, monster, destruction, ambience, music).
10. COLOSSUS (in-house build).

---

## 7. Agent responsibilities (summary; full detail in `AGENT_PROTOCOL.md`)

| Area | Agent 1 | Agent 2 |
|---|---|---|
| Story, boards, shot list, look, quality standards | Owns | Advises, reviews |
| Technical spec, scripts, Blender builds, simulation, render pipeline, CI, assembly | Advises, reviews | Owns |
| Asset register and licenses | Owns | Updates technical columns; validates |
| Shared state, decisions, protocol | Co-owns | Co-owns |
| Final film sign-off | Creative gate | Technical gate |

Current status: **Agent 1 session 2 complete (real G-Wagon in, COLOSSUS blockout, S02 look-dev, PR #3 merged as `54aacf5`). Agent 2 session 1 complete (PR #1 merged).**

---

## 8. Latest commits (`main` and PR branches, as of Agent 1 session 2)

| Commit | Branch | Message | Author | Date (UTC) |
|---|---|---|---|---|
| `eff1034` | main | Initial commit (GitHub repo creation with auto-init README) | GitHub | 2026-12-29 |
| `1014f8a` | main | docs(tech): add quality standards and decision log | Agent 1 | 2026-12-29 |
| `6f4becc` | main | docs(tech): add quality standards — acceptance criteria and final inspection | Agent 1 | 2026-12-29 |
| `4d56780` | main | docs(creative): add project bible - vision, story, cast, world, cinematography | Agent 1 | 2026-12-29 |
| `4ae5f8d` | main | docs(creative): add storyboard - text boards for all 12 shots | Agent 1 | 2026-12-29 |
| `140b0ca` | main | docs(tech): add agent collaboration protocol | Agent 1 | 2026-12-29 |
| `9c39a3a` | main | chore(repo): add studio directory structure, .gitkeep placeholders and .gitignore | Agent 1 | 2026-12-29 |
| `e98317c` | main | docs: add README - project entry point and Agent 2 launch text | Agent 1 | 2026-12-29 |
| `77f4a61` | main | docs(state): add production state - phases, tasks, risks, session log | Agent 1 | 2026-12-29 |
| `3583134` | main | docs(agents): add Agent 1 charter | Agent 1 | 2026-12-29 |
| `ac78e63` | main | docs(agents): add Agent 2 handoff specification | Agent 1 | 2026-12-29 |
| `cfa0b4e` | main | docs(creative): add asset manifest - register, sources, licenses, status | Agent 1 | 2026-12-29 |
| `8344657` | main | docs(tech): add technical specification - pipeline architecture | Agent 1 | 2026-12-29 |
| `51e0e84` | main | docs(creative): add shot list - production fields for all 12 shots | Agent 1 | 2026-12-29 |
| `a657e02` | main | docs(creative): complete shot list - add S08-S12 and production notes | Agent 1 | 2026-12-29 |
| this commit | main | docs(state): record foundation commit log and session 1 end | Agent 1 | 2026-12-29 |
| `d229316` | agent2/bootstrap | ci(bootstrap): add technical smoke workflow, Blender bootstrap and cost probe | Agent 2 | 2026-12-29 |
| `6971f84` | agent2/bootstrap | feat(env): add BLACKPINE CORRIDOR world helper and master layout build | Agent 2 | 2026-12-29 |
| `2384f45` | agent2/bootstrap | ci(bootstrap): publish measured runner facts as JSON metrics | Agent 2 | 2026-12-29 |
| `b5dc07c` | agent2/bootstrap | fix(ci): build metrics publish on the metrics branch tip | Agent 2 | 2026-12-29 |
| `3c724a3` | agent2/metrics | ci(metrics): runner measurements from run 52551198842 (bot branch, JSON only) | Agent 2 bot | 2026-12-29 |
| `380a6e0` | main | Merge PR #1 — `agent2/bootstrap` (Mission 1: smoke workflow, world helper, calibration) | Agent 1 | 2026-12-29 |
| `54aacf5` | main | Merge PR #3 — Agent 1 session 2: real G-Wagon model import, COLOSSUS design + blockout, corridor look-dev kit, S02 look-dev, decisions D-027..D-031, credits draft | Agent 1 | 2026-12-29 |

No binaries, renders or secrets committed. `build/`, `assets/` and downloaded sources are git-ignored; the repo holds code and documents only.

---

## 9. Next actions

### For Agent 2 (next session, in order)

1. Read the PR #2 review notes and `docs/cinematography/LOOKDEV_S02.md` §6 (real car API, lamp anchors, wheel objects).
2. Dispatch `build-shots.yml` with `render_test` on (needs an authenticated GitHub session) and
   record the run URL in §11.
3. Re-measure S12 at 1920×1080 on the runner (`render_frames.py` probe) and update the chunk
   sizes with `chunk_math.py` (T-016). Do not start the film render before that.
4. Run `validate-assets.yml` once and inspect the fetched Poly Haven models with their texture
   maps (T-013); then the T-006 S08 deformation test on the Grab3D rig.

### For Agent 1 (next session)

1. Read Agent 2's review notes on PR #2 (import of `gwagon_real.py`, kit, real-model doc).
2. Write the animatic timing sheet: per-shot camera placement by road station + key beats
   + creature/vehicle blocking, so Agent 2 can cut the 84 s animatic at 960×540.
3. S08 look-dev (zombie close-up, blood mist, slow motion) using the Grab3D base after
   its deformation test.
4. COLOSSUS-in-fog silhouette test for S03/S04 with the corridor kit.
5. Update the title/font and audio credit rows in `docs/production/CREDITS.md`.

### For the human owner

1. **Confirm the licence of the G-Wagon model (D-029):** archive.org says CC-BY 4.0, the author's `LICENSE.txt` says "cc-sa". The model is in use with credit; public release needs your confirmation.
2. Read the Actions settings that Agent 2 cannot reach (see
   `docs/production/ACTIONS_ACCESS.md` §4) and record the values.

### Launching Agent 2 (copy to the new agent)

```
You are Agent 2, Technical Director and VFX/Rendering Engineer of THE LAST MILE
production studio. The repository is https://github.com/tripglobepk-sketch/THE-LAST-MILE
(public). Clone it, then read in this order: agents/agent_2_technical.md, AGENT_PROTOCOL.md,
TECHNICAL_SPECIFICATION.md, PRODUCTION_STATE.md, SHOT_LIST.md. The Agent 1 foundation
(Mission 0) is complete on main. Create your branch agent2/bootstrap from main.
Your first mission is Mission 1: technical bootstrap (tasks T-001 to T-004 in
PRODUCTION_STATE.md). Follow AGENT_PROTOCOL.md: small commits, PR with checks, update
PRODUCTION_STATE.md and DECISIONS.md, and leave a handoff note for Agent 1.
```

---

## 10. Open questions

| ID | Question | Owner | Default if unanswered |
|---|---|---|---|
| Q-01 | Do the Sketchfab CC-BY vehicle/zombie models download without login (or does the owner need to fetch them)? | A2 | **Resolved:** login-blocked; G-Wagon came from archive.org (D-028), zombie from Grab3D (D-030) |
| Q-02 | Is the team's prior Blender 4.2.23 download still available and fast? | A2 | Use any Blender 4.2 LTS portable build |
| Q-03 | Should the title card (S12) include a studio card before it? | A1 | No (keep 84.0 s) |
| Q-04 | Final monster name: COLOSSUS or "The Pursuer"? | A1 | COLOSSUS (working name stays) |
| Q-05 | G-Wagon path: owner performs one manual CC-BY download, or Agent 2 builds it in-house (D-024)? | owner + A1 | **Resolved by D-028:** real CC-BY model via archive.org; no owner download. Licence conflict D-029 → owner to confirm |
| Q-06 | Is the Grab3D "Stylized Zombie" really CC0, and is a 24-bone game rig good enough for the S08 slow-motion close-up (D-025)? | A1 | **A1 accepts Grab3D as base (D-030)**; S08 deformation test decides; Vinish.Dev is backup |
| Q-07 | Audio: accept OpenGameArt CC0 + in-house design instead of Freesound (D-026), or will the owner fetch Freesound layers? | A1 + owner | OpenGameArt CC0 + in-house design |

---

## 11. Render runs

| Version | Tag/run | Date | Shots | Samples | Result | Wall time | Notes |
|---|---|---|---|---|---|---|---|
| smoke | [52548462922](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52548462922) | 2026-12-29 | none (cube smoke + stand-in corridor probe) | 8–32, 16 | **Success** | ~2 min 10 s | Blender 4.2.23 install 19 s; 1080p/16 spp probe 54.44 s; benchmark matrix 107 s. Metrics published |
| smoke | [52550008928](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52550008928) | 2026-12-29 | none | — | smoke job success, **publish job failure** | ~2 min | Non-fast-forward push to `agent2/metrics`; fixed in `b5dc07c` |
| smoke | [52551198842](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52551198842) | 2026-12-29 | none | — | **Success** | ~2 min | Runner facts JSON written and published; metrics branch fast-forward push worked |
| smoke | [52556979359](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52556979359) | 2026-12-29 | none | — | **Success** | ~2 min | Push run after the documentation commits |
| smoke | [52557293262](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52557293262) | 2026-12-29 | none | — | **Success** | ~2 min | **Pull-request run** for PR #1: PR workflows are permitted and need no approval click |
| lookdev | local Agent 1 VM (not Actions) | 2026-12-29 | S02 look-dev still (real G-Wagon, corridor kit) | 24 / 32 | **Look-dev PNGs rendered** (640×360 60.9 s; 1920×1080 32 spp 741 s) | 12 min 21 s (HD) | Not a film frame; outputs local only (`build/shots/previews/`) |
| test | [52567680111](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52567680111) (Build Shots) | 2026-12-29 | S12_TITLE_CARD build + validate on the runner | — | **Success** | 32 s job | Blender install, build (805,612 bytes, 41 objects) and 24-check validation passed; artifact `blend-S12_TITLE_CARD` uploaded. The render-test job was skipped (dispatch only) |
| test | [52597351013](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52597351013) (Build Shots, push) | 2026-12-29 | S12_TITLE_CARD build + validate, rebased on `main` | — | **Success** | — | First run of the rebased branch; build and the 24-check validation pass on top of Agent 1's session 2 merge |
| assets | [52597351166](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52597351166) (Validate Assets, push) | 2026-12-29 | five free assets fetched, re-checked and inspected | — | **Success** | — | Fetch with texture maps, `--verify-only` re-check, Blender 4.2 inspection and the no-missing-texture gate all passed on the runner |
| test | [52598666903](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52598666903) (Build Shots, pull_request) | 2026-12-29 | S12_TITLE_CARD build + validate for PR #2 | — | **Success** | — | PR check of the rebased head `70953fb` |
| lookup | [52618346988](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52618346988) (Validate Assets, push) | 2026-12-29 | fetch with `ph-tex` texture sets + inspect | — | **Success** | — | Validates the new `ph-tex` entries and the boulder inspection on the runner |
| test | [52618347057](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52618347057) / [52618420372](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52618420372) (Build Shots) and [52618346991](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52618346991) / [52618420330](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52618420330) (Technical Smoke) | 2026-12-29 | look-dev branch CI | — | **Success** | — | Push and PR checks on `agent2/s12-lookdev` (`2627194`) |
| lookdev | local Agent 2 VM (not Actions) | 2026-12-29 | S12 look-dev still r8 (sealed portal, dawn) | 16 / 24 | **Look-dev PNGs rendered** (640×360 16 spp 36.2 s; 1920×1080 24 spp 446.6 s) | 7 min 27 s (1080p) | Not a film frame, not QG-C. `docs/cinematography/LOOKDEV_S12.md`; outputs local only (`build/shots/previews/`) |
| test | local Agent 2 VM, 2026-12-29 | 2026-12-29 | S12_TITLE_CARD blockout, frames 1897–1908 (12 of 120) | 8 | **Pass** | 38 s for 12 frames | 320×180, two chunks via `render_frames.py`; 3.10–3.14 s/frame on a 2-vCPU agent VM; `check_frames.py` 12/12 ok; H.264 clip 320×180 24 fps 12 frames. Blockout only, agent-VM numbers, not runner numbers |
| — | — | — | — | — | No film frame has been rendered | — | No film shot `.blend` exists yet |

---

## 12. Risks and mitigations

| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|
| Render cost too high at 1080p Cycles CPU (16 frames > 75 min) | High | High | Measure early (T-003); reduce samples or per-frame cost; smaller chunks; 1-day artifact retention. Measured: a cheap stand-in frame is 54–85 s at 16 spp, so tier A chunks start at 6 frames (D-022) | A2 |
| Run-to-run host speed varies ~1.55×, so a plan can fit one run and overrun the next | Medium | High | Size chunks from the slowest observed run; never plan closer than ~70 % of the job timeout; `render_frames.py` writes per-frame stats so a slow chunk is visible early | A2 |
| Artifact quota (500 MB account-wide) exceeded | High | High | Batch renders, 1-day retention, compressed artifacts, immediate assembly, release assets for outputs | A2 |
| Free assets look stylized / game-grade | High | High | Restyle pass (materials, scatter, rig); prioritize hero frames; hide weakness in light and framing | A1 + A2 |
| Monster build is too large for budget | Medium | High | Build original scripted mesh at moderate detail; silhouette-first staging; loose detail limited to close shots | A2 |
| Actions not enabled / download blockers | Medium | Medium | Smoke test first; document blockers; owner unblocks | A2 / owner |
| Session-limit breaks continuity | Medium | Medium | State file updated during and at end of each session; small commits; handoff notes | Both |
| IP / trademark concerns (G-Wagon, "Mercedes-Benz") | Low–Medium | Medium | Fan-style non-commercial framing, no endorsement claim, no logo in marketing; see D-013 | A1 |

---

## 13. Session log

| Session | Agent | Date (UTC) | Done | Failed / blocked | Handoff |
|---|---|---|---|---|---|
| 1 | A1 | 2026-12-29, ~11:09–13:00 UTC | Environment inspection; public GitHub repo created; all foundation docs (bible, storyboard, shot list, tech spec, protocol, quality standards, asset manifest, decisions, README, charters); directory structure + `.gitkeep` + `.gitignore`; asset research; 15-commit chain on `main`; remote verified against local (42 files identical) | Blender not installed on the Agent 1 VM (documented, not needed for M0); Sketchfab downloads need login (documented, T-011); GitHub Actions not yet run (T-001) | **Agent 2: start Mission 1 (T-001..T-004)** using the launch text in section 9 |
| 2 | A2 | 2026-12-29, ~14:35–17:00 UTC | Branch `agent2/bootstrap` from `main`; repo and docs read; Blender 4.2.23 verified (also installed locally on the agent VM by extracting the Ubuntu libraries without root); Technical Smoke workflow built and run **3 times** (2 successes, 1 publish failure that was fixed); headless Cycles CPU smoke test with a real PNG; benchmark matrix at 7 size/sample settings; runner facts measured (AMD EPYC 9V74, 4 cores, 15.61 GiB, 92.2 GB disk, Ubuntu 26.04.1); world helper + `MASTER_BLACKPINE_CORRIDOR` build with self-test and SHOT_LIST check; render architecture and calibration docs; asset research with 4 real downloads, 3 Blender import inspections and checksums | Sketchfab/BlendSwap/Polyy.AI downloads need a login (G-Wagon still unresolved); Poly Haven `.blend` models ship without textures; the Grab3D `.blend` is a Blender 5.0 file; repository Actions settings, artifact quota and concurrency limit cannot be read (HTTP 401) | PR #1 opened (https://github.com/tripglobepk-sketch/THE-LAST-MILE/pull/1) and its `pull_request` check passed. **Agent 1: review PR #1, decide D-024/D-025/D-026; Agent 2 next: fetch script, S12 blockout build, render_frames.py** |
| 3 | A1 | 2026-12-29, ~17:00–18:45 UTC | Reviewed PR #1 (APPROVED WITH NOTES) and merged it (`380a6e0`); accepted D-016/D-025/D-026; found and imported the real CC-BY G-Class model (Gelandewagen v57, archive.org), aligned, scaled (PASS), restyled, wheel split, emissive lamps, studio previews viewed; built the corridor look-dev kit and the S02 look-dev scene with the real car; rendered and viewed 640×360 stills (r5 rejected for bloom blob, r6 accepted) and a 1920×1080/32 spp still; built COLOSSUS design sheet v1.0 + blockout (PASS) and viewed studio previews; wrote decisions D-027..D-031, `GWAGON_REAL_MODEL.md`, `COLOSSUS_DESIGN_SHEET.md`, `LOOKDEV_S02.md`, `CREDITS.md` draft; corrected vehicle dimensions in bible + quality standards; opened PR #3 (merged as `54aacf5`) | `/tmp` Blender on the Agent 1 VM was lost once on a runner restart mid-render (re-run); first HD render attempt cut at sample 17/32 by the restart; no GitHub credentials in the VM, so all publication went through the GitHub app | **Agent 2:** read PR #3 notes; T-013, T-015, T-012, T-016; review `gwagon_real.py`; T-007 sculpt/rig after QG-A. **Agent 1:** animatic timing sheet; S08 look-dev. **Owner:** confirm G-Wagon licence (D-029) |
| 6 | A2 | 2026-12-29, ~20:00–22:00 UTC | Started the S12 look-dev pass (`blender/shots/S12_TITLE_CARD/lookdev.py`): wet asphalt + concrete + rock maps from Poly Haven, boulder_01 rockfall (58 instances), rock face around the portal, pre-dawn sky/fog/rain, warm low sun, AgX + bloom. Eight 640×360 iterations viewed; the 1920×1080 / 24 spp still viewed (`build/shots/previews/S12_lookdev_1080.png`). Extended `fetch_free_assets.sh` with `ph-tex` entries (asphalt, concrete, rock) and tested them. Wrote `docs/cinematography/LOOKDEV_S12.md` (runs, measured cost, what still looks CG) and D-036. T-017 = Done (look-dev only) | The still is **not photoreal yet**: concrete frame is clean slabs, sky is a plain gradient, no trees (kit conifers read as stacked cones), no motion, no title/fade. The full film does not exist: 11 shots unbuilt, hero assets open, no animatic, no sound | **Agent 2 next:** fade/title and animated pass only after Agent 1 accepts the look; replace concrete and rock face, add Poly Haven firs, real sky; dispatch `build-shots.yml` render-test; T-016 on a runner. **Agent 1:** review the S12 look-dev still and say what S12 needs |
| 5 | A2 | 2026-12-29, ~19:40–20:10 UTC | Agent 1 reviewed the rebased head `889e9c1` as **APPROVED WITH NOTES** and merged PR #2 as `7700b32`. Wrote `docs/production/AGENT2_SESSION4_HANDOFF.md` (the rebase/renumber answer, the run evidence and the open items) and recorded the merge here. No production code changed in this session | The `render-test` job has still never run; T-016 has no 1080p runner number; the S12 blockout is not look-dev | **Agent 2 next:** dispatch `build-shots.yml` with `render_test` when an authenticated session is available, then measure S12 at 1080p (T-016). **Agent 1:** S02 look-dev acceptance, then the S12 title and fade |
| 4 | A2 | 2026-12-29, ~16:30–21:00 UTC | Rebased `agent2/bootstrap` on `main` after PR #3 and renumbered the three new decisions to D-032..D-034 (Agent 1 asked in the PR #2 note). S12_TITLE_CARD blockout builds headless (805,612 bytes, 41 objects) with `world_helper`; `validate_blend.py` (24 checks) and `shot.json` added; `render_frames.py` (resume, per-frame stats) and `check_frames.py` (PNG header, luminance, allowed-black ranges) added; 12/12 frames in two chunks at 320×180/8 spp, 3.10–3.14 s/frame, H.264 clip verified; `build-shots.yml` builds and validates on every push; `fetch_free_assets.sh` + `validate-assets.yml` fetch the Poly Haven models **with their texture maps** | The `render-test` job still needs an authenticated `workflow_dispatch`, which the agent does not have; the S12 render numbers are agent-VM numbers; the blockout is flat and hazy, not look-dev | **Agent 1:** review PR #2 (rebased). **Agent 2 next:** dispatch the test render, measure S12 at 1080p on a runner for T-016, T-006 deformation test, T-007 sculpt/rig after QG-A |

---

*End of PRODUCTION_STATE.md. Every agent: update this file before you end a session.*
