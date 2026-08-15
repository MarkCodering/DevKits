---
name: apply-delivery-playbook
description: "Select and apply a TRACE delivery playbook for a feature, bug fix, refactor, database migration, API integration, frontend/UX change, infrastructure/DevOps change, or AI/model-backed feature. Use when task type changes the required predicates, sequencing, evidence, rollout, or recovery controls."
---

# Apply Delivery Playbook

Start from a Target Contract and select the dominant task class. Combine playbooks when a change spans classes, but keep separate risk controls and proof obligations visible.

## Apply universal controls

- Define user or operational state change before implementation.
- Characterize existing behavior before changing it.
- Separate interfaces and proof from implementation detail.
- Use bounded issue contracts and smallest useful checks.
- Require independent outcome and operational evidence according to risk.
- Design recovery before irreversible execution.

## Select the variant

Read [references/delivery-playbooks.md](references/delivery-playbooks.md), then apply the matching row:

- feature -> visible end-to-end outcome and discoverability;
- bug -> proof-first reproducer and regression evidence;
- refactor -> preserved behavior, mechanical/semantic separation, differential proof;
- database -> expand/migrate/contract, scale rehearsal, checkpointed backfill, tested recovery;
- API/integration -> contract fixtures, idempotency, retry/partial failure, external evidence;
- frontend/UX -> state matrix, accessibility, responsive/visual/browser evidence;
- infrastructure -> plan-before-apply, environment isolation, drift, protected authority;
- AI/model feature -> separate model from system quality, frozen evals, statistical predicates, fallback.

## Output

Return the chosen variant, added Target clauses, Route nodes, proof matrix, special authority gates, rollout shape, and recovery predicate. Route ambiguous product meaning back to the Target owner.
