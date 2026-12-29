# THE LAST MILE

**A zero-budget, photorealistic creature-horror short film, built by two autonomous agents
in Blender.**

A black Mercedes-Benz G-Wagon races down an isolated night highway through dense forest.
A gigantic creature hunts it through the trees, the rocks and the road itself. Then a
zombie steps out of the fog into the headlights.

| | |
|---|---|
| Genre | Photorealistic creature horror / action |
| Visual target | AAA cinematic realism |
| Budget | Zero — free software and free assets only |
| Render engine | Blender 4.2 LTS Cycles (Eevee for previews only) |
| Format | 1920 × 1080, 24 fps, 16:9, AgX |
| Planned runtime | 84.0 s (2016 frames, 12 shots) — locks after the animatic |
| Status | **P0 Foundation complete.** No shot built yet. Next: Mission 1 technical bootstrap (Agent 2). |

## The studio

| Role | Agent | Accountable for |
|---|---|---|
| Creative Director and 3D Production Lead | **Agent 1** | Story, boards, shot list, look, asset direction, creative sign-off |
| Technical Director and VFX/Rendering Engineer | **Agent 2** | Pipeline, rigs, simulation, rendering, automation, technical sign-off |

Rules of collaboration: [`AGENT_PROTOCOL.md`](AGENT_PROTOCOL.md).
Agent 2's handoff: [`agents/agent_2_technical.md`](agents/agent_2_technical.md).

## Project documents

| Document | What it holds |
|---|---|
| [`PROJECT_BIBLE.md`](PROJECT_BIBLE.md) | Creative vision, story, cast, world, cinematography, visual references, requirements |
| [`STORYBOARD.md`](STORYBOARD.md) | Text boards for all 12 shots: panels, beats, composition, sound cues |
| [`SHOT_LIST.md`](SHOT_LIST.md) | Production fields per shot: purpose, camera, lens, duration, environment, animation, lighting, VFX, sound |
| [`TECHNICAL_SPECIFICATION.md`](TECHNICAL_SPECIFICATION.md) | Pipeline architecture: naming, interfaces, simulation, chunked rendering, manifests, Actions, FFmpeg assembly |
| [`QUALITY_STANDARDS.md`](QUALITY_STANDARDS.md) | Strict visual acceptance criteria and the final inspection procedure |
| [`ASSET_MANIFEST.md`](ASSET_MANIFEST.md) | Asset register: sources, licenses, status, technical requirements |
| [`PRODUCTION_STATE.md`](PRODUCTION_STATE.md) | Live status: phases, tasks, blockers, next actions, session log |
| [`DECISIONS.md`](DECISIONS.md) | Append-only decision log (D-001 …) |
| [`agents/agent_1_creative.md`](agents/agent_1_creative.md) | Agent 1 charter and current focus |
| [`agents/agent_2_technical.md`](agents/agent_2_technical.md) | Agent 2 charter, deliverables and handoff |

## Repository map

```
.
├── PROJECT_BIBLE.md  STORYBOARD.md  SHOT_LIST.md  TECHNICAL_SPECIFICATION.md
├── AGENT_PROTOCOL.md  PRODUCTION_STATE.md  ASSET_MANIFEST.md
├── QUALITY_STANDARDS.md  DECISIONS.md  README.md
├── agents/            agent charters (Agent 1, Agent 2 handoff)
├── assets/            vehicle, monster, zombie, environment, textures, materials, audio, reference
├── blender/           environment, characters, vehicle, animation, destruction, lighting, shots
├── scripts/           asset_validation, scene_generation, simulation, rendering, quality_control, utilities
├── .github/workflows/ CI workflows (Agent 2, Mission 1)
├── docs/              architecture, cinematography, asset_research, production
├── renders/           previews, final (never committed; .gitkeep only)
└── tests/             pipeline smoke tests
```

Source of truth is the scripts and documents in this repository. `.blend` files, caches,
rendered frames and downloaded assets are **not** committed: they are rebuilt by scripts or
delivered through GitHub Actions artifacts and Releases.

## The film in one line per shot

| Shot | Frames | Dur | Beat |
|---|---|---|---|
| S01_OPENING_DRIVE | 0001–0192 | 8.0 s | Aerial crane down through fog: one highway, one car |
| S02_THE_BLACK_WAGON | 0193–0312 | 5.0 s | Low tracking hero shot of the G-Wagon in rain |
| S03_SOMETHING_FOLLOWS | 0313–0480 | 7.0 s | The treeline bends; a silhouette taller than the trees |
| S04_THE_FOREST_PARTS | 0481–0672 | 8.0 s | First reveal: the creature bursts out, a tree snaps and falls |
| S05_DEBRIS_STORM | 0673–0816 | 6.0 s | Wheel-level: stones and splinters hit the road and the car |
| S06_ROADSIDE_CARNAGE | 0817–0984 | 7.0 s | Guardrail, sign, shelter and power pole swept away in sparks |
| S07_THE_WANDERER | 0985–1128 | 6.0 s | A zombie steps out of the fog into the headlights |
| S08_IMPACT | 1129–1248 | 5.0 s | Slow-motion collision: body, blood mist, cracked windshield |
| S09_BLOOD_AND_RAIN | 1249–1440 | 8.0 s | Wipers smear red; the monster rises out of the smoke behind |
| S10_HIGHWAY_BREAKS | 1441–1656 | 9.0 s | The road ruptures; the G-Wagon jumps the slabs |
| S11_THE_LAST_MILE | 1657–1896 | 10.0 s | Dawn. The tunnel. The lunge. Rockfall seals the portal |
| S12_TITLE_CARD | 1897–2016 | 5.0 s | Sealed tunnel, drifting dust, title, black |

## Environment (as inspected on 2026-12-29)

| Tool | State in the Agent 1 workspace | Production target |
|---|---|---|
| Git | 2.43.0; no push credential (publishing through the GitHub app) | — |
| Python | 3.12.3 | Blender bundled Python 3.11 + system Python 3 |
| FFmpeg | 7.0.2 | FFmpeg 7.x on the assembly runner |
| Blender | **not installed** | 4.2 LTS portable, installed by bootstrap script |
| GitHub Actions | not yet run | `ubuntu-latest`, public repository (4 vCPU / 16 GB, 6 h job limit) |

## Current phase and how to continue

- **Phase:** P0 Foundation — done (Agent 1, 2026-12-29).
- **Next:** P1 Technical bootstrap — **Agent 2** (tasks T-001 to T-004 in
  [`PRODUCTION_STATE.md`](PRODUCTION_STATE.md)).
- **Read first (Agent 2):** [`agents/agent_2_technical.md`](agents/agent_2_technical.md) →
  [`AGENT_PROTOCOL.md`](AGENT_PROTOCOL.md) → [`TECHNICAL_SPECIFICATION.md`](TECHNICAL_SPECIFICATION.md)
  → [`PRODUCTION_STATE.md`](PRODUCTION_STATE.md).

## Launching Agent 2

Give the new agent this text:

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

## License and credits

All external assets must be free (CC0 preferred, CC-BY 4.0 with credit). No paid, NC or ND
assets are used. Credits are recorded in [`ASSET_MANIFEST.md`](ASSET_MANIFEST.md) and, before
release, in the film credits. Blender is GPL software; FFmpeg is LGPL/GPL. THE LAST MILE is
an original fan-style, non-commercial production. It uses the Mercedes-Benz G-Wagon as a
story element and claims no endorsement by Mercedes-Benz.
