# AGENTS.md

## Project

Engineering standards of the Cadoles GitHub organization. The rules in
`rules/*.yaml` are the single source of truth for the documentation, the
conformance tool, the org-wide audit and the AI skills.

## Layout

- `rules/`: one YAML file per domain, validated by `schemas/rules.schema.json`.
- `profiles.yaml`: repository types, maturity levels, language profiles.
- `schemas/`: JSON Schemas for rule files and repository manifests.
- `docs/`: handbook pages.
- `scripts/validate.py`: validates rules, profiles and the manifest.

## Commands

- Validate everything: `python3 scripts/validate.py` (needs `pyyaml` and `jsonschema`).

## Conventions

- Everything is written in English (GEN-001).
- Rule ids are stable and never reused. Removing a rule means setting
  `status: deprecated`.
- A rule that depends on an unresolved choice is `draft`, names it in
  `open_question`, and the choice is listed in `docs/open-decisions.md`.
- Keep rules language-agnostic; language specifics go in `profiles.yaml`.
- Run the validation script after every change to `rules/`, `profiles.yaml`
  or `schemas/`.

## Do not

- Renumber or reuse rule ids.
- Change a rule level or status without saying so in the pull request
  description: it changes what projects must do.
