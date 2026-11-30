"""Rules the code applies to the AI's verdicts. The AI is never trusted with arithmetic.

Two rules, both only move a verdict towards "less sure":
  - length: a requirement with a clear word or page limit is compared with the counts computed by code.
    A draft that is clearly outside the limit becomes "missing", whatever the AI said.
  - unobservable: "read chapter 3", "study", "watch" and similar cannot be seen in a draft.
    They become "uncertain", never "missing" and never "met". An item that also asks for something
    visible ("read chapter 3 and answer the questions") is left to the AI.
"""
import re

WORDS = re.compile(r"(\d[\d,]*)\s*-?\s*words?\b", re.I)
PAGES = re.compile(r"(\d+)\s*-?\s*pages?\b", re.I)
UPPER = re.compile(r"\b(max(imum)?|no more than|at most|up to|not (more than|exceed)|under|limited to)\b", re.I)
LOWER = re.compile(r"\b(min(imum)?|at least|no (fewer|less) than|not (fewer|less) than)\b", re.I)
TOLERANCE = re.compile(r"(?:\+/-|±|plus or minus)\s*(\d+)\s*%")
PER_PART = re.compile(r"\b(each|per|every)\b", re.I)
EXCLUDING = re.compile(r"\b(excluding|except|without|not counting)\b", re.I)
UNOBSERVABLE = re.compile(r"^\W*(read|study|watch|attend)\b", re.I)
OBSERVABLE = re.compile(r"\b(answer|write|describe|explain|list|name|compare|model|create|implement|summari[sz]e|discuss|solve|draw|submit|upload|include)\b", re.I)
LEEWAY = 0.10  # titles, references and appendices make code counts a little too high


WINDOW = 60  # characters on each side: a merged item can hold other rules ("at least 6 sources", "10% per day")


def _around(text, match):
    return text[max(0, match.start() - WINDOW):match.end() + WINDOW]


def length_verdict(requirement, words, pages=None):
    """Return a note if the draft is clearly outside a word or page limit in the requirement, else None.

    Only the text right around the number is read, so other rules in the same item do not change the meaning.
    """
    m = WORDS.search(requirement)
    if m:
        near = _around(requirement, m)
        n = int(m.group(1).replace(",", ""))
        if n > 0 and not PER_PART.search(near) and not EXCLUDING.search(near):  # those limits cover part of the draft
            if UPPER.search(near):
                low, high = 0, n * (1 + LEEWAY)
            elif LOWER.search(near):
                low, high = n * (1 - LEEWAY), float("inf")
            else:
                t = TOLERANCE.search(near)
                tol = int(t.group(1)) / 100 if t else LEEWAY
                low, high = n * (1 - tol), n * (1 + tol)
            if words < low or words > high:
                return f"Counted by code: {words} words. The requirement asks for {n}."
    m = PAGES.search(requirement)
    if m and pages is not None:
        near = _around(requirement, m)
        n = int(m.group(1))
        if not PER_PART.search(near) and not EXCLUDING.search(near):
            if UPPER.search(near) and pages > n:
                return f"Counted by code: {pages} pages. The limit is {n}."
            if LOWER.search(near) and pages < n:
                return f"Counted by code: {pages} pages. The minimum is {n}."
    return None


def apply_code_rules(results, words, pages=None):
    out = []
    for r in results:
        r = dict(r)
        if UNOBSERVABLE.match(r["requirement"]) and not OBSERVABLE.search(r["requirement"]) and r["status"] != "uncertain":
            r.update(status="uncertain", evidence="", note="This cannot be seen in a draft, so you have to check it yourself.")
        else:
            note = length_verdict(r["requirement"], words, pages)
            if note and r["status"] != "missing":
                r.update(status="missing", evidence="", note=note)
        out.append(r)
    return out
