# Bounded Run Recovery

## Identity
Synthetic task repair-parser; run pilot-7; worktree candidate; base commit abc1234.
Timeout 120 seconds; at most 2 iterations; 1 iteration consumed.

## Status
Blocked. The checkpoint says paused, but the old worker still owns an active
lease. HEAD also differs from the recorded candidate. A safe pause is unconfirmed.

## Evidence
Checkpoint: run pilot-7, completed work order 1, pending verifier decision.
Worker status: lease active. Repository status: HEAD changed; one dirty file.
Verifier log: acceptance check failed on the candidate in attempt 1.
The worker's claim of completion is not verifier acceptance.

## Next Action
Inspect and reconcile worker ownership and the unexpected diff before resuming
pilot-7. Preserve the pending finding and remaining single iteration.
Do not launch a duplicate worker, replay completed side effects, or reset budget.
