# THE LAST MILE — GITHUB ACTIONS ACCESS STATUS (Mission 1)

| Field | Value |
|---|---|
| Owner | Agent 2 — Technical Director |
| Date | 2026-12-29 |
| Repository | `tripglobepk-sketch/THE-LAST-MILE` |
| Verdict | **Actions is enabled and works.** One setting still needs owner access to inspect |

---

## 1. What was checked, and how

| # | Question | Answer | Evidence |
|---|---|---|---|
| 1 | Is Actions enabled for this repository? | **Yes** | Two workflows started and ran on push: run `52548462922` (success) and run `52551198842` (success) |
| 2 | Default branch | **`main`** | `GET /repos/...` returns `"default_branch": "main"` |
| 3 | Is the repository public? | **Yes** | `"private": false`, `"visibility": "public"` |
| 4 | Are pull-request workflows permitted? | **Yes, with no approval click** | PR #1 triggered run `52557293262` (`pull_request` event) immediately, and it **succeeded** |
| 5 | Any Actions restrictions or approval requirements? | **None observed** | Jobs started without a manual approval step |
| 6 | Workflow token permissions | **Read for the smoke job, write for one publish job** | The `publish-metrics` job pushed a commit to `agent2/metrics` successfully, so its `GITHUB_TOKEN` has `contents: write` on this repository |
| 7 | Repository "Actions permissions" / allowed actions | **Cannot inspect** | `GET /repos/.../actions/permissions` returns **HTTP 401 "Requires authentication"**; the agent has no admin token |
| 8 | Artifact quota and retention defaults | **Cannot inspect** | The billing/storage API also needs authentication |
| 9 | Concurrent job limit for the account | **Not measured** | Would need several parallel jobs to observe |
| 10 | Whether Actions was ever disabled and later enabled | **Unknown** | 401 as in #7 |

## 2. What the runs prove

| Run | Trigger | Result | Wall time |
|---|---|---|---|
| [52548462922](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52548462922) | push to `agent2/bootstrap` | **success** — all 11 smoke steps, Blender 4.2.23 installed, Cycles CPU render, benchmarks, artifacts uploaded | about 2 min 10 s |
| [52550008928](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52550008928) | push | smoke job **success**, publish job **failure** (non-fast-forward push; fixed in commit `b5dc07c`) | about 2 min |
| [52551198842](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52551198842) | push | **success** — runner facts JSON written and metrics published to `agent2/metrics` | about 2 min |
| [52556979359](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52556979359) | push (docs commits) | **success** | about 2 min |
| [52557293262](https://github.com/tripglobepk-sketch/THE-LAST-MILE/actions/runs/52557293262) | **pull_request** (PR #1) | **success** — proves PR workflows run without a manual approval | about 2 min |

The failure in run `52550008928` is kept in this record on purpose: it is the
evidence that the metrics publisher did **not** work on its first attempt, and it
was fixed at the cause (the job now builds on the metrics branch tip instead of
pushing a divergent commit).

## 3. Permissions actually used

| Workflow | Scope | Permission | Why |
|---|---|---|---|
| `technical-smoke.yml` (`smoke` job) | whole workflow default | `contents: read` | Checkout and run only |
| `technical-smoke.yml` (`publish-metrics` job) | job level | `contents: write` | Commit the measured JSON to the `agent2/metrics` branch, because artifacts cannot be read without an authenticated session from the agent's environment |

No other permission is requested. No secrets are used. No token value appears in
any file, log or commit.

## 4. Blockers and owner actions

1. **Blocker (low impact):** the agent cannot read repository Actions settings,
   the artifact storage used, or the concurrent-job limit, because both API
   endpoints need owner authentication.
   **Owner action:** open
   `https://github.com/tripglobepk-sketch/THE-LAST-MILE/settings/actions` and
   record the values of:
   - "Actions permissions" (allowed actions, and whether `GITHUB_TOKEN` defaults
     are read-only or read/write)
   - "Fork pull request workflows" approval settings
   - Artifact and log retention
   Then check `Settings → Billing` for the artifact storage figure (GitHub Free
   limit is 500 MB account-wide).
2. **To verify at the first PR:** that `pull_request` runs start without an
   approval click. If they do not, the PR checks simply will not appear.

## 5. Least-privilege rules kept for the future

- Render and build workflows: `contents: read` only.
- Release job: `contents: write` only, and only on tag `render-v*`.
- No `actions: write`, no `packages: write`, no `id-token: write`.
- Third-party actions pinned by SHA when one is used; first-party `actions/*` at
  major version tags (`@v4`).
