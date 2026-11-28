"""Offline publication-plan validation and duplicate prevention."""

import importlib.util
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "publisher", Path(__file__).parents[2] / "scripts/publish_contribution_issues.py"
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_complete_independent_plans():
    entries = module.entries()
    assert len(entries) == 15
    assert len({entry["path"] for entry in entries}) == 15
    assert len({entry["milestone"] for entry in entries}) == 5
    assert all(len(entry["requirements"]) >= 8 for entry in entries)


def test_idempotent_match():
    entry = module.entries()[0]
    issue = dict(title=entry["title"], body=entry["marker"], number=123)
    assert module.matching_issue(entry, [issue]) == issue
    assert module.matching_issue(entry, []) is None
    with pytest.raises(ValueError, match="Ambiguous"):
        module.matching_issue(entry, [issue, dict(issue, number=124)])
