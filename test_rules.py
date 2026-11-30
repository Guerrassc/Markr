from markr.rules import apply_code_rules, length_verdict

def res(requirement, status="met", evidence="x"):
    return {"requirement": requirement, "status": status, "evidence": evidence, "note": ""}

# length: a clear violation becomes "missing", whatever the AI said
r = apply_code_rules([res("Write a 1500-word essay (+/-10%) on one cause of the First World War.")], words=675)[0]
assert r["status"] == "missing" and "675" in r["note"] and r["evidence"] == ""
assert apply_code_rules([res("Write a 1500-word essay (+/-10%).")], words=1480)[0]["status"] == "met"
assert apply_code_rules([res("Write a 1500-word essay (+/-10%).")], words=1700)[0]["status"] == "missing"
assert length_verdict("The text must be no more than 300 words.", 320) is None      # inside the 10% leeway
assert length_verdict("The text must be no more than 300 words.", 420) is not None
assert length_verdict("Write at least 1,000 words.", 700) is not None
assert length_verdict("Write at least 1,000 words.", 5000) is None
# limits that apply to part of the draft, or exclude parts, are left to the AI
assert length_verdict("Answer each question in about 75 words.", 190) is None
assert length_verdict("Report max 6 pages excluding appendix.", 3, pages=9) is None
# pages: only when code has a page count
assert length_verdict("Report must be a maximum of 6 pages.", 900, pages=9) is not None
assert length_verdict("Report must be a maximum of 6 pages.", 900, pages=None) is None
# a merged item holds other rules, but only the text around the number counts
merged = "Write a 1500-word essay (+/-10%) on one cause of the war. Use Harvard referencing with at least 6 academic sources. Late work loses 10% per day."
assert apply_code_rules([res(merged)], words=675)[0]["status"] == "missing"
assert apply_code_rules([res(merged)], words=1500)[0]["status"] == "met"
# an item that also asks for something visible is left to the AI
mixed = "Read Chapter 6.2 and 6.3 and answer the questions of the case study on page 265/266."
assert apply_code_rules([res(mixed, "missing", "")], words=79)[0]["status"] == "missing"
# an AI "missing" stays "missing", and rules never create a "met"
assert apply_code_rules([res("Write 1500 words.", "missing", "")], words=100)[0]["note"] == ""

# unobservable: reading cannot be seen in a draft
for status in ("missing", "met"):
    r = apply_code_rules([res("Read Chapter 6.2 and 6.3 of the Laudon book.", status)], words=79)[0]
    assert r["status"] == "uncertain" and r["evidence"] == ""
assert apply_code_rules([res("Name the most prominent tools.", "met")], words=79)[0]["status"] == "met"
# wiring: check_draft applies the rules by default, and not when switched off
import json
from unittest import mock
from markr.check import check_draft
reqs = [{"requirement": "Write a 1500-word essay (+/-10%).", "source_quote": "1500-word essay"},
        {"requirement": "Read Chapter 1.", "source_quote": "Read Chapter 1"}]
draft = "Short draft about the topic. " * 5
ai = json.dumps([{"id": 1, "status": "met", "evidence": "Short draft about the topic."},
                 {"id": 2, "status": "missing", "reason": "No sign of it"}])
with mock.patch("markr.check.ask_gemini", return_value=ai):
    on = check_draft(reqs, draft)
    off = check_draft(reqs, draft, code_rules=False)
assert [r["status"] for r in on] == ["missing", "uncertain"]
assert [r["status"] for r in off] == ["met", "missing"] and off[1]["note"] == "No sign of it"   # reason shows as the note

print("code rules checks passed")
