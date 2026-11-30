import contextlib, importlib.util, io, json, os, tempfile
from pathlib import Path

d = tempfile.mkdtemp()
def rec(case, src, recall, failed=None):
    return {"case": case, "source": src, "failed": failed, "recall": recall, "items": [], "dropped": 0, "missed": [], "stats": {}}
def write(name, recs, failed):
    p = os.path.join(d, name + ".json")
    json.dump({"config": {"name": name}, "summary": {"failed_cases": failed, "items_per_brief": 5}, "records": recs}, open(p, "w"))
    return p
a = write("a", [rec("c1", "real", 0.5), rec("c2", "real", None, "429"), rec("c3", "real", 1.0)], 1)
b = write("b", [rec("c1", "real", 1.0), rec("c2", "real", 0.5), rec("c3", "real", 0.75)], 0)
spec = importlib.util.spec_from_file_location("compare", Path(__file__).parent / "eval" / "compare.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    m.main(a, b)
out = buf.getvalue()
assert "| recall, real briefs (failed = 0) | 0.5 | 0.75 |" in out   # a failed case counts as 0
assert "the 2 cases both runs finished | 0.75 | 0.875 |" in out
assert "Better in 2 cases, worse in 1" in out and "c3: 1.00 -> 0.75" in out
# --- a file written by the older scoring (labels marked "merged item") is re-scored with every label counted
def with_verdicts(name, marked):
    r = rec("c1", "real", 1.0)
    row = lambda keys, exp, got, extra={}: {"keys": keys, "expected": exp, "got": got, "requirement": "Results need units and uncertainties", "evidence": "", **extra}
    if marked:
        r["verdicts"] = [row(["units"], "met", "merged item", {"actual": "met"}), row(["uncert"], "missing", "merged item", {"actual": "met"})]
    else:
        r["verdicts"] = [row(["units"], "met", "met"), row(["uncert"], "missing", "met")]
    return write(name, [r], 0)
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    m.main(with_verdicts("old", True), with_verdicts("new", False))
out = buf.getvalue()
assert "| verdicts scored | 2 | 2 |" in out
assert "| labels on a merged item that cannot all be right | 2 | 2 |" in out
assert "| verdict accuracy (every label) | 0.5 | 0.5 |" in out and "| false 'met' count | 1 | 1 |" in out

print("compare checks passed")
