"""Small, dependency-free CLI for capability research records."""

from __future__ import annotations

import argparse
import re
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

[List public documentation, published research, specifications, permitted APIs, and authorized test results. Include URLs and access dates.]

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

## 9. Validation plan

[Define reproducible functional tests, edge cases, and acceptance criteria.]

## 10. Benchmark plan

[Define baseline, environment, workload, measurements, and repeatability requirements.]

## 11. Deployment and resource requirements

[Document Linux distribution, runtime, dependencies, hardware, storage, network, and estimated resource use.]

## 12. Risks, limitations, and unresolved questions

[Be explicit about uncertainty and limitations.]

## 13. Decision and next actions

[Proceed, revise, pause, or close—with rationale.]
"""

REQUIRED_SECTIONS = (
    "## 1. Problem and intended beneficiaries",
    "## 2. Capability under investigation",
    "## 3. Public and authorized evidence",
    "## 6. Legal, licensing, privacy, and safety review",
    "## 7. Observable behavior and capability contract",
    "## 9. Validation plan",
    "## 10. Benchmark plan",
    "## 13. Decision and next actions",
)


def create_dossier(path: Path, title: str) -> int:
    if path.exists():
        print(f"error: refusing to overwrite existing file: {path}", file=sys.stderr)
        return 2
    path.parent.mkdir(parents=True, exist_ok=True)
    content = DOSSIER_TEMPLATE.replace("[TITLE]", title.strip() or "Untitled capability")
    path.write_text(content, encoding="utf-8")
    print(f"created dossier: {path}")
    return 0


def validate_dossier(path: Path) -> int:
    if not path.is_file():
        print(f"error: dossier not found: {path}", file=sys.stderr)
        return 2
    content = path.read_text(encoding="utf-8")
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
