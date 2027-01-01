# lightspeed-evals

> **⚠️ Work in progress.** This repository is being bootstrapped. Commands,
> configuration formats and data layout may change without notice. Do not depend
> on it from other repositories or CI jobs yet.

The engine for evaluating and testing a deployed OpenShift Lightspeed (OLS)
system — quality evaluation, model/build smoke checks and end-to-end (E2E)
support — across the whole product: OLS Agentic (batch runs) and OLS Chat.

- Repository: `lightspeed-evals` · CLI: `ola-evals` · Python package: `ola_evals`
- Quality metrics are computed by `lightspeed-eval` from
  [lightspeed-evaluation](https://github.com/lightspeed-core/lightspeed-evaluation).
- Troubleshooting scenarios come from
  [rhobs/troubleshooting-scenarios](https://github.com/rhobs/troubleshooting-scenarios),
  pinned to a commit and used unchanged.

Design and behavior: see [ARCHITECTURE.md](ARCHITECTURE.md) and the product spec
`openshift/ols` → `.ai/spec/what/lightspeed-evals.md`.

## Status

Bootstrap only: repository structure, packaging and the `ola-evals` entry point.
Configuration, data and commands are added in follow-up pull requests; see
[ARCHITECTURE.md](ARCHITECTURE.md) for the target design.

## Planned usage

```bash
uv sync
# credentials: EVAL_<native name> in your shell or ./.env (e.g. EVAL_OPENAI_API_KEY)
ola-evals up --cluster ~/.kube/dev --mode agentic         # deploy + configure OLS
ola-evals run                                             # default evaluation
ola-evals run smoke                                       # model/build smoke check
ola-evals results
ola-evals down
```

## Development

```bash
make install   # uv sync with dev dependencies
make verify    # format check, lint, type check
```

## License

Apache License 2.0. See [LICENSE](LICENSE).
