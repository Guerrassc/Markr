from datetime import date
from markr.progress import effective_rows, summarize, deadline_info, next_action, sort_key

reqs = [{"requirement": f"R{i}", "manual_done": False} for i in range(4)]
check = {"results": [
    {"status": "met", "evidence": "x", "note": ""},
    {"status": "missing", "evidence": "", "note": ""},
    {"status": "uncertain", "evidence": "", "note": ""},
    {"status": "uncertain", "evidence": "", "note": ""},
]}

# no check yet
s = summarize(reqs, None)
assert s["counts"]["unchecked"] == 4 and s["percent"] == 0
assert "Upload a draft" in next_action(s)

# with a check
s = summarize(reqs, check)
assert s["counts"] == {"met": 1, "manual": 0, "missing": 1, "uncertain": 2, "unchecked": 0}
assert s["done"] == 1 and s["percent"] == 25
assert next_action(s) == "Fix 1 missing requirement, then check again."

# manual tick counts as done, but never overrides a "met"
reqs[2]["manual_done"] = True
reqs[0]["manual_done"] = True
rows = effective_rows(reqs, check)
assert [r["state"] for r in rows] == ["met", "missing", "manual", "uncertain"]
assert summarize(reqs, check)["done"] == 2

# everything done -> submit message; nothing extracted -> extract message
all_done = [{"requirement": "A", "manual_done": True}]
assert "submit" in next_action(summarize(all_done, {"results": [{"status": "uncertain", "evidence": "", "note": ""}]}))
assert "Extract" in next_action(summarize([], None))

# deadlines
today = date(2026, 11, 29)
assert deadline_info(None, today) == ("No deadline set", "none")
assert deadline_info("2026-11-28", today) == ("Overdue by 1 day", "overdue")
assert deadline_info("2026-11-29", today) == ("Due today", "urgent")
assert deadline_info("2026-11-30", today) == ("Due tomorrow", "urgent")
assert deadline_info("2026-12-02", today) == ("Due in 3 days", "urgent")
assert deadline_info("2026-12-05", today) == ("Due in 6 days", "soon")
assert deadline_info("2026-12-20", today) == ("Due in 21 days", "ok")

# sorting: unfinished by deadline first, undated after dated, finished last
a = {"id": 1, "deadline": "2026-12-20"}; b = {"id": 2, "deadline": None}; c = {"id": 3, "deadline": "2026-12-01"}
open_s = {"total": 2, "done": 1}; done_s = {"total": 2, "done": 2}
order = sorted([(a, open_s), (b, open_s), (c, done_s)], key=lambda t: sort_key(*t))
assert [x[0]["id"] for x in order] == [1, 2, 3]

print("progress checks passed")
