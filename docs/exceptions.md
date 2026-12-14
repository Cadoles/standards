# Exceptions

Some projects cannot meet every rule, for good reasons. Exceptions make
those deviations explicit, reviewed and current (GEN-004).

Exceptions are for deviations. A rule that does not concern a repository
at all is excluded by its [type or maturity](profiles.md#type-and-maturity),
declared in org-infra, not by an exception.

## Declaring an exception

Add an entry to `exceptions` in `.github/cadoles.yml`:

```yaml
exceptions:
  - rule: LIC-004
    scope: github.com/example/somelib
    reason: >
      Only maintained library for protocol X; license is EPL-2.0 with the
      GPL secondary license clause, which makes it compatible with
      GPL-3.0-or-later.
  - rule: CI-005
    reason: >
      Releases are still built by hand while the release workflow is
      migrated to the shared action.
    issue: https://github.com/Cadoles/project/issues/57
    expires: 2027-03-31
```

- `scope` narrows the exception to a dependency, a path or a setting.
  Without it, the whole rule is waived for the repository.
- `reason` explains why the rule cannot be met and what mitigates the risk.
- `issue` tracks the work needed to remove the exception, when there is one.
- `expires` is at most 12 months after approval.

An exception needs `expires`, `scope`, or both:

- **Temporary deviation**: the team plans to meet the rule. Set `expires`,
  and usually `issue`.
- **Lasting deviation**: the cause stays as long as something in the
  repository exists, such as the dependency above. Set `scope` and leave
  `expires` out.
- **Whole rule**: an exception without `scope` always has `expires`.

Adding an exception goes through the normal review of the pull request: a
maintainer of the project approves it like any other change. The exception stays visible in
the manifest and in the audit dashboard.

## Lifecycle

- Before expiry, the audit reminds the repository 30 days ahead through its
  conformance issue.
- After expiry, the rule fails again. Renewing means a new pull request with
  an updated reason.
- An exception that no longer matches anything fails conformance: its
  scope is gone (the dependency was removed, the path deleted) or the rule
  passes without it. Remove it from the manifest.
- Exceptions without `expires` are listed separately in the audit
  dashboard, and reviewed again when the rule they waive changes in a major
  version of the standards.
- Rules with no possible exception say so in their requirement (for example
  LIC-005).

## Organization-level exceptions

Exceptions to `ORG-*` rules, or exceptions granted to many repositories at
once, are decided by the organization owners and recorded in this repository
as an amendment to the rule, through the [governance](governance.md)
process.
