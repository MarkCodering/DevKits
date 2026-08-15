# Adoption program

Source: *Agentic Software Engineering*, ch. 4, chs. 42-45, 58-60. This is an original operational summary.

## First 30 days

| Week | Focus | Exit evidence |
| --- | --- | --- |
| 1 | Make work testable | Target template used; critical criteria have sensors; baseline metrics captured. |
| 2 | Bound agency | Issue contracts, budgets, typed stops, permissions, and human gates operate on pilot tasks. |
| 3 | Compress and isolate | Context Capsules and isolated branches/worktrees/environments support clean handoffs and limited fan-out. |
| 4 | Instrument and automate | Evidence reports, internal eval tasks, review queue, correction, and release outcomes are measured. |

## Days 31-90

- **31-45:** improve executable repository truth, local instructions, feedback ladder, and error/tool quality.
- **46-60:** calibrate models and tools against frozen and rotating internal evals; define escalation and degraded-authority fallback.
- **61-75:** introduce DAG control plane, leases, idempotency, fan-in ownership, and queue backpressure.
- **76-90:** encode release, exception, evidence-lineage, canary, recovery, and risk-adjusted autonomy policy.

## Metric guardrails

- Segment by risk and task type.
- Prefer accepted output and review cost over raw activity.
- Pair throughput with escapes, rollback, and residual uncertainty.
- Treat public benchmarks as one evidence source, not local production proof.
- Change autonomy only after capability evidence and consequence/reversibility are evaluated together.
