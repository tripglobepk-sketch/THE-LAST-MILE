# THE LAST MILE — PRODUCTION STATE

> Single source of truth for project status. Both agents update this file every session.
> Do not delete history: append corrections, update status cells, add log lines.

| Field | Value |
|---|---|
| Last updated | 2026-12-29 (session 1, Agent 1, Mission 0) |
| Current phase | **P0 — Foundation (COMPLETE, pending Agent 2 review)** |
| Next phase | P1 — Technical bootstrap (Agent 2) |
| Repository | https://github.com/tripglobepk-sketch/THE-LAST-MILE (public, canonical) |
| Branch of record | `main` |
| Film version | none yet (no shot built, no frame rendered) |
| Active agents | Agent 1 (Creative Director, 3D Production Lead), Agent 2 (Technical Director, VFX/Rendering Engineer — not started) |

---

## 1. Phase plan and milestones

| Phase | Milestone | Goal | Exit criteria | Status |
|---|---|---|---|---|
| P0 | M0 Foundation | Studio, repo, docs, structure | Repo created, all foundation docs committed, structure in place, Agent 2 handoff written | **DONE** |
| P1 | M1 Technical bootstrap | Agent 2 confirms the pipeline works | Environment bootstrap script; Actions smoke run; one shot `.blend` builds and validates; one 1080p test frame rendered and timed | Not started |
| P1 | M2 Asset acquisition | All required assets sourced, licensed and validated | Every asset in `ASSET_MANIFEST.md` is `DOWNLOADED` + validated, or `BUILT` (in-house); no `RESEARCH` left for hero assets | Not started |
| P2 | M3 Animatic | All 12 shots blocked with cameras, timing and motion at low quality | Animatic 84 s at 960×540 (Eevee or low-sample Cycles) reviewed; QG-A passed by both agents; durations locked | Not started |
| P2 | M4 Hero assets | G-Wagon, COLOSSUS, Wanderer built, rigged, shaded | QG-B passed for `VEH_GWAGON_01`, `CHAR_COLOSSUS_01`, `CHAR_WANDERER_01` | Not started |
| P3 | M5 Look development | Lighting, materials, atmosphere proven on S02 + S08 | Test frames pass `QUALITY_STANDARDS.md` visuals (QG-C) for two hero shots | Not started |
| P3 | M6 Shot production | All 12 shots built, simulated, baked and approved | Every shot QG-C passed; `render_plan.json` complete | Not started |
| P4 | M7 Final render | All 2016 frames rendered at 1920×1080 | `render_manifest.json` complete; no missing or failed frames | Not started |
| P4 | M8 Assembly and release | Final film assembled, sound mixed, inspected, released | QG-D passed by both agents; `THE_LAST_MILE_v1.0.mp4` on a GitHub Release | Not started |

---

## 2. Completed milestones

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
| T-001 | Verify GitHub Actions on the repo (smoke run) | A2 | P1 | Backlog | repo access | Actions enabled; a workflow run completes on `ubuntu-latest` | 2026-12-29 |
| T-002 | Write environment bootstrap script (Blender 4.2.23 portable, FFmpeg check) and time it | A2 | P1 | Backlog | — | Script is idempotent, retries download, passes on a runner and on a local Linux box | 2026-12-29 |
| T-003 | Confirm Actions runner specs and CPU render speed (TQ-01, TQ-04) | A2 | P1 | Backlog | T-001, T-002 | Measured minutes/frame for a representative tier A/B/C frame at 1080p recorded in `PRODUCTION_STATE.md` | 2026-12-29 |
| T-004 | Build the shared world helper (road spline station → world transform) and `MASTER_BLACKPINE_CORRIDOR` layout | A2 | P1 | Backlog | — | A1 can place any shot at any station; road stations 0–1200 defined | 2026-12-29 |
| T-005 | Import and evaluate G-Wagon candidates; recommend one for restyle/rig | A1 + A2 | P1 | Backlog | license rows filled (done for candidates) | Chosen model imported in Blender, scale checked (4.87 × 1.98 × 1.97 m), report in `docs/asset_research/` | 2026-12-29 |
| T-006 | Import and evaluate zombie candidates; recommend one | A1 + A2 | P1 | Backlog | — | One candidate passes a 1.75 m scale and close-up material test | 2026-12-29 |
| T-007 | COLOSSUS design sheet and build plan (base mesh, rig, materials) | A1 (design) + A2 (build) | P1 | Backlog | M3 animatic | Design approved by A1; build script produces a rigged creature with a deformation test render | 2026-12-29 |
| T-008 | Resolve open decisions D-016..D-018 (see `DECISIONS.md`) | A1 + A2 | P2 | Backlog | — | Decisions recorded with status Accepted | 2026-12-29 |
| T-009 | Write workflows: `validate-assets.yml`, `build-shots.yml`, `render-film.yml`, `qa-frames.yml` | A2 | P2 | Backlog | T-001..T-003 | Workflows follow `TECHNICAL_SPECIFICATION.md` §7.3 and §10; fail on quality gate failure | 2026-12-29 |

