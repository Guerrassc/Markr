import os, time, random, requests
from pathlib import Path


class LLMUnavailable(Exception):
    pass


class LLMNotConfigured(Exception):
    pass


TIMEOUT = 45
ATTEMPTS = 3


def worst_case_seconds(timeout=TIMEOUT, attempts=ATTEMPTS):
    """Longest a failing call can take: every attempt times out, plus the waits between."""
    waits = sum(2 ** a + 1 for a in range(1, attempts))
    return attempts * timeout + waits


RETRY_STATUS = {429, 500, 502, 503, 504}


def load_env():
    f = Path(__file__).parent.parent / ".env"
    if f.exists():
        for line in f.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


load_env()


def ask_gemini(system, user, timeout=TIMEOUT, attempts=ATTEMPTS, on_attempt=None):
    """on_attempt(n, attempts, last_error) is called before each try, so the UI can show progress."""
    for key in ("GEMINI_API_KEY", "MARKR_MODEL_SMALL"):
        if not os.environ.get(key):
            raise LLMNotConfigured(f"{key} is missing in .env")
    model = os.environ["MARKR_MODEL_SMALL"]
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    headers = {"x-goog-api-key": os.environ["GEMINI_API_KEY"],
               "content-type": "application/json"}
    body = {
        "systemInstruction": {"parts": [{"text": system}]},
        "contents": [{"role": "user", "parts": [{"text": user}]}],
        "generationConfig": {"maxOutputTokens": 4000, "temperature": 0,
                             "responseMimeType": "application/json"},
    }
    last_error = "unknown error"
    for attempt in range(1, attempts + 1):
        if on_attempt:
            on_attempt(attempt, attempts, last_error if attempt > 1 else None)
        try:
            r = requests.post(url, headers=headers, json=body, timeout=timeout)
            if r.status_code in RETRY_STATUS:
                last_error = f"HTTP {r.status_code}"
            else:
                r.raise_for_status()
                parts = (r.json().get("candidates") or [{}])[0].get("content", {}).get("parts", [])
                text = "".join(p.get("text", "") for p in parts)
                if text:
                    return text
                last_error = "empty response"
        except (requests.Timeout, requests.ConnectionError) as e:
            last_error = type(e).__name__
        if attempt < attempts:
            time.sleep(2 ** attempt + random.uniform(0, 1))
    raise LLMUnavailable(f"No answer after {attempts} attempts ({last_error})")