from agent.loop import run_agent

def endless(goal, observations, step, max_steps):
    """Модель, яка ніколи не обирає finish — зациклюється."""
    return {
        "action": "lookup_code_smell",
        "arguments": {"name": "long-method"},
        "decision_summary": "Keep searching."
    }

if __name__ == "__main__":
    state = run_agent("Зациклитися навмисно", decide=endless, max_steps=4)
    print(f"\n[Результат] stop_reason: {state.stop_reason}")
    print(f"[Результат] steps: {state.step}")
    print(f"[Результат] final_answer: {state.final_answer}")