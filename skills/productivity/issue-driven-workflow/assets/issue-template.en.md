---
name: Feature / Architecture Task
about: Structured task template optimized for async collaboration and AI Agents
labels: []
---

## 1. Context
<!-- Why is this change needed? What problem, constraint, or requirement drives it? -->


## 2. Acceptance Criteria
<!-- Concrete, verifiable completion criteria used by both Agents and Reviewers -->
- [ ] 
- [ ] 

## 3. Scope & Constraints
<!-- Affected modules/files, compatibility guarantees, performance or hardware limits -->
- Affected modules / files:
- Constraints:

## 4. Architecture Impact
- [ ] Involves architecture, API/protocol, data schema, or external dependency changes (**if checked, add the `needs-adr` label**; must converge to `docs/adr/` before merge)

## 5. AI Agent Directives
<!-- Explicit execution guidance for the assigned Agent; customize per task -->
- Before coding, scan `docs/adr/` to ensure alignment with existing architectural decisions.
- If acceptance criteria or design trade-offs are unclear, ask in the Issue comments instead of assuming.
- Link this Issue in the PR/MR description (`Closes #<id>`). If `needs-adr` is set, run `issue-driven-workflow` Phase 3 and commit the ADR in the same PR/MR.
