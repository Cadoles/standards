# Cadoles engineering standards

These standards describe what every repository of the
[Cadoles GitHub organization](https://github.com/Cadoles) looks like: how
code is written, documented, licensed, built, released and secured.

They exist to:

- give newcomers the same landmarks in every project;
- make projects look and behave consistently from the outside;
- back quality and security claims with checks rather than intentions.

These standards rely on trust and visibility rather than barriers. GitHub
settings prevent accidents; everything else is checked and reported, so that
deviations are visible and fixed, not forbidden.

## How rules are written

Each rule lives in a YAML file under [`rules/`](../rules/), one file per
domain, validated by [`schemas/rules.schema.json`](../schemas/rules.schema.json).
That file is the single source of truth: this documentation, the
conformance tool, the org-wide audit and the AI skills all read it.

A rule has:

| Field | Meaning |
|---|---|
| `id` | Stable identifier such as `GIT-003`. Never reused. |
| `level` | [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) keyword: `must`, `must-not`, `should`, `should-not`, `may`. |
| `status` | `draft` (blocked by an [open decision](open-decisions.md)), `proposed`, `accepted`, `deprecated`. |
| `applies_to` | Which repositories it targets, by [profile](profiles.md). Omitted means all. |
| `requirement` | What a conformant repository looks like. |
| `rationale` | Why the rule exists. |
| `check` | How it is verified, and at which [enforcement layer](#enforcement-layers). |
| `fix` | Whether the fix is automatic, AI-assisted or manual. |
| `enforced_from` | Optional grace period: before this date a failure is only a warning. |

`must` and `must-not` failures block conformance. `should` and `should-not`
failures are warnings. `may` rules are informative.

## Domains

| Prefix | Domain | File |
|---|---|---|
| GEN | General | [general.yaml](../rules/general.yaml) |
| ORG | Organization | [organization.yaml](../rules/organization.yaml) |
| REPO | Repository | [repository.yaml](../rules/repository.yaml) |
| GIT | Git and commits | [git.yaml](../rules/git.yaml) |
| DOC | Documentation | [documentation.yaml](../rules/documentation.yaml) |
| LIC | Licensing | [license.yaml](../rules/license.yaml) |
| COMM | Community health | [community.yaml](../rules/community.yaml) |
| SEC | Security | [security.yaml](../rules/security.yaml) |
| CI | Continuous integration and releases | [ci.yaml](../rules/ci.yaml) |
| DEV | Development | [development.yaml](../rules/development.yaml) |
| AI | AI agents | [ai.yaml](../rules/ai.yaml) |

## Enforcement layers

Rules are enforced as early as possible. A rule GitHub can enforce natively
is never left to a later layer alone.

| Layer | Where | When |
|---|---|---|
| `github` | Organization settings and repository rulesets, managed in `Cadoles/org-infra` | Continuously; blocks the action |
| `ci` | The shared `conformance` workflow and language workflows of `Cadoles/actions` | On every pull request |
| `audit` | A scheduled workflow of this repository, scanning every non-archived repository | Periodically; reports and opens fix pull requests |
| `review` | Human reviewers, helped by the `cadoles-audit` skill of `Cadoles/agent-skills` | During review |

## Related pages

- [Profiles](profiles.md): repository types, maturity levels and languages.
- [Exceptions](exceptions.md): how to deviate from a rule.
- [Governance](governance.md): how these standards change.
- [Open decisions](open-decisions.md): what blocks the `draft` rules.
