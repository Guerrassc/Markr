"""Progress, deadline and next-action logic. Plain code, no AI, no database."""
from datetime import date

STATES = ("met", "manual", "missing", "uncertain", "unchecked")


def effective_rows(requirements, check):
    """Pair each requirement with its state after the latest check.

    State is "manual" when the student ticked it as verified and the check did not
    already say "met"; "unchecked" when there is no check yet.
    """
    results = check["results"] if check else []
    rows = []
    for i, req in enumerate(requirements):
        res = results[i] if i < len(results) else None
        if res and res["status"] == "met":
            state = "met"
        elif req.get("manual_done"):
            state = "manual"
        elif res:
            state = res["status"]
        else:
            state = "unchecked"
        rows.append({**req, "state": state,
                     "evidence": res["evidence"] if res else "",
                     "note": res["note"] if res else ""})
    return rows


def summarize(requirements, check):
    counts = {s: 0 for s in STATES}
    for row in effective_rows(requirements, check):
        counts[row["state"]] += 1
    total = len(requirements)
    done = counts["met"] + counts["manual"]
    return {"total": total, "done": done, "counts": counts,
            "percent": round(100 * done / total) if total else 0,
            "has_check": check is not None}


def deadline_info(deadline, today=None):
    """Return (label, level). level is one of none, overdue, urgent, soon, ok."""
    if not deadline:
        return "No deadline set", "none"
    today = today or date.today()
    days = (date.fromisoformat(deadline) - today).days
    if days < 0:
        return f"Overdue by {-days} day{'s' if days != -1 else ''}", "overdue"
    if days == 0:
        return "Due today", "urgent"
    if days == 1:
        return "Due tomorrow", "urgent"
    if days <= 3:
        return f"Due in {days} days", "urgent"
    if days <= 7:
        return f"Due in {days} days", "soon"
    return f"Due in {days} days", "ok"


def next_action(summary):
    """One sentence telling the student what to do next."""
    if summary["total"] == 0:
        return "Extract the requirements from the brief."
    if not summary["has_check"]:
        return "Upload a draft to check it against the checklist."
    c = summary["counts"]
    if c["missing"]:
        return f"Fix {c['missing']} missing requirement{'s' if c['missing'] != 1 else ''}, then check again."
    if c["uncertain"]:
        return (f"Verify {c['uncertain']} uncertain item{'s' if c['uncertain'] != 1 else ''} "
                "yourself and tick them off.")
    return "Everything is covered. Read the brief once more, then submit."


def sort_key(assignment, summary, today=None):
    """Finished work last, then nearest deadline first, no deadline after dated ones."""
    finished = summary["total"] > 0 and summary["done"] == summary["total"]
    deadline = assignment["deadline"] or "9999-12-31"
    return (finished, deadline, assignment["id"])
