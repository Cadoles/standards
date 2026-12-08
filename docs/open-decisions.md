# Open decisions

Choices that block `draft` rules, or that shape the standards without being
a rule yet. Each decision, once taken, is recorded here with its date and the
rules it unblocks.

## Pending

No pending decision.

## Taken

| Date | Decision |
|---|---|
| 2026-12-07 | English is the working language everywhere; documentation translations are optional (GEN-001, GEN-002). |
| 2026-12-07 | Projects use free copyleft licenses, mainly GPL-3.0 and AGPL-3.0 (LIC-002). |
| 2026-12-07 | Development of GitHub projects happens on GitHub only. |
| 2026-12-07 | GitHub Free plan; rules relying on paid features are restricted to public repositories, and organization rulesets are replaced by per-repository rulesets managed in org-infra. |
| 2026-12-07 | Organization configuration as code with OpenTofu (ORG-001). |
| 2026-12-07 | Documentation sites built with Zensical, in portable Markdown (DOC-006, DOC-007). |
| 2026-12-07 | Several languages will be used; Go is the first language profile (DEV-001). |
| 2026-12-08 | Decision 1: project licenses always use the `-or-later` variant (LIC-002). |
| 2026-12-08 | Decision 2: contributions require a DCO sign-off, no CLA (GIT-006). |
| 2026-12-08 | Decision 3: disclosing AI assistance is not required (AI-006). |
| 2026-12-08 | Decision 4: pull requests require one approval (REPO-006). |
| 2026-12-08 | Decision 5: no restricted platform team. One team holds every developer with `write` access, and any developer may approve and merge any pull request. CODEOWNERS names project maintainers by login, workflows are not protected, and exceptions are approved through normal review. The standards rely on trust and visibility rather than barriers (REPO-008, GEN-004, ORG-004, CI-001). |
| 2026-12-08 | Decision 6: no numeric vulnerability response timelines; best-effort handling via GitHub security advisories (SEC-003). |
| 2026-12-08 | Decision 7: Dependabot is the dependency update tool; its configuration is kept in sync by the conformance tool (SEC-004). To reconsider in favor of Renovate if pull request noise or hard-coded tool versions become a problem. |
| 2026-12-08 | Decision 8: Make is the task runner, used as a plain command runner (DEV-002). To reconsider in favor of Task if native Windows development or shared remote tasks become needed. |
