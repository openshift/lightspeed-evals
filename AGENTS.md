# lightspeed-evals — guide for AI agents

Read [ARCHITECTURE.md](ARCHITECTURE.md) and the product spec
(`openshift/ols` → `.ai/spec/what/lightspeed-evals.md`) before changing behavior,
configuration formats or commands.

## Commands

```bash
make install   # uv sync with dev dependencies
make verify    # check formatting, lint, and types
```

## Conventions

- Python 3.12 and `uv`. Bash only for thin wrappers and data setup scripts.
- The engine is generic: policy (model sets, known issues, thresholds) belongs in
  `configs/`, `profiles/` or `data/`, not in code.
- Wrap `lightspeed-eval`; do not reimplement metrics, judges or comparisons.
- Drive the cluster with YAML resources and `oc`; do not import typed CRD clients.
- Settings come from repository files, profiles, workspace state and flags — never
  from environment variables. The only environment variables read are `EVAL_*`
  credentials. Never read or modify the shell's `KUBECONFIG`.
- Unimplemented capabilities fail explicitly with "not implemented yet".
- Keep troubleshooting-scenarios content unchanged; it is fetched at the commit in
  `data/troubleshooting/usecase.yaml`.

## Secrets

Never print, log or commit credential values. Report only presence. Credentials
go to cluster Secrets via files or stdin, never command-line arguments.

## Git and PR workflow

Fork-based: push to your fork, open the PR against `openshift/lightspeed-evals:main`.
Prefix commit subjects and PR titles with the Jira key (`OLS-XXXX: ...`). Squash
before pushing.
