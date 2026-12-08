import pytest

from agent.errors import DecisionError
from agent.validator import validate_decision


def test_valid_lookup():
    validate_decision({
        "action": "lookup_code_smell",
        "arguments": {"name": "long-method"},
    })


def test_valid_refactoring():
    validate_decision({
        "action": "suggest_refactoring",
        "arguments": {"smell_name": "feature-envy"},
    })


@pytest.mark.parametrize("decision", [
    {"action": "delete_files", "arguments": {}},  # not in whitelist
    {"action": "lookup_code_smell", "arguments": {}},  # missing argument
    {"action": "lookup_code_smell", "arguments": {"name": 42}},  # wrong type
    {"action": "finish"},  # no 'arguments' key
])
def test_invalid_decisions(decision):
    with pytest.raises(DecisionError):
        validate_decision(decision)