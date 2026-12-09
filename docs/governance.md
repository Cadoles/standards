# Governance

## Who decides

The organization owners and the maintainers of this repository maintain
these standards and approve changes. Anyone in the organization can propose
a change.

## Changing a rule

1. Open a pull request on this repository modifying the rule files. Explain
   the problem being solved in the description.
2. New rules start as `proposed`. A rule depending on an unresolved choice
   is `draft` and names it in `open_question`, listed in
   [open decisions](open-decisions.md).
3. Once approved and merged, the rule moves to `accepted` and becomes
   enforced by the conformance tool.

Rule identifiers are never reused. A removed rule is marked `deprecated`
and kept for history.

## Versioning

The standards are released with Semantic Versioning, and repositories
can target a major version in their manifest (`standards: v1`). A
repository that does not follows the latest version, and moves to the next
major version as soon as it is released.

| Change | Version bump |
|---|---|
| New `should` or `may` rule, clarification, new language profile | Minor |
| New `must` rule with an `enforced_from` grace period of at least 90 days | Minor |
| New `must` rule without grace period, stricter existing rule, removed profile value | Major |

The audit tells each repository which rules will start failing and when, so
grace periods are visible well before they end.

When a major version changes a rule, repositories with an exception to it
and no `expires` review that exception before moving to the new version.

## Rolling out

When a rule becomes `accepted`, the audit opens or updates a conformance
issue in every affected repository and, for rules with an automatic fix,
opens a pull request with the fix.
