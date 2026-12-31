# OPEN-CAPABILITY-LAB

**Build outside the gate. Reconstruct capabilities independently. Publish evidence.**

OPEN-CAPABILITY-LAB is a Linux-first framework for investigating documented technology capabilities and independently implementing, testing, and benchmarking legitimate open alternatives.

The first increment is intentionally small: a dependency-light command-line tool for creating and structurally validating research dossiers. This is the foundation of a repeatable research-to-release workflow, not a claim that any proprietary system has already been reproduced.

## Current release direction

**Version:** 0.1.0 development  
**Status:** Initial CLI scaffold; automated CI has been configured but must pass before a release is called validated.  
**Platform:** Linux first  
**Runtime:** Python 3.11+

### Initial commands

Install from a clone:

```bash
python -m pip install -e .
```

Create a dossier:

```bash
ocl new-dossier dossiers/OCL-0001.md --title "Capability under investigation"
```

Validate its required structure:

```bash
ocl validate-dossier dossiers/OCL-0001.md
```

Run tests:

```bash
python -m pip install pytest
python -m pytest -q
```

The validator checks required sections. It does not verify the truth, quality, legality, or completeness of the research contained in a dossier; human review and evidence remain necessary.

## Research method

1. Define a concrete user problem.
2. Use public documentation, published research, standards, permitted APIs, and authorized test environments.
3. Describe observable behavior and constraints.
4. Review existing alternatives, licenses, access conditions, privacy, and safety.
5. Write a testable capability contract.
6. Develop an independent implementation.
7. Validate reproducibly and benchmark fairly.
8. Publish source, evidence, limitations, and deployment instructions.

We do not seek stolen or leaked source code, confidential information, credentials, private data, unauthorized access, or circumvention of access controls.

## Project structure

- `src/open_capability_lab/` — CLI implementation
- `tests/` — automated tests
- `docs/ARCHITECTURE.md` — current design and planned extensions
- `docs/METHOD.md` — research and reconstruction process
- `benchmarks/` — benchmark reporting requirements
- `examples/` — future reproducible examples
- `.github/workflows/tests.yml` — Ubuntu-only CI

## Roadmap

The planned progression is dossier metadata and schema validation, evidence provenance, experiment manifests, benchmark execution, and reusable adapters. These remain planned until implemented and tested.

## Campaign alignment

This repository is the proposed first flagship of the [REVERSE ENGINEER EVERYTHING campaign](https://github.com/HuffmanMainNode/REVERSE-ENGINEER-EVERYTHING). Operational planning and continuity are maintained in the private [Base Camp](https://github.com/HuffmanMainNode/REVERSE-ENGINEERING-BASE-CAMP).

Material decisions, milestones, validation results, blockers, and releases are tracked in both the private lab and public campaign roadmap.

## Contributing and security

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) before contributing. Licensed under the [MIT License](LICENSE).
