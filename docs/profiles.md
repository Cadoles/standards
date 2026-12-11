# Profiles

Rules use a repository profile in their `applies_to` field to decide
whether they apply. The profile has four parts:

| Part | Source | When not declared |
|---|---|---|
| Type | `cadoles-type` custom property | Every type restriction matches. |
| Maturity | `cadoles-maturity` custom property | `stable` |
| Visibility | GitHub | Always known. |
| Languages | Detected from the files (`go.mod`, ...) | Detection is used. |

## Type and maturity

Type and maturity are declared in `Cadoles/org-infra`, with the rest of
the repository settings, and applied as GitHub custom properties
(GEN-005):

| Property | Values |
|---|---|
| `cadoles-type` | One of the [types](#types). |
| `cadoles-maturity` | One of the [maturity levels](#maturity). |

Changing them is a pull request to org-infra. Workflows read them from
their own repository through the GitHub API, with no extra permission.

## Manifest

The manifest `.github/cadoles.yml` is optional (GEN-003). It holds what
changes with the code: [exceptions](exceptions.md), documentation options,
the targeted version of the standards and, when detection is wrong, the
languages.

```yaml
# yaml-language-server: $schema=https://cadoles.github.io/standards/schemas/manifest.schema.json
standards: v1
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
| `experimental` | Prototype, no stability promise. Rules restricted to other maturities do not apply. The README says so. |
| `stable` | Released and supported. Every applicable rule applies. The default. |
| `maintenance` | Security and bug fixes only. Same rules as `stable`, and the README says so. |

The experimental phase has no deadline: some projects take years to
mature. An experimental repository releases only `0.y.z` versions, as
Semantic Versioning intends, and releasing `1.0.0` means moving to
`stable` (CI-007). When an experimental repository is used by others, the
audit asks whether it should become stable, without failing it.

Archived repositories are outside the scope of conformance, except
[REPO-011](rules/repository.md#repo-011).

## Visibility

Some rules apply to public repositories only, because the GitHub Free plan
offers rulesets and secret scanning on public repositories only. Private
repositories are expected to be temporary (projects being prepared for
publication).

## Languages

An experimental project may use any language. A language needs a profile
before a project using it becomes stable (DEV-001). Until the profile
exists, the rules that rely on it (formatter, linter, toolchain versions,
lockfiles, security analyzer, vulnerability scanner) do not apply to that
language; the project still provides the standard `make` targets (DEV-002)
with the usual tools of the language, which are a good draft for the
profile.

A profile names the supported versions, the formatter, the linter and its shared
configuration, the security analyzer, the vulnerability scanner, the
lockfiles, the shared CI workflow and the template repository.

Current profiles: `go`.

Adding a language is a pull request to this repository that adds the
profile and, in the same release cycle, the matching CI workflow in
`Cadoles/actions` and a `template-<language>` repository.
