"""
Agent environment: verified facts about Code Smells (M. Fowler).
Deterministic code without LLM.
Sources: Martin Fowler, "Refactoring: Improving the Design of Existing Code" (2nd Edition, 2018).
"""

CODE_SMELLS: dict[str, str] = {
    "duplicated-code": (
        "Duplicated Code: identical or very similar code exists in more than one location. "
        "Refactoring: Extract Method, Pull Up Method, Form Template Method."
    ),
    "long-method": (
        "Long Method: a method, function, or procedure that has grown too large. "
        "Refactoring: Extract Method, Replace Temp with Query, Decompose Conditional."
    ),
    "large-class": (
        "Large Class (God Class): a class that does too much and has too many instance variables/methods. "
        "Refactoring: Extract Class, Extract Subclass, Extract Interface."
    ),
    "feature-envy": (
        "Feature Envy: a method that seems more interested in a class other than the one it is in. "
        "Refactoring: Move Method, Move Field."
    ),
    "shotgun-surgery": (
        "Shotgun Surgery: every time you make a change, you have to make a lot of little changes to a lot of different classes. "
        "Refactoring: Move Method, Move Field, Inline Class."
    ),
    "data-clumps": (
        "Data Clumps: the same three or four data items appear together in multiple places. "
        "Refactoring: Extract Class, Introduce Parameter Object, Preserve Whole Object."
    ),
    "primitive-obsession": (
        "Primitive Obsession: using primitive data types (like strings or ints) to represent domain ideas (like phone numbers or money). "
        "Refactoring: Replace Primitive with Object, Introduce Parameter Object."
    ),
}

NOT_FOUND = "NOT_FOUND"


def normalize_name(name: str) -> str:
    """Normalizes 'Long Method', 'long_method', ' LONG-METHOD ' to 'long-method'."""
    return name.strip().lower().replace(" ", "-").replace("_", "-")


def lookup_code_smell(name: str) -> str:
    """
    Return verified information about a specific code smell.
    Use it when the user asks about a specific code smell (e.g., duplicated code, feature envy).

    Args:
        name: identifier of the code smell, e.g., "long-method" or "feature envy".

    Returns:
        "<id>: <description>" or a line starting with NOT_FOUND.
    """
    key = normalize_name(name)
    if key not in CODE_SMELLS:
        return f"{NOT_FOUND}: no verified information about '{name}'."
    return f"{key}: {CODE_SMELLS[key]}"


def suggest_refactoring(smell_name: str) -> str:
    """
    Return the primary refactoring techniques for a specific code smell.
    Use it when the user asks how to fix or refactor a specific code smell.

    Args:
        smell_name: identifier of the code smell.

    Returns:
        Refactoring suggestions or NOT_FOUND message.
    """
    key = normalize_name(smell_name)
    if key not in CODE_SMELLS:
        return f"{NOT_FOUND}: no verified information about '{smell_name}'."

    # Extract the "Refactoring:" part from the description
    description = CODE_SMELLS[key]
    refactoring_part = description.split("Refactoring: ")[1]
    return f"Recommended refactorings for '{key}': {refactoring_part}"
