---
name: issue-driven-workflow
description: Use when running an Issue-driven development workflow on GitHub or GitLab — initializing Issue templates, creating/triaging Issues, tracking development, and converging discussions into repo ADRs (docs/adr/) before PR/MR merge or closure.
disable-model-invocation: false
---

# Issue-Driven Workflow (GitHub / GitLab + ADR)

Treat GitHub / GitLab as the dynamic **Control Plane (process)** and repo `docs/adr/` as the static **Source of Truth (outcome)**.
Jump directly into the relevant Phase based on the user's current task.

---

## Platform Detection & Templates (Facts)

1. Run `git remote get-url origin` to detect the host:
   - **GitHub**: use `gh` CLI.
   - **GitLab** (including self-hosted): use `glab` CLI.
   - If the CLI is missing, unauthenticated, or needs advanced API calls, delegate to `github-api-manager` or `gitlab-api-manager`.
2. **Template language**: match the repo's primary language or user preference (`assets/*-template.en.md` or `assets/*-template.zh-TW.md`).

---

## Phase 0: Project Init

When a repo lacks Issue templates or an ADR directory:
1. Copy the chosen `assets/issue-template.<lang>.md` to:
   - GitHub: `.github/ISSUE_TEMPLATE/task.md`
   - GitLab: `.gitlab/issue_templates/task.md`
2. Create `docs/adr/README.md` as the ADR index.
3. Suggest adding one routing line to the target repo's `AGENTS.md`:
   > Before merging a PR/MR that resolves an architecture/interface/dependency Issue (or carries the `needs-adr` label), run `issue-driven-workflow` Phase 3 to record an ADR in `docs/adr/`.

---

## Phase 1: Create / Triage Issue

### A. Create Issue
1. Load `assets/issue-template.<lang>.md` and fill in Context, Acceptance Criteria, Scope/Constraints, and Agent Directives.
2. Add the `needs-adr` label if architecture, interface, protocol, or dependency changes are involved.
3. Create via `gh issue create` or `glab issue create` and return the URL.

### B. Pick Up Existing Issue
1. Run `python3 scripts/fetch_discussion.py --issue <id>` to read filtered Issue details.
2. Run `python3 scripts/next_adr_id.py --list-only` to scan existing `Accepted` ADRs and avoid conflicting with prior decisions.
3. If Acceptance Criteria or requirements are ambiguous, clarify with the human before coding.

---

## Phase 2: Execute & Discuss

1. Follow `git-branch-strategy` for branching and `git-commit-message` for commits.
2. Link the Issue in the PR/MR description (e.g., `Closes #<id>`).
3. Keep design debates and review discussions inside the Issue and PR/MR — do not create temporary discussion Markdown files in the repo.

---

## Phase 3: Converge to ADR

Run before merging the PR/MR or closing the Issue:

### Step 1: Gatekeeper Check
- **Required**: Issue or PR/MR has the `needs-adr` label.
- **Conditional**: No label, but changes involve architecture layers, API/protocol changes, core algorithms, external dependencies, or cross-module schemas.
- **Skip**: Typos, routine bugfixes, formatting, or trivial changes with no design trade-offs. State the reason briefly and stop.

### Step 2: Fetch & Filter Discussion (Facts)
Run `python3 scripts/fetch_discussion.py --issue <id> [--pr <id> | --mr <id>]`:
- Auto-detects platform, fetches Issue + PR/MR review threads, and strips bot accounts and verbose CI logs.
- Never write an ADR from memory; ground every claim in fetched discussions.

### Step 3: Distill & Convergence Guard (Facts vs. Decisions)
1. Discard rejected trial-and-error noise and non-technical chatter. Extract only:
   - **Context**: Problem statement and constraints.
   - **Decision**: Final agreed approach.
   - **Consequences**: Benefits, trade-offs, and follow-up risks.
2. **Convergence guard**: If the thread has unresolved options or no clear decision, **stop** and present the options to the human. Never make unilateral architecture decisions.

### Step 4: Write ADR, Check Conflicts & Cross-Link
1. Run `python3 scripts/next_adr_id.py` to get the next 4-digit ID (e.g., `0004`) and list existing `Accepted` ADRs.
2. **Conflict check**: If this decision overturns an older ADR, update the old ADR's `Status` to `Superseded by <NNNN>` and set `Supersedes` in the new ADR.
3. Use `assets/adr-template.<lang>.md` to write `docs/adr/<NNNN>-<kebab-case-title>.md` with `Source` set to the Issue/PR/MR URL.
4. Update `docs/adr/README.md`, and update affected module `README.md` / `AGENTS.md` if usage or rules changed.
5. Output a short summary + relative ADR link for the PR/MR description so code and ADR land atomically in the same PR/MR.

---

## Constraints
- **Immutability**: Never rewrite history in an `Accepted` ADR; supersede it with a new ADR instead.
- **Atomic commits**: Commit the ADR in the same PR/MR as the code changes.
- **Zero hallucination**: Every rationale in the ADR must trace back to the Issue/PR/MR discussion or explicit human direction.
