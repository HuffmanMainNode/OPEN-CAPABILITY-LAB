"""Small, dependency-free CLI for capability research records."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

DOSSIER_TEMPLATE = """# Capability dossier: [TITLE]

- **Record ID:** [OCL-0001]
- **Status:** Proposed
- **Owner / contributors:** [NAMES OR OPEN]
- **Created:** [YYYY-MM-DD]
- **Last reviewed:** [YYYY-MM-DD]

## 1. Problem and intended beneficiaries

[Describe who is affected and what practical problem they face.]

## 2. Capability under investigation

[Describe observable functionality. Avoid claims about hidden internals without evidence.]

## 3. Public and authorized evidence

[List source URI, publisher, source type, access date, relevant claim, and rights/permission status.]

## 4. Existing alternatives

[Compare open-source and commercial alternatives fairly. Identify what is already available.]

## 5. Scope and non-goals

[Define what this investigation will and will not attempt.]

## 6. Legal, licensing, privacy, and safety review

[Record applicable licenses, terms, data handling, authorization, attribution, and constraints.]

## 7. Observable behavior and capability contract

[Specify inputs, outputs, expected behavior, error handling, and compatibility requirements.]

## 8. Independent implementation plan

[Describe an independent design. Do not copy protected source code or use confidential material.]

## 9. Threat model and security requirements

[Identify assets, trust boundaries, attackers, attack surfaces, abuse cases, mitigations, and residual risks.]

## 10. Cryptographic design review

[When cryptography is relevant, specify security goals, algorithms, parameters, key lifecycle, randomness, nonce rules, authentication, rotation, storage, and migration. Prefer vetted libraries and standards; never invent primitives. If not applicable, explain why.]

## 11. Validation plan

[Define reproducible functional tests, negative tests, security tests, edge cases, and acceptance criteria.]

## 12. Benchmark plan

[Define baseline, environment, workload, measurements, and repeatability requirements.]

## 13. Deployment and resource requirements

[Document Linux distribution, runtime, dependencies, hardware, storage, network, and estimated resource use.]

## 14. Risks, limitations, and unresolved questions

[Be explicit about uncertainty and limitations.]

## 15. Decision and next actions

[Proceed, revise, pause, or close—with rationale.]
"""

REQUIRED_SECTIONS = (
    "## 1. Problem and intended beneficiaries",
    "## 2. Capability under investigation",
    "## 3. Public and authorized evidence",
    "## 6. Legal, licensing, privacy, and safety review",
    "## 7. Observable behavior and capability contract",
    "## 9. Threat model and security requirements",
    "## 10. Cryptographic design review",
    "## 11. Validation plan",
    "## 12. Benchmark plan",
    "## 15. Decision and next actions",
)


def create_dossier(path: Path, title: str) -> int:
    """Create a dossier atomically without following or overwriting a target."""
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        print(f"error: refusing to overwrite existing file: {path}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"error: cannot create dossier {path}: {exc}", file=sys.stderr)
        return 2

    content = DOSSIER_TEMPLATE.replace("[TITLE]", title.strip() or "Untitled capability")
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
    except OSError as exc:
        print(f"error: cannot write dossier {path}: {exc}", file=sys.stderr)
        try:
            path.unlink(missing_ok=True)
        except OSError:
            pass
        return 2

    print(f"created dossier: {path}")
    return 0


def validate_dossier(path: Path) -> int:
    """Check dossier structure; this does not certify factual or security quality."""
    try:
        content = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"error: dossier not found: {path}", file=sys.stderr)
        return 2
    except (OSError, UnicodeError) as exc:
        print(f"error: cannot read dossier {path}: {exc}", file=sys.stderr)
        return 2

    missing = [section for section in REQUIRED_SECTIONS if section not in content]
    if missing:
        print("dossier validation failed; missing required sections:")
        for section in missing:
            print(f"- {section}")
        return 1
    print(f"dossier structure valid: {path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ocl",
        description="Create and validate Open Capability Lab research dossiers.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    new_parser = subparsers.add_parser("new-dossier", help="create a capability dossier")
    new_parser.add_argument("path", type=Path, help="output Markdown path")
    new_parser.add_argument("--title", default="Untitled capability", help="dossier title")

    validate_parser = subparsers.add_parser("validate-dossier", help="check required dossier sections")
    validate_parser.add_argument("path", type=Path, help="dossier Markdown path")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "new-dossier":
        return create_dossier(args.path, args.title)
    if args.command == "validate-dossier":
        return validate_dossier(args.path)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
