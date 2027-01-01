# Architecture

`lightspeed-evals` evaluates and tests a **deployed** OLS system. The authoritative
behavior is the product spec `openshift/ols` → `.ai/spec/what/lightspeed-evals.md`;
this document summarizes how the pieces fit together.

## Principles

- One engine for quality evaluation, smoke checks and E2E support, for Agentic and
  Chat. It works locally first; CI uses the same commands.
- Generic engine, policy in configuration: model coverage, sets, known issues and
  thresholds are YAML, not code.
- Wrap `lightspeed-eval` (metrics, judges, agent matrix, comparison); do not
  reimplement it.
- Python only, thin bash wrappers. The cluster is driven with YAML resources and
  `oc`; no typed CRD client imports.
- No user configuration file: settings are flags, optionally saved in a profile;
  choices made by `up` are remembered in the workspace state.

## Inputs and outputs

```text
configs/models.yaml   ─┐
configs/defaults.yaml ─┤                    product configuration ──► `up` (cluster / local)
data/<usecase>/       ─┼──► render ──►
profiles/<name>.yaml  ─┤                    eval configuration ─────► `run` (lightspeed-eval)
flags + state         ─┘
```

One model selection produces both the product configuration (OLSConfig,
LLMProvider, Agent, Secrets) and the eval configuration (agents, judge, metrics),
so the evaluation always targets what was deployed. Both are saved in every run.

## Concepts

| Concept | Where | Notes |
| --- | --- | --- |
| Model | `configs/models.yaml` | `defaults` → `providers.<type>` → entry; sets select by `use:` |
| Component / version | `configs/defaults.yaml` `product.components` | `latest`, `commit:`, `pr:`, image, `release:`, `build:` |
| Mode | `--mode agentic\|chat\|both` | what is deployed and tested |
| Use case | `data/<usecase>/usecase.yaml` | data sets, setup, metrics per mode, source |
| Profile | `profiles/<name>.yaml` | CLI options saved in a file (keys = flag names) |
| Workspace | current folder or `--ws` | `.ola-evals/` state, cache, runs; `.env` credentials |
| Run | `.ola-evals/runs/<id>/` | `run.json`, rendered configs, results, artifacts, reports |

## Credentials

Only `EVAL_<native name>` / `EVAL_<native name>_FILE` variables are read (process
environment, then `./.env`). Native names (`OPENAI_API_KEY`, ...) exist only inside
cluster Secrets and engine-built subprocess environments. The cluster comes only
from `--cluster`; the shell's `KUBECONFIG` is never used.

## Package layout

| Module | Responsibility |
| --- | --- |
| `cli` | Commands, flags, profiles, next-step hints |
| `config` | Loading repository YAML, profiles, merging |
| `catalog` | Model resolution, sets, validation rules |
| `components` | Component registry and version sources |
| `runtime` | Cluster (managed/existing), local, mock-tools (stub) |
| `product` | Rendering product resources; one mapping per provider type |
| `credentials` | `EVAL_*` resolution and presence checks |
| `data` | Use cases, datasets, troubleshooting scenarios |
| `evalconfig` | Rendering the `lightspeed-eval` system configuration |
| `executors` | `lseval`, `pytest` |
| `orchestration` | Plan, matrix, scheduling |
| `results` | Records, run metadata, classification, redaction, stores |
| `reporting` | JUnit, Markdown, compare, matrix, trend, smoke summary |
| `validate` | Cross-file validation used by `ola-evals validate` |

## Extensibility

Plugin interfaces (`ola_evals.interfaces`): runtime, installer, version source,
target, executor, result store, reporter, notifier. Built-ins register in
`ola_evals.plugins`; external plugins use the entry point group
`ola_evals.plugins`. Unimplemented capabilities are explicit stubs that fail with
"not implemented yet".
