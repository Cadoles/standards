# Profiles

Rules use a repository profile in their `applies_to` field to decide
whether they apply. The profile has four parts:

| Part | Source | When not declared |
|---|---|---|
| Type | `type` in the manifest | Every type restriction matches. |
| Maturity | `maturity` in the manifest | `stable` |
| Visibility | GitHub | Always known. |
| Languages | Detected from the files (`go.mod`, ...) | Detection is used. |

## Manifest

The manifest `.github/cadoles.yml` is optional (GEN-003). Without it,
every rule applies. A repository adds one only to narrow the rules that
apply, to pin a version of the standards, to configure its documentation or
to declare [exceptions](exceptions.md). Like exceptions, a change to `type`
or `maturity` goes through the normal review of the pull request.

```yaml
# yaml-language-server: $schema=https://cadoles.github.io/standards/schemas/manifest.schema.json
standards: v1
type: service
maturity: experimental
experimental_until: 2027-06-30
docs:
  translations: [fr]
```

See [the manifest schema](https://github.com/Cadoles/standards/blob/main/schemas/manifest.schema.json)
for every field.

The values are defined in [`profiles.yaml`](https://github.com/Cadoles/standards/blob/main/profiles.yaml).

## Types

| Type | For |
|---|---|
| `library` | Code imported by other projects. |
| `service` | A program running as a network service. |
| `cli` | A command-line tool or desktop program. |
| `docs` | Documentation only. |
| `infra` | Infrastructure as code, deployment manifests, Helm charts. |
| `tooling` | Organization tooling, such as this repository. |
| `template` | A repository used to bootstrap new projects. |

## Maturity

| Maturity | Meaning |
|---|---|
| `experimental` | Prototype, no stability promise. Rules restricted to other maturities do not apply. |
| `stable` | Released and supported. Every applicable rule applies. The default. |
| `maintenance` | Security and bug fixes only. Same rules as `stable`, and the README says so. |

The experimental phase is time-boxed: `experimental_until` is at most 12
months away, and past that date the repository is treated as `stable`.
Extending it is a new pull request, reviewed like an exception renewal.

Archived repositories are outside the scope of conformance, except
[REPO-011](rules/repository.md#repo-011).

## Visibility

Some rules apply to public repositories only, because the GitHub Free plan
offers rulesets, secret scanning and code scanning on public repositories
only. Private repositories are expected to be temporary (projects being
prepared for publication).

## Languages

A language can be used only once it has a profile (DEV-001). A profile
names the supported versions, the formatter, the linter and its shared
configuration, the vulnerability scanner, the lockfiles, the shared CI
workflow and the template repository.

Current profiles: `go`.

Adding a language is a pull request to this repository that adds the
profile and, in the same release cycle, the matching CI workflow in
`Cadoles/actions` and a `template-<language>` repository.
