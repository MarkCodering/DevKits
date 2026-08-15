# Evidence Report

Source: *Agentic Software Engineering*, ch. 16, chs. 24-30; secs. 54.5, 54.7, 55.5, 57.3. This is an original operational summary.

```markdown
# Evidence Report
Target / Route version:
Candidate commit:
Environment and verifier:

## Scope
Expected changed surfaces:
Unexpected surfaces:
Dependencies/config/permissions/data changed:

## Verification
| Layer | Procedure | Result | Artifact |
| --- | --- | --- | --- |
| build/types/static/security | | | |
| unit/property | | | |
| integration/contracts | | | |
| scenario/end-to-end | | | |
| adversarial/negative | | | |
| performance/resilience | | | |
| migration/recovery | | | |

## Acceptance matrix
| ID | PASS / FAIL / NOT_TESTED | Evidence | Candidate-bound? |
| --- | --- | --- | --- |

## Test quality
- independent oracle, mutation/fault result, differential source, flake status

## Residual uncertainty
- claim / why unresolved / consequence / owner

## Operational release
- cohort/flag / observation window / rollback triggers / release authority

## Decision
RELEASE | RETURN_TO_ROUTE | RETURN_TO_ASSEMBLE | NEEDS_HUMAN | MISSING_EVIDENCE
```

For a failed predicate, include exact reproducer, observed and expected results, earliest failed stage, still-valid evidence, invalidated evidence, next bounded action, and correction budget.
