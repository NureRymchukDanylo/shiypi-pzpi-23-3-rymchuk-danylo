from agent.environment import NOT_FOUND, lookup_code_smell, suggest_refactoring


def test_existing_smell():
    assert lookup_code_smell("long-method").startswith("long-method:")


def test_name_is_normalized():
    assert lookup_code_smell("  Feature Envy ").startswith("feature-envy:")


def test_unknown_smell():
    assert lookup_code_smell("magic-number").startswith(NOT_FOUND)


def test_suggest_refactoring():
    result = suggest_refactoring("duplicated code")
    assert "Extract Method" in result


def test_suggest_refactoring_unknown():
    assert suggest_refactoring("nonexistent").startswith(NOT_FOUND)