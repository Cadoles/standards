# standards

Engineering standards of the Cadoles GitHub organization: the rules every
repository follows for documentation, licensing, commits, CI, security and AI
agents, in a machine-readable form used by the conformance tooling, the
org-wide audit and the AI skills.

<!-- CI badge to add once the conformance workflow exists (DOC-002). -->
![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue)

> [!WARNING]
> Version 0, under review. Most rules are `proposed`, some are `draft`
> pending [open decisions](docs/open-decisions.md).

## Getting started

Read the [overview](docs/index.md), then the rules of the domain you care
about in [`rules/`](rules/).

To check that the rule files are valid:

```sh
python3 scripts/validate.py
```

## Usage

| Path | Content |
|---|---|
| [`rules/`](rules/) | The rules, one YAML file per domain. |
| [`profiles.yaml`](profiles.yaml) | Repository types, maturity levels and language profiles. |
| [`schemas/`](schemas/) | JSON Schemas for rule files and for the `.github/cadoles.yml` manifest. |
| [`docs/`](docs/) | Handbook: principles, profiles, exceptions, governance, open decisions. |

Planned additions: the conformance CLI, shared linter configurations under
`configs/`, the org-wide audit workflow and the documentation site.

## Contributing

Changes to the standards follow the [governance process](docs/governance.md).

## License

[GPL-3.0-or-later](LICENSE).
