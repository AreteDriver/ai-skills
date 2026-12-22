# Test Evidence

## Target
Synthetic checkout candidate, commit abc1234, clean working tree.
Python project environment; configured pytest runner.

## Attempts
Collection selected 1 test:
`tests/test_parser.py::TestParser::test_parse[empty]`.

Command: `python -m pytest 'tests/test_parser.py::TestParser::test_parse[empty]' -q`.
Attempt 1: exit 1, collected 1, failed 1. Log: attempt-1.log.
Attempt 2: same commit and selection, exit 0, collected 1, passed 1.
Log: attempt-2.log. Rerun reason: investigate an intermittent assertion failure.

## Finding
Observed intermittent failure; cause unresolved. The later pass does not erase
attempt 1. Coverage was not collected. The full suite remains unverified.

## Next Action
Inspect the failing assertion and fixture state for the exact collected node ID
before declaring this candidate stable.
