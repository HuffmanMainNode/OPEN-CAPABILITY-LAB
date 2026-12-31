# Cryptographic engineering standard

## Purpose

This policy governs cryptography used by this project and its downstream capability implementations. Cryptography is a security boundary, not a branding claim. A repository is not considered cryptographically hardened merely because it uses encryption or hashes.

## Mandatory design rules

1. **Start with a threat model.** State assets, adversaries, trust boundaries, attack surfaces, security goals, and residual risks before selecting primitives.
2. **Use established standards and maintained libraries.** Prefer current, widely reviewed constructions and platform cryptographic providers. Do not design custom ciphers, hashes, MACs, signature schemes, key exchange, or random-number generators.
3. **Use authenticated encryption** for confidentiality plus integrity. Select a suitable AEAD construction supported by a maintained library; document nonce/IV uniqueness requirements and enforce them.
4. **Use cryptographic hashes for integrity, not authenticity.** Pair hashes with signatures or authenticated channels when an attacker could replace both data and digest.
5. **Protect keys as lifecycle-managed assets.** Document generation, entropy source, storage, access, rotation, backup, revocation, compromise response, and destruction. Never commit keys, tokens, private certificates, or production secrets.
6. **Use secure randomness.** Use operating-system-backed cryptographic randomness through vetted libraries. Never use general-purpose PRNGs for secrets, keys, tokens, or nonces.
7. **Verify signatures and certificates correctly.** Define trusted roots, identity binding, algorithm constraints, expiry/revocation behavior, and failure handling. Fail closed on verification errors.
8. **Plan algorithm agility.** Record algorithm identifiers and parameters, version formats, migration paths, and deprecation triggers. Avoid bespoke or ambiguous serialization.
9. **Minimize exposure.** Avoid logging secrets, plaintext sensitive payloads, private keys, authentication headers, or unnecessary cryptographic metadata.
10. **Test adversarially.** Include tampering, malformed input, invalid signatures, wrong keys, replay, nonce misuse where testable, boundary cases, and downgrade attempts.

## Review checklist

- [ ] Security goals and threat model are documented.
- [ ] Primitive and parameter choices cite authoritative standards and current guidance.
- [ ] Library is maintained, supported, and version-controlled.
- [ ] Key generation and lifecycle are specified.
- [ ] Nonce/IV uniqueness and misuse behavior are specified where applicable.
- [ ] Authentication and integrity are verified before data is trusted.
- [ ] Error paths fail safely without leaking secrets.
- [ ] Negative, tampering, and interoperability tests exist.
- [ ] Format versioning and migration are documented.
- [ ] Dependencies and known advisories are reviewed.
- [ ] Independent review is recorded for high-impact cryptographic changes.

## When cryptography is not applicable

Record why cryptographic controls are not relevant to the capability. Do not add cryptography gratuitously: unnecessary cryptographic code increases attack surface and maintenance burden.

## Assurance boundary

This policy is an engineering requirement, not a certification. Compliance requires implementation evidence, tests, dependency review, and documented human review. A checklist alone does not establish security.
