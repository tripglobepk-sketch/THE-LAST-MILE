# THE LAST MILE — DECISION LOG

> Append-only. Never delete or rewrite an entry. To change a decision, add a new entry that
> supersedes it and mark the old one `Superseded by D-###`.
> Status values: `Accepted`, `Proposed`, `Superseded by D-###`, `Rejected`.
> Both agents may append. Entries that change shared rules or interfaces need both agents'
> agreement (see `AGENT_PROTOCOL.md` §3.3).

| ID | Date (UTC) | Owner | Decision | Reason | Status |
|---|---|---|---|---|---|
| D-001 | 2026-12-29 | A1 | The canonical repository is `https://github.com/tripglobepk-sketch/THE-LAST-MILE`, **public**. | The team's GitHub app can create it; public repositories get free, unlimited standard GitHub Actions runners (4 vCPU / 16 GB), which is the only realistic zero-budget render path. Private repositories get half the runner size and billable minutes. | Accepted |
| D-002 | 2026-12-29 | A1 | Scripts and docs are the source of truth. `.blend` files are build outputs: not committed to git; delivered through workflow artifacts and Releases. | Avoids binary bloat and merge conflicts; the team's prior project rebuilt its `.blend` from scripts in about 20 s and never stored it in git. | Accepted |
| D-003 | 2026-12-29 | A1 | Pin Blender **4.2 LTS (4.2.23 portable Linux x64)** from `download.blender.org`. | It is the version used successfully by the team's prior film project on GitHub runners; LTS is stable and has the needed Cycles/AgX features. | Accepted |
| D-004 | 2026-12-29 | A1 | Film format: **1920×1080, 24 fps, 16:9, Cycles, AgX**. Eevee is allowed for previews and animatic only, never in the final master. | Brief requirement; 24 fps is the cinematic standard; Cycles gives the photoreal target. | Accepted |
| D-005 | 2026-12-29 | A1 | Planned runtime **84.0 s / 2016 frames / 12 shots** (S01 8 s, S02 5 s, S03 7 s, S04 8 s, S05 6 s, S06 7 s, S07 6 s, S08 5 s, S09 8 s, S10 9 s, S11 10 s, S12 5 s). | Gives each story beat room without exceeding a realistic zero-budget render load. Exact duration locks after the animatic (QG-A). | Accepted |
| D-006 | 2026-12-29 | A1 | The driver is **not shown**. Dark tinted glass. A silhouette is allowed only if requested later and done well. | Human face/performance is the most expensive and least convincing element at this budget; darkness and the car carry the story better. | Accepted |
| D-007 | 2026-12-29 | A1 | The monster is an **original creature**, working name **THE COLOSSUS**; there is **one zombie** only (the Wanderer); no other characters. | Brief gives one monster and one zombie; original design avoids IP problems and licensing cost. | Accepted |
| D-008 | 2026-12-29 | A1 | Asset license policy: **CC0 preferred; CC-BY 4.0 allowed with credit; project-owned in-house work allowed; no paid, NC or ND assets; no pirated/ripped models.** | Zero budget and clean publication. | Accepted |
| D-009 | 2026-12-29 | A1 | The film is set on the fictional **BLACKPINE CORRIDOR** (in-world "ROUTE 9"): one continuous 1.3 km road spline at night into pre-dawn; all 12 shots share this world and its road-station coordinates. | One world keeps continuity simple and lets every shot be built independently against the same layout helper. | Accepted |
| D-010 | 2026-12-29 | A1 | Mission 0 adds **no workflow files**. `.github/workflows/` contains only `.gitkeep`. Agent 2 writes all workflows in Mission 1. | The foundation session must not hard-code CI before the Technical Director verifies runner facts and measures render cost. | Accepted |
| D-011 | 2026-12-29 | A1 | Units: metric, 1 BU = 1 m, Z up, vehicles/road face +Y at rest. Shot scenes keep **global film frame numbers** (for example S02 = frames 193–312). | Keeps rendering, naming and assembly simple; each shot stays independent. | Accepted |
| D-012 | 2026-12-29 | A1 | Rendering architecture: **one shot `.blend` per job, chunks of contiguous frames inside one shot**, starting at 16 frames per chunk (tier A) / 24 (tier B), resized after timing measurements; frame artifacts kept 1 day. | Fits the 6-hour job limit and the GitHub Free 500 MB artifact quota; a failed chunk is cheap to re-run. | Accepted |
| D-013 | 2026-12-29 | A1 | The G-Wagon is treated as a real-world vehicle in the story (fan-style, non-commercial project). No endorsement by Mercedes-Benz is claimed. Credits name the model author (CC-BY). Avoid using the Mercedes-Benz logo or brand name as marketing for the film. | Honest trademark handling for a zero-budget fan-style production. The brief names the vehicle explicitly. | Accepted |
| D-014 | 2026-12-29 | A1 | Collaboration follows `AGENT_PROTOCOL.md`: separate `agent1/*` and `agent2/*` branches, PR review by the other agent, no direct pushes to `main` after the foundation, owners S1–S4, mutual sign-off at QG-A to QG-D. | Two autonomous agents need clear, written rules to avoid conflicts and lost work. | Accepted |
| D-015 | 2026-12-29 | A1 | All frame/image artifacts use `retention-days: 1`. Final film and `.blend` deliverables go to GitHub Releases, not to artifacts or git. | GitHub Free artifact storage is 500 MB per account and shared with other projects; 90-day retention would quickly block renders. | Accepted |
| D-016 | 2026-12-29 | A1 (proposed) | Title handling: S12 is the only on-screen text (title "THE LAST MILE"), no separate studio card; total stays 84.0 s. | Keeps the ending clean and the runtime fixed. | Proposed — A2 to confirm |
| D-017 | 2026-12-29 | A1 (proposed) | G-Wagon base model choice: prefer the Sketchfab CC-BY "AMG Brabus" model (details and interior), fall back to the rigged "Mercedes G-Wagon" or in-house build. Final choice after a Blender test import by Agent 2 (T-005). | Quality must be judged on the imported mesh, not on the listing. | Proposed — A2 to test |
| D-018 | 2026-12-29 | A1 (proposed) | Zombie base asset: prefer a CC0 candidate (Grab3D "Stylized Zombie" or Quaternius) and restyle to photoreal; keep a CC-BY alternative (Vinish.Dev walker) as backup. Final choice after close-up material test (T-006). | One close-up test beats five speculative downloads. | Proposed — A2 to test |
| D-019 | 2026-12-29 | A1 | Slow motion is used **once**, in S08 (0.5× time remap for 0–4.4 s, then 1.0×). S10's jump plays in real time. | Restraint: slow motion is strongest when it is rare. | Accepted |
| D-020 | 2026-12-29 | A1 | Local workspace limit: Agent 1's VM has no Blender and no git push credential. Publishing goes through the GitHub app. Assets needing a login download are downloaded by Agent 2 or the owner. | Documented capability limit; keeps the pipeline honest. | Accepted |

---

## How to add an entry

1. Take the next free `D-###`.
2. Fill: ID, date (UTC), owner, decision (one or two sentences, active voice), reason,
   status.
3. If it supersedes an old entry, mark the old one `Superseded by D-###` in place and add
   the new entry below.
4. Commit with `docs(decisions): D-### <short summary>`.
