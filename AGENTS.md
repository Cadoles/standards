# AGENTS.md

## Project

Engineering standards of the Cadoles GitHub organization. The rules in
`rules/*.yaml` are the single source of truth for the documentation, the
conformance tool, the org-wide audit and the AI skills.

## Layout

- `rules/`: one YAML file per domain, validated by `schemas/rules.schema.json`.
- `profiles.yaml`: repository types, maturity levels, language profiles.
- `schemas/`: JSON Schemas for rule files and repository manifests.
- `configs/`: shared linter configurations used by every repository
  (`yamllint.yaml`, `markdownlint.yaml`, `<language>/`).
- `docs/`: handbook pages. `docs/rules/` is generated from `rules/`.
- `scripts/validate.py`: validates rules, profiles and the manifest.
- `scripts/gen_docs.py`: generates `docs/rules/`.
- `zensical.toml`: documentation site configuration. The look comes from
  the `cadoles` theme (`Cadoles/zensical-theme`); do not add styling here.

## Commands

Dependencies: `pip install -r requirements.txt`, and Node.js for `npx`.

- `make fmt`: regenerate `docs/rules/` from `rules/`.
- `make lint`: validate rules, profiles and the manifest, and lint YAML and
  Markdown with the configurations of `configs/`.
- `make test`: check that `docs/rules/` is up to date.
- `make docs`: build the site into `site/` (strict mode).
- `make serve`: preview the site locally.

## Conventions

- Everything is written in English (GEN-001).
- Rule ids are stable and never reused. Removing a rule means setting
  `status: deprecated`.
- A rule that depends on an unresolved choice is `draft`, names it in
  `open_question`, and the choice is listed in `docs/open-decisions.md`.
- Keep rules language-agnostic; language specifics go in `profiles.yaml`.
- After every change to `rules/`, `profiles.yaml` or `schemas/`, run
  `make fmt lint test`.
- Links from handbook pages to files outside `docs/` use absolute GitHub
  URLs, so they work both on GitHub and on the site.

## Do not

- Edit files in `docs/rules/` by hand: they are overwritten by `make fmt`.
- Renumber or reuse rule ids.
- Change a rule level or status without saying so in the pull request
  description: it changes what projects must do.
