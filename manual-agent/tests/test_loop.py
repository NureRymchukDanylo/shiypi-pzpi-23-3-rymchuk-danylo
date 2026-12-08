"""Tests of the loop without API calls: the decision function is replaced by a script."""

from agent.loop import run_agent


def scripted(decisions):
    queue = iter(decisions)

    def decide(goal, observations, step, max_steps):
        return next(queue)

    return decide


def test_lookup_then_finish():
    decide = scripted([
        {"action": "lookup_code_smell", "arguments": {"name": "long-method"},
         "decision_summary": "Need verified data about long method."},
        {"action": "finish", "arguments": {"answer": "Long Method is..."},
         "decision_summary": "Data is sufficient."},
    ])
    state = run_agent("Що таке Long Method?", decide=decide)
    assert state.stop_reason == "finish"
    assert state.llm_calls == 2
    assert state.observations[0].startswith("long-method:")


def test_stops_at_max_steps():
    def endless(goal, observations, step, max_steps):
        return {"action": "lookup_code_smell", "arguments": {"name": "scrum"}}

    state = run_agent("Loop forever", decide=endless, max_steps=3)
    assert state.stop_reason == "max_steps"
    assert state.step == 3


def test_invalid_action_becomes_observation():
    decide = scripted([
        {"action": "rm_rf", "arguments": {}},
        {"action": "finish", "arguments": {"answer": "ok"}},
    ])
    state = run_agent("Test", decide=decide)
    assert state.observations[0].startswith("ERROR: unknown action")
    assert state.stop_reason == "finish"


def test_two_actions_sequence():
    decide = scripted([
        {"action": "lookup_code_smell", "arguments": {"name": "feature-envy"},
         "decision_summary": "Need info about feature envy."},
        {"action": "suggest_refactoring", "arguments": {"smell_name": "feature-envy"},
         "decision_summary": "Now need refactorings."},
        {"action": "finish", "arguments": {"answer": "Feature Envy ..."},
         "decision_summary": "Done."},
    ])
    state = run_agent("Порівняй Feature Envy і як його виправити", decide=decide)
    assert state.stop_reason == "finish"
    assert state.llm_calls == 3
    assert any("feature-envy:" in obs for obs in state.observations)
    assert any("Recommended refactorings" in obs for obs in state.observations)