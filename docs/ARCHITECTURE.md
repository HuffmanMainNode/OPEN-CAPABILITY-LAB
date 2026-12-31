# Architecture

## Current implementation

The initial increment is deliberately small and dependency-light.

- `src/open_capability_lab/cli.py`: command-line entry point.
- `new-dossier`: creates a structured Markdown research record, creates files with restrictive owner-only permissions on POSIX systems, and refuses to overwrite existing files or symlinks.
- `validate-dossier`: checks required research, evidence, legal review, threat model, cryptographic review, validation, benchmark, and decision sections.
- `tests/`: automated tests for successful operations, overwrite protection, symlink protection, missing sections, missing files, and invalid UTF-8.
- `.github/workflows/tests.yml`: Ubuntu-based test matrix for supported Python versions.

## Design principles

1. Prefer standard-library functionality until a demonstrated requirement justifies a dependency.
2. Keep research records human-readable and version-controllable.
3. Make commands deterministic and safe by default.
4. Never treat a dossier template as evidence that a capability has been reproduced.
5. Never implement custom cryptographic primitives.
6. Keep target-specific adapters separate from the core research workflow.
7. Distinguish automated structural checks from human security and evidence review.

## Planned extensions

- Machine-readable dossier metadata and schema validation.
- Evidence provenance validation and claim-to-source mapping.
- Reproducible experiment manifests.
- Benchmark runner with environment capture.
- Adapter interface for target-specific experiments.
- Exportable public research reports.
- Dependency and artifact provenance automation.

These are planned, not implemented. The current CLI is a scaffold, not a complete assurance platform.
