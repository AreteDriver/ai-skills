---
name: test
version: "1.1.0"
description: Run project tests with reproducible command, checkout, collection, failure, rerun, and coverage evidence. Use for focused pytest verification or test-result reporting.
lifecycle: experimental
---
# Test

## When to Use

Use this skill when:
- Running a focused test selection or project verification suite
- Investigating failed, flaky, or unexpectedly uncollected pytest tests
- Reporting what a candidate commit has actually passed

## Establish the test target

Read project instructions and test configuration. Identify the repository,
worktree, branch, commit, dirty changes, interpreter/environment, and required
services. Use the project's configured test runner; do not assume a src layout,
install dependencies, or enable coverage plugins without checking the environment.

Choose checks proportional to the change and run required project gates.
Do not imply that a focused run verifies the full suite.

## Collect before interpreting

For exact pytest selection, use the node IDs produced by collection, including
class names and parameter IDs. Preserve IDs as separate arguments; quote shell
metacharacters such as brackets. A function name or line range is not necessarily
an executable node ID.

For example, after inspecting repository configuration:

```bash
python -m pytest --collect-only -q tests/test_parser.py
python -m pytest 'tests/test_parser.py::TestParser::test_parse[empty]' -q
```

A missing node ID, collection/import error, zero collected tests, or interrupted
run is not a passing test. Record it separately from assertion failures and fix
the selection or environment before drawing a correctness conclusion.

## Preserve attempt history

Capture the exact command, exit status, selected and collected counts, outcomes,
elapsed time, and log location. Preserve the first failure before rerunning.
Keep each rerun's result and reason; a later pass does not erase the failure.

Use bounded reruns to investigate an intermittent failure. Do not rerun until
green or call a test stable because one retry passed. Describe observed flakiness
and any unresolved cause. Cached last-failed selection can omit tests, so record
its scope and do not substitute it for the required acceptance selection.

## Report evidence

State:
- Checkout/commit and whether uncommitted changes were included
- Command, environment, and selection scope
- Collected, passed, failed, skipped, xfailed, and rerun outcomes when available
- Collection errors, timeouts, missing services, or other incomplete evidence
- Coverage scope and measurement only when actually collected
- What the result establishes and what remains unverified

Never invent counts or combine results from different commits into one green
baseline. A mocked or synthetic trial establishes only the exercised behavior.
For a failure, give the exact executable node ID and next diagnostic action.

See [examples/golden-001.md](examples/golden-001.md) for a rerun report.
