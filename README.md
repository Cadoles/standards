# standards

Engineering standards of the Cadoles GitHub organization: the rules every
repository follows for documentation, licensing, commits, CI, security and AI
agents, in a machine-readable form used by the conformance tooling, the
org-wide audit and the AI skills.

<!-- CI badge to add once the conformance workflow exists (DOC-002). -->
![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue)

> [!WARNING]
> Version 0, under review. All rules are `proposed`.

## Getting started

Read the rules on the documentation site at
<https://cadoles.github.io/standards/> (published once the repository is
public), or directly on GitHub: start with the [overview](docs/index.md),
then the [rules](docs/rules/index.md).

To work on the rules, install the Python dependencies and run the checks.
Markdown linting also needs Node.js, for `npx`:

```sh
pip install -r requirements.txt
make lint test
```

## Usage

| Path | Content |
|---|---|
| [`rules/`](rules/) | The rules, one YAML file per domain. The single source of truth. |
| [`profiles.yaml`](profiles.yaml) | Repository types, maturity levels and language profiles. |
| [`schemas/`](schemas/) | JSON Schemas for rule files and for the `.github/cadoles.yml` manifest. |
| [`configs/`](configs/) | Shared linter configurations: yamllint, markdownlint, and one directory per language. |
| [`docs/`](docs/) | Handbook pages, and rule pages generated in `docs/rules/`. |

The site uses the [Cadoles Zensical theme](https://github.com/Cadoles/zensical-theme),
installed from `requirements.txt`. While that repository is private, install
it from a local clone instead: `pip install ../zensical-theme`.

After changing a rule, regenerate its page with `make fmt`. `make serve`
previews the documentation site locally, and `make help` lists all targets.

Planned additions: the conformance CLI and the org-wide audit workflow.

## Documentation

<https://cadoles.github.io/standards/>, built with Zensical and published
on GitHub Pages by the `docs` workflow.

## Contributing

Changes to the standards follow the [governance process](docs/governance.md).

## License

[GPL-3.0-or-later](LICENSE).
