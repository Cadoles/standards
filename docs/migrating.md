# Migrating from Gitea

Most Cadoles projects live on the Cadoles Gitea forge. Moving one to GitHub
is an import, not a new project: the history is kept, and the standards
apply from the import onwards
([REPO-012](rules/repository.md#repo-012)).

## Steps

### 1. Declare the repository in org-infra

Open a pull request to `Cadoles/org-infra` declaring the repository like a
new one, with its origin instead of a template
([ORG-002](rules/organization.md#org-002)). The repository is created
**private** and empty. Rulesets do not apply to private repositories on the
GitHub Free plan, so the history can be pushed as is.

### 2. Check the history before pushing it

Clone the Gitea repository and check its full history
([SEC-012](rules/security.md#sec-012)):

```sh
git clone --mirror <gitea-url> project.git
cd project.git
gitleaks git .
```

Also look for customer names, personal data and internal hostnames in
commit messages, paths and file contents. If anything must go, rotate the
secrets it exposes, then rewrite the history with `git filter-repo` before
going further. Rewriting later means force-pushing over what GitHub
already has.

### 3. Push branches and tags

Push branches and tags only: Gitea's pull request refs (`refs/pull/*`) are
refused by GitHub.

```sh
git push git@github.com:Cadoles/<name>.git 'refs/heads/*:refs/heads/*' 'refs/tags/*:refs/tags/*'
```

If the default branch is not `main`, push it as `main` as well
([REPO-003](rules/repository.md#repo-003)), for example
`'refs/heads/master:refs/heads/main'`, and delete the old name once
nothing points to it.

### 4. Mark the import

Tag the last imported commit of `main`. Commit rules (signatures, authors,
sign-off) are checked from this tag onwards.

```sh
git tag -s cadoles-import main -m "Imported from the Cadoles Gitea"
git push git@github.com:Cadoles/<name>.git cadoles-import
```

### 5. Onboard the repository

Open a first pull request that brings the repository to the standards:

- README with the required structure
  ([DOC-001](rules/documentation.md#doc-001)), in English;
- `LICENSE`, if missing;
- Makefile with the standard targets
  ([DEV-002](rules/development.md#dev-002));
- the shared CI workflow, replacing the Gitea CI configuration;
- `AGENTS.md` ([AI-001](rules/ai.md#ai-001));
- `.github/cadoles.yml` with the [exceptions](exceptions.md) the project
  needs, for example a scoped DEV-001 exception for a stable project using
  a language that has no profile yet.

The conformance report lists what is missing.

### 6. Make the repository public

Once the onboarding pull request is merged, open a pull request to
org-infra that makes the repository public and states that the history was
checked. The rulesets apply from then on.

## Decided per project

These are not covered by the standards:

- **The original Gitea repository**: usually a read-only mirror of the
  GitHub repository at first, then archived with a notice pointing to
  GitHub.
- **Issues and pull requests**: triaged by hand; the ones still relevant
  are recreated on GitHub.