No task is `Active` yet (Agent 2 has not started; Agent 1 waits on Agent 2's pipeline for
the next creative deliverable).

---

## 4. Blocked tasks

| ID | Task | Blocked by | Exact blocker / question |
|---|---|---|---|
| T-010 | Animatic (M3) | T-002, T-004 | Needs a working Blender environment and the world helper. Agent 1 can prepare board-to-camera timing data in the meantime |
| T-011 | Asset downloads into `assets/` | T-001, T-002 | Downloads from Sketchfab and some other sites need a logged-in browser session; the Agent 1 VM has no browser login and no push credential. Agent 2 (or the human owner) must download the chosen files, or provide fetch URLs that work without login |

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
| G-Wagon | 1 | 0 | 0 | 0 | 4 candidates researched (CC-BY) + rig row. See `ASSET_MANIFEST.md` |
| Monster | 1 | 0 | 0 | 0 | No verified free asset. Plan: built in-house |
| Zombie | 1 | 0 | 0 | 0 | 5 candidates researched (CC0 / CC-BY) |
| Forest and trees | 1 set | 0 | 0 | 0 | Poly Haven CC0 is the lead source; exact model IDs to confirm |
| Rocks | 1 set | 0 | 0 | 0 | Poly Haven CC0 lead |
| Highway | 1.3 km | 0 | 0 | 0 | Built in-house with Poly Haven asphalt |
| Textures | ~15 sets | 0 | 0 | 0 | 4 Poly Haven sets verified to exist (used by the team's prior project) |
| Decals | ~8 | 0 | 0 | 0 | ambientCG CC0 lead / in-house |
| HDRIs | 2 (night forest, pre-dawn) | 0 | 0 | 0 | Poly Haven CC0; exact IDs to confirm |
| Audio | ~20 files | 0 | 0 | 0 | Freesound CC0 lead |

### 6.2 Pending asset requirements (priority order)

1. G-Wagon hero model (license cleared, downloaded, imported, scaled, restyle plan).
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

Current status: **Agent 1 active (session 1 complete). Agent 2 not started.**

---

## 8. Latest commits (`main`, as of end of session 1)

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

42 tracked files; 29 `.gitkeep` placeholders; no binaries, renders or secrets committed.

---

## 9. Next actions

### For Agent 2 (first session, in order)

1. Read `agents/agent_2_technical.md`, `TECHNICAL_SPECIFICATION.md`, `AGENT_PROTOCOL.md`,
   this file.
2. Replace the placeholder in `agents/agent_2_technical.md` with your actual start status
   (PR to `main`).
3. Run the Actions smoke test (T-001) and the bootstrap script (T-002). Record the result
   in section 11 of this file.
4. Confirm the runner specs and run a timed 1080p Cycles test frame (T-003). Put the
   measured minutes per frame into `TECHNICAL_SPECIFICATION.md` §1.2 and §7.1.
5. Answer TQ-01..TQ-05 in `TECHNICAL_SPECIFICATION.md` §13 and update the "TO VERIFY"
   tags you have tested.
6. Build the world helper (T-004), then report the first real blocker or success.
7. Open a PR; request Agent 1 review on anything that changes shot specs or the look.

### For Agent 1 (next session)

1. Read `PRODUCTION_STATE.md` and Agent 2's first PR.
2. Resolve D-016..D-018 and any `[REQUEST]` items from Agent 2.
3. Prepare the animatic timing sheet from `SHOT_LIST.md` once T-002 and T-004 are done.
4. After Agent 2's asset-import test, choose the G-Wagon and zombie candidates (T-005,
   T-006) and start the COLOSSUS design sheet (T-007).

### For the human owner

1. Start Agent 2 by giving it the URL of this repository and the text in "Launching Agent
   2" (below).
2. If downloads are blocked: download the chosen assets in a browser and place them in the
   repository via a PR, or give Agent 2 a machine with browser access.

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
| Q-01 | Do the Sketchfab CC-BY vehicle/zombie models download without login (or does the owner need to fetch them)? | A2 | Use free sources that need no login; if none, build in-house |
| Q-02 | Is the team's prior Blender 4.2.23 download still available and fast? | A2 | Use any Blender 4.2 LTS portable build |
| Q-03 | Should the title card (S12) include a studio card before it? | A1 | No (keep 84.0 s) |
| Q-04 | Final monster name: COLOSSUS or "The Pursuer"? | A1 | COLOSSUS (working name stays) |

---

## 11. Render runs

| Version | Tag/run | Date | Shots | Samples | Result | Wall time | Notes |
|---|---|---|---|---|---|---|---|
| — | — | — | — | — | No render run yet | — | — |

---

## 12. Risks and mitigations

| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|
| Render cost too high at 1080p Cycles CPU (16 frames > 75 min) | High | High | Measure early (T-003); reduce samples or per-frame cost; smaller chunks; 1-day artifact retention | A2 |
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

---

*End of PRODUCTION_STATE.md. Every agent: update this file before you end a session.*
