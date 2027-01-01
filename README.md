# OPEN-CAPABILITY-LAB

**Build outside the gate. Reconstruct capabilities independently. Publish evidence.**

OPEN-CAPABILITY-LAB is a Linux-first framework for investigating documented technology capabilities and independently implementing, testing, and benchmarking legitimate open alternatives.

The initial increment is a dependency-light command-line tool for creating and structurally validating research dossiers. It is a research workflow foundation, not a claim that any proprietary system has already been reproduced or that the project is security-certified.

## Current engineering status

- **Version:** 0.1.0 development
- **Runtime:** Python 3.11+
- **Primary platform:** Linux
- **CI:** Ubuntu and Windows matrix for Python 3.11, 3.12, and 3.13
- **Implemented:** dossier creation and structural validation, including safe refusal to overwrite existing files and symlinks
- **Security pack:** cryptographic engineering policy, security assurance gates, and evidence provenance guidance
- **Not yet established:** independent clean-host installation evidence, target capability reconstruction, formal security audit, or production certification

## Install and use

From a clone:

```bash
python -m pip install -e .
ocl new-dossier dossiers/OCL-0001.md --title "Capability under investigation"
ocl validate-dossier dossiers/OCL-0001.md
```

Run tests:

```bash
python -m pip install pytest
python -m pytest -q
```

The dossier validator checks required headings only. It does not establish that the research is accurate, lawful, complete, or secure. Human review and supporting evidence remain mandatory.

## Engineering and cryptographic requirements

Every investigated capability must have a threat model and security requirements. Where cryptography is relevant, the implementation must use established standards and maintained libraries, document key and nonce lifecycle, authenticate data correctly, and include adversarial tests. Custom cryptographic primitives are prohibited.

Read:
- [Cryptographic engineering standard](docs/CRYPTOGRAPHIC-ENGINEERING.md)
- [Security assurance and release gates](docs/SECURITY-ASSURANCE.md)
- [Evidence provenance data pack](docs/EVIDENCE-PROVENANCE.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Research and reconstruction method](docs/METHOD.md)

## Research method

1. Define a concrete user problem.
2. Use public documentation, published research, standards, permitted APIs, and authorized test environments.
3. Describe observable behavior and constraints.
4. Review existing alternatives, licenses, access conditions, privacy, and safety.
5. Write a testable capability contract and threat model.
6. Develop an independent implementation.
7. Validate reproducibly and benchmark fairly.
8. Publish source, evidence, limitations, and deployment instructions.

We do not seek stolen or leaked source code, confidential information, credentials, private data, unauthorized access, or circumvention of access controls.

## Project structure

- `src/open_capability_lab/` — CLI implementation
- `tests/` — automated tests
- `docs/` — architecture, method, cryptographic engineering, security assurance, and provenance
- `benchmarks/` — benchmark reporting requirements
- `examples/` — reproducible examples
- `.github/workflows/tests.yml` — Linux and Windows CI

## Campaign alignment

This repository is the proposed first flagship of the [REVERSE ENGINEER EVERYTHING campaign](https://github.com/HuffmanMainNode/REVERSE-ENGINEER-EVERYTHING). Operational planning and continuity are maintained in the private [Base Camp](https://github.com/HuffmanMainNode/REVERSE-ENGINEERING-BASE-CAMP).

Material decisions, milestones, validation results, blockers, and releases are tracked in both the private lab and public campaign roadmap.

## Contributing and security

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) before contributing. Licensed under the [MIT License](LICENSE).
