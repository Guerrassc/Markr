import json
from pathlib import Path

from markr.llm import ask_gemini
from markr.validate import validate_requirements

PROMPT = Path(__file__).parent.parent / "prompts" / "extract_requirements_v2.txt"


def parse_json_list(text):
    start, end = text.find("["), text.rfind("]")
    if start == -1 or end == -1:
        raise ValueError("The AI answer was not a list")
    return json.loads(text[start:end + 1])


MIN_WORDS_FOR_NONEMPTY = 40


def extract_requirements(brief, on_attempt=None, prompt_path=None, model=None, stats=None, reask=True):
    """Ask the AI for the requirements and check them against the brief.

    With reask=True, an answer that is not valid JSON, or an empty list for a brief
    of 40 words or more, is asked for once more before giving up.
    """
    system = Path(prompt_path or PROMPT).read_text(encoding="utf-8")
    tries = 2 if reask else 1
    result = None
    for n in range(1, tries + 1):
        text = ask_gemini(system, brief, on_attempt=on_attempt, model=model, stats=stats)
        try:
            result = validate_requirements(parse_json_list(text), brief)
        except ValueError:  # includes json.JSONDecodeError
            if n == tries:
                raise
            continue
        if result[0] or len(brief.split()) < MIN_WORDS_FOR_NONEMPTY:
            break
    return result