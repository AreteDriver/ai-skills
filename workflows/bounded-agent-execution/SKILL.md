---
name: bounded-agent-execution
version: "1.0.0"
description: Run a scoped engineering task through a local or remote model harness with explicit authority, resource limits, independent verification, and recoverable pause/resume state.
type: workflow
category: general
phase: execution
lifecycle: experimental
---
# Bounded Agent Execution

## When to Use

Use this skill when:
- Running an engineering work order through a model harness
- Recovering a paused or interrupted agent run
- Qualifying a local worker before allowing repository changes

For ordinary direct edits, use the project's normal development workflow. This skill does not require additional agents or a particular harness.

## WHY

A model response, a finished subprocess, and an accepted patch are different events.
Make one useful workflow dependable before increasing parallelism or autonomy.

## WHAT

1. Establish the checkout, executable, work order, and execution authority.
2. Run within declared file, resource, and side-effect boundaries.
3. Verify the actual diff and acceptance evidence.
4. Record a terminal result or a recoverable checkpoint.

## HOW

### Establish a work order

Record the repository and worktree, branch, base commit, task ID, objective,
allowed files, acceptance command, and prohibited side effects. Inspect existing
changes before execution; preserve unrelated work.

Record the actual model/provider, runtime executable/version, context limit,
timeout, and retry/iteration budget. Obtain these from configuration and help
output rather than copying values from another host. Reserve context for output;
select relevant source ranges instead of dumping the repository.

Separate coordination, execution, and verification authority. A worker may propose
changes; it cannot grant itself broader paths, reset its budget, approve its own
result, or turn a deliberation vote into user authorization. Preserve authorization
already given for the task.

### Qualify and execute

Reuse installed tooling after identifying which source its executable imports.
For an unfamiliar worker, begin with a read-only synthetic task, then a small
reversible patch in an isolated worktree. These trials establish only the tested
capabilities; a passing diagnostic is insufficient evidence of end-to-end operation.

Use the harness's supported isolation and allowlist controls. Record whether
network and filesystem restrictions are actually enforced or merely requested in
a prompt. If required isolation is unavailable, stop before executing outside the
available boundary and report the limitation.

Track task/run IDs, worker ownership, log and checkpoint locations, heartbeat or
last progress, elapsed time, and remaining budget. Monitor recorded state before
starting another worker. Slow generation alone is not proof of a hung process.

### Verify the candidate

Inspect changed paths and the complete diff against the recorded base. Run the
acceptance checks against the candidate, keeping the worker's claims separate
from verifier evidence. A successful command exit does not prove the objective
was met; missing evidence is incomplete.

When verification fails, permit iteration only within the original authorization
and remaining budget. Record the finding and the next bounded action. Stop on
repeated equivalent failure, exhausted budget, unavailable required evidence, or
a request to expand authority. Never loop indefinitely on the same failure.

### Pause and resume

Request a pause at a work-order boundary where possible. Confirm that the worker
has stopped or relinquished its lease before claiming a safe pause. If quiescence
cannot be confirmed, report the run as interrupted or unknown.

Preserve the run/task ID, base and candidate commit or diff, completed work order,
pending verifier decision, next action, budget consumed, worker/lease status, and
checkpoint/log paths. Do not label a partially written artifact accepted.

Before resuming, compare checkout identity, HEAD, dirty files, checkpoint version,
and worker ownership with the saved state. Inspect any drift and reconcile partial
effects before execution. Continue the same pending work when supported; do not
replay completed side effects or launch a duplicate worker. An ITERATE decision
carries its specific verification finding into the next attempt and consumes the
remaining budget. A reboot is a recovery test, not a fresh authorization window.

## Output

Report status as accepted, needs-iteration, paused, blocked, or failed.
Include task identity, candidate identity, evidence paths and results, enforcement
limitations, consumed budget, and the exact next action. Say whether code was
proposed, applied, verified, committed, or merged; these are separate states.

See [examples/golden-001.md](examples/golden-001.md) for an interrupted-run example.
