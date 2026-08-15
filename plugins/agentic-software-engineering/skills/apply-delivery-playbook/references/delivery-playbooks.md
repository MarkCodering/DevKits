# Delivery playbooks

Source: *Agentic Software Engineering*, chs. 31-38 and casebook chs. 46-52. This is an original operational summary.

| Class | Sequence | Required evidence | Frequent failure |
| --- | --- | --- | --- |
| Feature | outcome -> interface/state design -> vertical slice -> integration -> visible scenario -> staged release | acceptance matrix, protected behavior, discoverability, end-to-end outcome | hidden scaffolding or deliverables without user outcome |
| Bug | reproducer -> characterize -> competing hypotheses -> smallest fix -> negative/regression proof | failing-before/passing-after reproducer, root-cause boundary, adjacent negative cases | symptom patch or non-reproducible closure |
| Refactor | characterize -> freeze invariants -> separate mechanical and semantic slices -> differential verification | before/after equivalence, architecture predicates, narrow slices | behavior change disguised as cleanup |
| Database | expand -> deploy compatible code -> checkpointed migrate/backfill -> verify -> contract | representative-scale rehearsal, lock/latency, old/new compatibility, recovery/forward repair | destructive SQL improvised by agent or rollback assumed |
| API | freeze contract/fixtures -> anti-corruption boundary -> idempotent implementation -> failure tests -> staged rollout | schema/contract, retry/duplicate/timeout/partial failure, provider sandbox or recorded evidence | undocumented external assumptions |
| Frontend | design/state matrix -> implement states -> accessibility -> responsive/visual -> browser scenario | empty/loading/error/success/permission states, keyboard/screen reader, screenshot or browser evidence | typecheck claimed as visual proof |
| Infrastructure | read/plan -> review diff -> isolated apply -> observe -> reconcile drift | plan artifact, policy/security checks, environment proof, rollback/disable | coding agent owns broad production apply |
| AI feature | define product outcome -> freeze representative eval -> separate model/system layers -> statistical comparison -> fallback/canary | quality distribution, safety/abstention, latency/cost, deterministic system checks, production drift | demo examples or public leaderboard treated as product proof |

For mixed tasks, use the highest consequence control and retain each class's specialized evidence.
