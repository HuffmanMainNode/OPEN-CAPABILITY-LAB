# Security assurance and release gates

## Security lifecycle

Every capability follows a documented lifecycle: scope, threat model, design review, implementation, automated testing, dependency review, adversarial testing, release review, and post-release response.

## Required evidence pack

Each project dossier and implementation should provide:

- System context, data-flow description, assets, trust boundaries, and attack surface.
- Threat model with attacker capabilities, abuse cases, mitigations, and residual risk.
- Secure configuration defaults and explicit deployment assumptions.
- Dependency inventory, version constraints, license review, and vulnerability review record.
- Test plan covering normal, malformed, boundary, unauthorized, and failure paths.
- Reproducible commands, environment details, fixtures, expected outputs, and observed results.
- Cryptographic design record where cryptography is relevant.
- Data classification, retention, privacy, deletion, and provenance rules.
- Security contact, disclosure procedure, supported versions, and response process.

## Release gates

A release is blocked when any of the following applies:

- A known critical or high-severity defect is unresolved.
- A test or required security check fails.
- A secret or sensitive data exposure is unresolved.
- A cryptographic design has an unresolved critical flaw or undocumented key/nonce lifecycle.
- The build cannot be reproduced from documented instructions.
- License, provenance, authorization, or safety status is unclear for material included in the release.
- Public claims exceed what the implementation and evidence demonstrate.

Medium and low findings must be triaged, assigned, and disclosed in the risk register. Exceptions require a written rationale, owner, mitigation, and expiry; they must not be silently waived.

## Failure handling

1. Preserve the failing command, logs, environment, and reproduction steps without publishing secrets.
2. Classify severity and scope.
3. Create a tracked issue or defect record.
4. Fix the root cause rather than masking the symptom.
5. Add a regression test where feasible.
6. Rerun the failed check and relevant neighboring checks.
7. Run the full required suite before changing status to verified.
8. Record the commit, run URL, result, and any remaining limitations.

A green CI badge is evidence only for the checks that actually ran. It is not a general security certification.

## Supply-chain controls

Use minimal dependencies, pin or constrain versions deliberately, review licenses and advisories, protect release credentials, restrict workflow permissions, and prefer immutable action references for high-assurance release workflows. Publish artifact hashes and provenance information where supported.
