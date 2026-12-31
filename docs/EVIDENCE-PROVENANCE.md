# Evidence provenance data pack

## Purpose

Research claims must be traceable to lawful, reviewable sources. A URL alone is not sufficient provenance.

## Minimum evidence record

Each source record should contain:

| Field | Meaning |
|---|---|
| Evidence ID | Stable identifier, e.g. EVD-0001 |
| URI | Canonical source location |
| Publisher / author | Responsible organization or person |
| Source type | Standard, official documentation, paper, permitted API, test result, etc. |
| Publication date | Date stated by the source, if available |
| Accessed date | Date the team accessed it |
| Claim supported | Specific statement this source supports |
| Rights / authorization | License, terms, permission basis, or public-access status |
| Integrity reference | Optional digest of a lawfully retained artifact |
| Reviewer | Person who checked relevance and provenance |
| Confidence | High, medium, low, with rationale |
| Limitations | Known gaps, conflicts, and assumptions |

## Integrity and authenticity

A digest can help detect accidental or unauthorized changes to a retained artifact, but it does not prove who published the artifact or whether the source was truthful. Where authenticity matters, preserve trusted publisher identity, signed releases, certificate validation details, or independent corroboration.

Do not collect credentials, private records, personal data, confidential materials, leaked source, or artifacts obtained through unauthorized access. Do not archive content when its license or terms prohibit it. Store only the minimum necessary material and prefer linking to the authoritative source.

## Claim discipline

Separate direct observations, source-backed claims, hypotheses, and unknowns. Record contradictions rather than choosing a convenient source. If a source changes or disappears, note the access date and preserve only materials that may lawfully be retained.

## Example record

- Evidence ID: EVD-0001
- URI: [authoritative source URI]
- Publisher / author: [publisher]
- Source type: [standard / documentation / paper / test]
- Publication date: [YYYY-MM-DD or unknown]
- Accessed date: [YYYY-MM-DD]
- Claim supported: [one narrow claim]
- Rights / authorization: [license or access basis]
- Integrity reference: [algorithm and digest, if applicable]
- Reviewer: [name]
- Confidence: [high / medium / low + rationale]
- Limitations: [known caveats]
