---
name: govern-agentic-release
description: "Build and evaluate an evidence-first merge and release decision with risk-tiered authority, supply-chain checks, canary or flag strategy, service predicates, observation window, rollback or forward-repair triggers, tested recovery, and evidence lineage. Use before merging or releasing agent-produced changes, especially Yellow or Red risk work."
---

# Govern Agentic Release

Merge is not release. Agents may operate authorized release steps; humans retain product meaning, risk acceptance, exception, and release authority according to policy.

## Assemble the decision packet

1. Pin Target, Route, candidate, environment, evidence report, dependency set, and reviewer identities.
2. Verify the pull request explains intent, scope, acceptance mapping, exact checks, uncertainty, rollout, and recovery.
3. Review secrets, privileges, dependency provenance, build inputs, generated artifacts, repository prompt injection, and external tool authority.
4. Choose direct, flag, canary, shadow, or phased rollout based on consequence, reversibility, and evidence maturity.
5. Define service and user-outcome predicates, observation window, cohort, owner, and hard rollback/disable triggers.
6. Test rollback, forward repair, or disable behavior against representative state.
7. Bind the final evidence to the final candidate; rerun invalidated checks after any change.

Use [references/release-gates.md](references/release-gates.md) for the decision and Red-risk gates.

## Decide

Return `RELEASE`, `HOLD_MISSING_EVIDENCE`, `RETURN_TO_ROUTE`, `RETURN_TO_ASSEMBLE`, or `NEEDS_HUMAN`. Do not accept “CI green,” “we can revert,” or a human rubber stamp as sufficient release evidence.
