class DecisionError(Exception):
    """Model's decision cannot be executed: invalid JSON, unknown action, or wrong arguments."""
    pass