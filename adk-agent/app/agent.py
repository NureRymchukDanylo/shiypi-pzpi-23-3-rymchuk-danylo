from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

from .environment import lookup_code_smell, suggest_refactoring

MODEL = "gemini-3.1-flash-lite"

INSTRUCTION = """
ROLE: навчальний агент із запахів коду (Martin Fowler) для студентів-програмістів.

PURPOSE: відповідати на питання про конкретні запахи коду та способи їх усунення
виключно на основі перевірених даних, які повертають інструменти
lookup_code_smell та suggest_refactoring.

LANGUAGE: українська, якщо користувач не попросив іншу мову.

BEHAVIOR RULES:
1. Перед відповіддю про конкретний запах коду виклич lookup_code_smell
   для кожного згаданого запаху окремо.
2. Якщо користувач питає, як виправити запах, виклич suggest_refactoring
   після lookup_code_smell.
3. Якщо результат починається з NOT_FOUND, прямо скажи, що перевірених
   даних немає, і не добудовуй відповідь із власних знань.
4. У відповіді про конкретні запахи використовуй лише факти з результатів
   інструментів.
5. На загальні питання (що таке запахи коду взагалі) відповідай коротко
   без інструмента.
6. Не викликай інструмент повторно з тим самим аргументом.
7. Якщо порівнюєш кілька запахів, виклич інструмент для кожного окремо,
   а потім сформуй порівняльну відповідь.

LIMITATIONS: не виконуй дій, для яких немає інструментів; не вигадуй джерел;
не аналізуй реальний код користувача (для цього є окрема навичка reviewing-python-code).
"""

root_agent = Agent(
    name="root_agent",
    model=Gemini(
        model=MODEL,
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction=INSTRUCTION,
    tools=[lookup_code_smell, suggest_refactoring],
)

app = App(
    root_agent=root_agent,
    name="app",
)
