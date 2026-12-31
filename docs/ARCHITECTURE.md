# Architecture

## Initial release

The first increment is deliberately small and dependency-light.

- `src/open_capability_lab/cli.py`: command-line entry point.
- `new-dossier`: creates a structured Markdown research record and refuses to overwrite an existing file.
- `validate-dossier`: checks that core evidence, legal review, capability contract, validation, benchmark, and decision sections exist.
- `tests/`: automated tests for the initial CLI behavior.
- `.github/workflows/tests.yml`: Ubuntu-based test matrix for supported Python versions.

## Design principles

1. Prefer standard-library functionality until a demonstrated requirement justifies a dependency.
2. Keep research records human-readable and version-controllable.
3. Make commands deterministic and safe by default.
4. Never treat a dossier template as evidence that a capability has been reproduced.
5. Keep target-specific adapters separate from the core research workflow.

## Planned extensions

- Machine-readable dossier metadata and schema validation.
- Evidence provenance and source capture.
- Reproducible experiment manifests.
- Benchmark runner with environment capture.
- Adapter interface for target-specific experiments.
- Exportable public research reports.

These are planned, not implemented in v0.1.0.
