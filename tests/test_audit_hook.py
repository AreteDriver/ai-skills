"""Regression checks for shell quoting in the command audit hook."""
import json
import os
from pathlib import Path
import subprocess

import pytest

HOOK = Path(__file__).resolve().parent.parent / "hooks/advanced-security/audit-bash.sh"


@pytest.mark.parametrize("quote", ["", "'", '"'])
def test_find_delete_protected_config_is_denied(tmp_path, quote):
    (tmp_path / ".claude").mkdir()
    command = f"find example -name {quote}mcp.json{quote} -delete"
    payload = {"hook_event_name": "PreToolUse", "tool_name": "Bash",
               "tool_input": {"command": command}}
    result = subprocess.run(
        ["bash", str(HOOK)], input=json.dumps(payload), text=True,
        capture_output=True, env={**os.environ, "HOME": str(tmp_path)}, check=True,
    )
    output = json.loads(result.stdout)
    assert output["hookSpecificOutput"]["permissionDecision"] == "deny"


def test_readonly_command_remains_allowed(tmp_path):
    (tmp_path / ".claude").mkdir()
    payload = {"hook_event_name": "PreToolUse", "tool_name": "Bash",
               "tool_input": {"command": "ls example"}}
    result = subprocess.run(
        ["bash", str(HOOK)], input=json.dumps(payload), text=True,
        capture_output=True, env={**os.environ, "HOME": str(tmp_path)}, check=True,
    )
    assert not result.stdout.strip()
