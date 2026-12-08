# Exceptions

Some projects cannot meet every rule, for good reasons. Exceptions make
those deviations explicit, reviewed and temporary (GEN-004).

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
    issue: https://github.com/Cadoles/project/issues/42
    expires: 2027-06-30
```

- `scope` narrows the exception to a dependency, a path or a setting.
  Without it, the whole rule is waived for the repository.
- `reason` explains why the rule cannot be met and what mitigates the risk.
- `issue` tracks the work needed to remove the exception, when there is one.
- `expires` is at most 12 months after approval.

Adding an exception goes through the normal review of the pull request: a
colleague approves it like any other change. The exception stays visible in
the manifest and in the audit dashboard.

## Lifecycle

- Before expiry, the audit reminds the repository 30 days ahead through its
  conformance issue.
- After expiry, the rule fails again. Renewing means a new pull request with
  an updated reason.
- Rules with no possible exception say so in their requirement (for example
  LIC-005).

## Organization-level exceptions

Exceptions to `ORG-*` rules, or exceptions granted to many repositories at
once, are decided by the organization owners and recorded in this repository
as an amendment to the rule, through the [governance](governance.md)
process.
