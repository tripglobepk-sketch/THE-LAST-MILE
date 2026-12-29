# THE LAST MILE — AGENT COLLABORATION PROTOCOL

| Field | Value |
|---|---|
| Version | 1.0 (Foundation, Mission 0) |
| Applies to | Agent 1 (Creative Director / 3D Production Lead) and Agent 2 (Technical Director / VFX and Rendering Engineer) |
| Authority | Both agents are departments of one production studio: THE LAST MILE PRODUCTION STUDIO |
| Change control | Changes to this file need a pull request approved by both agents |

---

## 1. Studio model

THE LAST MILE is one studio with two departments:

| Department | Agent | Accountable for |
|---|---|---|
| Creative | Agent 1 | Story, boards, shot design, look, asset direction, final creative sign-off |
| Technical | Agent 2 | Pipeline, rigs, simulation, rendering, automation, final technical sign-off |

Rules of the studio:

1. **One film, two owners.** Neither agent "reports to" the other. Each is the final
   authority in its own department and must respect the other's decisions in theirs.
2. **No silent changes.** Every change to shared files, interfaces or plans is visible in a
   commit, a pull request or `PRODUCTION_STATE.md`.
3. **Default to the written spec.** If Agent 1 and Agent 2 disagree and no decision exists,
   the current text of `PROJECT_BIBLE.md`, `SHOT_LIST.md` or `TECHNICAL_SPECIFICATION.md`
   wins until a decision entry (D-###) resolves it.
4. **Escalation.** If a disagreement is still open after one exchange, write both positions
   in `DECISIONS.md` with status `Proposed — human owner to decide` and continue on the
   part that is not blocked. The human project owner has the final word.
5. **Evidence over opinion.** Quality claims need evidence: a test render, a measured
   number, a validator log or a contact sheet. "It should work" is not evidence.

---

## 2. Roles and file ownership

### 2.1 File ownership matrix

| Path | Owner | The other agent may |
|---|---|---|
| `PROJECT_BIBLE.md`, `STORYBOARD.md`, `SHOT_LIST.md`, `QUALITY_STANDARDS.md` | Agent 1 | Comment, open a `[REQUEST]` PR or issue |
| `ASSET_MANIFEST.md` | Agent 1 (register) | Update only the technical columns (`Download status`, `Format`, `Texture/Rig/Animation status`, `Blender compatibility`) for assets it has processed; never change license or source URL |
| `agents/agent_1_creative.md` | Agent 1 | Read |
| `agents/agent_2_technical.md` | Agent 2 | Read |
| `AGENT_PROTOCOL.md`, `DECISIONS.md` | Shared (both append; edits need both) | Append entries, propose changes by PR |
| `PRODUCTION_STATE.md` | Shared | Update the sections you own (`Agent responsibilities`, `Active tasks` for your tasks, `Latest commits`, `Session log`, `Next actions`); never delete the other agent's entries |
| `TECHNICAL_SPECIFICATION.md`, `scripts/`, `blender/`, `tests/`, `.github/workflows/` | Agent 2 | Read, comment, request changes by PR |
| `agents/` (new files) | The agent who creates the file, by PR to the other | — |
| `docs/architecture/`, `docs/production/` | Agent 2 | Read |
| `docs/cinematography/` | Agent 1 | Read |
| `docs/asset_research/` | Agent 1 (research); Agent 2 (import notes) | Add import notes as new files |
| `assets/<category>/` (binary assets) | Not committed (see Technical Spec §2.1); fetch scripts under `scripts/asset_validation/` are Agent 2 | — |
| `renders/`, `cache/`, `build/` | Not committed. Final outputs go to Releases | — |

### 2.2 Cross-department edits

If you need a change in a file you do not own: do **not** edit it. Open an issue or a PR
with a title starting `[REQUEST] <file>: <what and why>`. The owner accepts, edits, or
rejects with a reason within their next work session. Small typo fixes in the other
agent's docs are allowed as a one-line commit with `docs(typo)` and a note in the PR.

---

## 3. Branches, commits and pull requests

### 3.1 Branches

| Branch | Use |
|---|---|
| `main` | Always releasable. Foundation commit only; after that, merged by pull request only |
| `agent1/<topic>` | Agent 1 work (e.g. `agent1/storyboard-v2`, `agent1/asset-manifest-research`) |
| `agent2/<topic>` | Agent 2 work (e.g. `agent2/bootstrap-script`, `agent2/shot-build-s08`) |
| `shared/<topic>` | Joint changes to `DECISIONS.md`, `PRODUCTION_STATE.md`, `AGENT_PROTOCOL.md` |
| `render-v<ver>` | Tags for render runs (not long-lived branches) |

- Never commit directly to `main` after this foundation session.
- Never force-push a shared branch. Never rewrite history that the other agent may have
  based work on.
- Every branch is short-lived (one task or one small group of tasks) and is merged or
  closed within a few working sessions.

### 3.2 Commit messages

Format: `type(scope): short imperative summary` (≤ 72 characters), optional body.

| Type | Use |
|---|---|
| `docs` | Documentation, boards, specs, state |
| `feat` | New pipeline feature, script, scene builder |
| `fix` | Bug fix |
| `asset` | Asset fetch scripts, manifest entries, license records |
| `render` | Render settings, chunking, assembly |
| `qa` | Validation scripts, quality gates, test results |
| `ci` | GitHub Actions workflows |
| `chore` | Repo housekeeping |
| `revert` | Revert a commit |

Scopes: `bible`, `board`, `shots`, `tech`, `protocol`, `state`, `manifest`, `quality`,
`decisions`, `s08`, `s10`, `vehicle`, `monster`, `zombie`, `env`, `render`, `ci`, `assets`.

Rules: one logical change per commit; no generated renders or binaries in git; no secrets;
commit early and often during a session so the other agent sees progress.

### 3.3 Pull requests

1. One PR per task or coherent change. Title: `[A1] <summary>` or `[A2] <summary>` or
   `[SHARED] <summary>`.
2. PR body must contain: **What changed**, **Why**, **Shot(s) affected**, **How it was
   checked** (command + result), **Risks / open questions**, **Checklist** below.
3. **Review rule:** the other agent reviews every PR that touches their department's
   interests. A reviewer must leave an explicit verdict: `APPROVED`, `APPROVED WITH NOTES`
   or `CHANGES REQUESTED` (with a reason). The author does not approve their own PR.
4. **Merge rule:** PRs in your own department that touch no other department's files may be
   merged by the author after a passing check **if the other agent has not reviewed within
   its next session**. Mark such PRs `[SELF-MERGED — pending review]`. PRs that change
   shared files, interfaces, shot specs, licenses or final outputs require the other
   agent's approval before merge.
5. Quality PRs (anything claiming a shot is "done") need the approval of the other agent as
   a quality gate (section 6).

PR checklist (copy into the PR body):

```
- [ ] Only files I own (or a [REQUEST] was accepted) are changed
- [ ] PRODUCTION_STATE.md updated (tasks, next actions, session log)
- [ ] DECISIONS.md updated if a decision was made
- [ ] No secrets, no credentials, no large binaries, no renders committed
- [ ] Local check run and result pasted (command + pass/fail)
- [ ] Other agent notified of anything that affects their department
```

### 3.4 Issues and task assignments

- Task IDs: `T-###` (numbers never reused). Task table lives in `PRODUCTION_STATE.md`.
- Each task record: ID, title, owner (A1/A2), status (`Backlog`, `Active`, `Blocked`,
  `Review`, `Done`), priority (P1–P3), dependencies (`depends on T-###`), acceptance
  criteria, last update.
- New work is a task before it is a commit, unless it is a trivial fix (< 30 min).
- GitHub Issues may be used as a discussion layer; the `PRODUCTION_STATE.md` task table
  remains the single source of truth.

---

## 4. Shared production state

`PRODUCTION_STATE.md` is the studio's memory. The five-hour session limit must never break
continuity, so:

1. **At the start of every session:** read `PRODUCTION_STATE.md`, `DECISIONS.md` and the
   `Latest commits` list. Check open PRs and `[REQUEST]` items.
2. **Before ending every session (and at least every 60 min during long sessions):**
   update `PRODUCTION_STATE.md` — tasks, blockers, next actions, latest commits, session
   log with UTC time.
3. **Before the hard session limit:** commit and push your branch, update state, and leave
   a `HANDOFF` note in the session log with exactly what the next agent should do first.
4. Never rewrite or delete another agent's historical entries. Append corrections.

---

## 5. Dependency tracking

- Dependencies are written in the task table, not in chat: `dep T-004` means the task
  cannot finish before T-004 is `Done`.
- Known cross-department dependencies:
  - Agent 2 cannot build a shot until its `SHOT_LIST.md` entry is marked `LOCKED` by
    Agent 1 (durations, camera, critical events).
  - Agent 1 cannot approve the look of a shot until Agent 2 has produced the shot build
    and a test render (`renders/previews/` artifact or contact sheet).
  - Asset import work (Agent 2) must not start on an asset until its license row in
    `ASSET_MANIFEST.md` is filled (Agent 1) and passes `validate-assets`.
  - Final release needs both sign-offs (section 6).
- A task blocked by a dependency goes to `Blocked` with the blocking task ID and the exact
  question. Blocked tasks are reviewed first in the next session.

---

## 6. Quality gates and mutual approval

Quality is a two-key lock: **creative approval (Agent 1) + technical approval (Agent 2)**.

| Gate | When | Agent 1 checks | Agent 2 checks |
|---|---|---|---|
| QG-A Animatic | After layout/animatic of all shots | Story, timing, camera, composition, continuity | Feasibility, render cost, technical risks |
| QG-B Asset | After each hero asset import/build | Design, scale, materials, license fit | Rig, topology, texture paths, validation pass |
| QG-C Shot | After a shot's test render | `QUALITY_STANDARDS.md` visual criteria | Validators, frame checks, performance, determinism |
| QG-D Film | Before a public release | Full-film inspection and sign-off | Assembly manifest, ffprobe, checksums, release assets |

- A gate is passed only when both agents have left an explicit `SIGN-OFF` comment in the PR
  or in `PRODUCTION_STATE.md` (`QG-x: A1 PASS / A2 PASS, <date>`).
- If one agent fails a gate, the shot goes back to `Active` with a numbered defect list.
  The author fixes, re-runs the check, and requests review again.
- No agent may waive the other agent's gate.

---

## 7. Communication rules

1. **Write it down.** Decisions, specs, task states and handoffs live in the repository.
   Chat messages are not binding.
2. **Be specific.** Use IDs: shot (`S08_IMPACT`), asset (`VEH_GWAGON_01`), task (`T-004`),
   decision (`D-007`), question (`TQ-03`), defect (`S08-D02`).
3. **Ask once, documented.** If information is missing, write the question in
   `PRODUCTION_STATE.md` under "Open questions" and proceed with the default stated in the
   spec. Do not stop production.
4. **Report honestly.** "Not verified" is an acceptable status. Never claim a test passed
   without the command and its output.
5. **Respect the other's time.** Small PRs, clear titles, one topic per message.
6. **No credentials in text.** Never write tokens, keys or passwords in commits, PRs, state
   or chat. Use repository secrets when a secret is truly needed (none are planned).
7. **Language.** Repository documents are written in plain English (ASD-STE100 style
   where practical). Messages to the user follow the user's language.

---

## 8. Session routine (checklist)

Start:
- [ ] Read `PRODUCTION_STATE.md`, `DECISIONS.md`, latest commits, open PRs
- [ ] Claim or create tasks, move them to `Active`
- [ ] Create or switch to your branch from `main`

During:
- [ ] Commit in small steps; push at least every 30 min
- [ ] Record decisions in `DECISIONS.md` when made
- [ ] Post `[REQUEST]` items early, do not edit the other agent's files

End:
- [ ] Update task table, blockers, next actions, open questions
- [ ] Append a session log line (UTC start/end, what was done, what failed, what is next)
- [ ] Open or update the PR (or mark `[SELF-MERGED — pending review]`)
- [ ] Leave a `HANDOFF` note if the other agent works next

---

*End of Agent Protocol v1.0.*
