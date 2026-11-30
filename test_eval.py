import importlib.util, json, os, sys, tempfile
from pathlib import Path
from unittest import mock

os.environ["GEMINI_API_KEY"] = "x"
spec = importlib.util.spec_from_file_location("run_eval", Path(__file__).parent / "eval" / "run_eval.py")
run_eval = importlib.util.module_from_spec(spec); spec.loader.exec_module(run_eval)
from markr import llm

# --- token/latency stats are collected from the API response
class Fake:
    status_code = 200
    def raise_for_status(self): pass
    def json(self): return {"candidates": [{"content": {"parts": [{"text": "[]"}]}}],
                            "usageMetadata": {"promptTokenCount": 120, "candidatesTokenCount": 30}}
stats = {}
with mock.patch("markr.llm.requests.post", return_value=Fake()):
    assert llm.ask_gemini("s", "u", model="some-model", stats=stats) == "[]"
assert stats["input_tokens"] == 120 and stats["output_tokens"] == 30 and stats["calls"] == 1

# --- scoring: recall, verdict accuracy, false 'met'
case = Path(tempfile.mkdtemp()) / "c1"; case.mkdir()
(case / "brief.txt").write_text("Submit as a PDF. Maximum 1500 words. Late work loses 10% per day.", encoding="utf-8")
(case / "draft.txt").write_text("Remote work is here to stay and this essay explains why.", encoding="utf-8")
(case / "labels.json").write_text(json.dumps({
    "source": "real",
    "requirements": [["pdf"], ["1500", "words"], ["late", "10%"]],
    "verdicts": [{"keys": ["pdf"], "status": "uncertain"}, {"keys": ["1500", "words"], "status": "met"},
                 {"keys": ["late", "10%"], "status": "uncertain"}]}), encoding="utf-8")

extracted = [{"requirement": "Submit as PDF", "source_quote": "Submit as a PDF"},
             {"requirement": "Max 1500 words", "source_quote": "Maximum 1500 words"},
             {"requirement": "Invented", "source_quote": "Include a title page"}]
# AI claims the PDF rule is met with evidence that exists in the draft (a wrong 'met'),
# and the words rule is met with evidence that does not exist (must be downgraded)
verdicts = [{"id": 1, "status": "met", "evidence": "Remote work is here to stay"},
            {"id": 2, "status": "met", "evidence": "not in the draft at all"}]
cfg = {"extract_prompt": "prompts/extract_requirements_v2.txt", "check_prompt": "prompts/check_draft_v1.txt"}
with mock.patch("markr.extract.ask_gemini", return_value=json.dumps(extracted)), \
     mock.patch("markr.check.ask_gemini", return_value=json.dumps(verdicts)):
    rec = run_eval.run_case(case, cfg, "m")

assert rec["labelled"] == 3 and rec["found"] == 2 and rec["dropped"] == 1
assert [m for m in rec["missed"]] == [["late", "10%"]]
got = {tuple(v["keys"]): v["got"] for v in rec["verdicts"]}
assert got[("pdf",)] == "met" and got[("1500", "words")] == "uncertain" and got[("late", "10%")] == "not extracted"
assert rec["downgraded"] == 1

summary = run_eval.summarize([rec], None)
assert summary["recall_real"] == 0.667 and summary["verdicts_scored"] == 2
assert summary["false_met"] == 1 and summary["verdict_accuracy"] == 0.0
kinds = sorted(f["kind"] for f in run_eval.failures([rec]))
assert kinds == ["requirement missed", "wrong verdict", "wrong verdict"], kinds

# --- a failed AI call is recorded, not crashed
def down(*a, **k): raise llm.LLMUnavailable("503")
with mock.patch("markr.extract.ask_gemini", down):
    bad = run_eval.run_case(case, cfg, "m")
assert bad["failed"] and run_eval.summarize([bad], None)["failed_cases"] == 1

# --- private cases are redacted in the public results, but the scores are kept
rec["private"] = True
pub = run_eval.redact([rec])[0]
dump = json.dumps(pub)
assert "Maximum 1500 words" not in dump and "Remote work is here to stay" not in dump and "Submit as a PDF" not in dump
assert pub["recall"] == rec["recall"] and pub["found"] == 2 and pub["verdicts"][0]["got"] == "met"
assert all("withheld" in f.get("input", "withheld") for f in run_eval.failures([pub]))
rec["private"] = False
assert run_eval.redact([rec])[0]["items"] == rec["items"]  # non-private cases stay as they are

# --- an unreadable brief is recorded as a failed case, not a crash
broken = case.parent / "c2"; broken.mkdir()
(broken / "brief.pdf").write_bytes(b"%PDF-1.4 not a pdf")
(broken / "labels.json").write_text(json.dumps({"source": "real", "requirements": [["x"]]}), encoding="utf-8")
bad2 = run_eval.run_case(broken, cfg, "m")
assert bad2["failed"].startswith("brief unreadable")

# --- finished cases are cached, failed ones are retried
cache = case.parent / "cache"
calls = []
def counting(*a, **k): calls.append(1); return json.dumps(extracted)
with mock.patch("markr.extract.ask_gemini", counting), mock.patch("markr.check.ask_gemini", return_value=json.dumps(verdicts)):
    first = run_eval.run_or_load(case, cfg, "m", cache, fresh=False)
    second = run_eval.run_or_load(case, cfg, "m", cache, fresh=False)
    assert len(calls) == 1 and first["found"] == second["found"]
    run_eval.run_or_load(case, cfg, "m", cache, fresh=True)
    assert len(calls) == 2
with mock.patch("markr.extract.ask_gemini", down):
    run_eval.run_or_load(broken, cfg, "m", cache, fresh=False)
assert not (cache / "c2.json").exists()

# --- extraction asks again once after invalid JSON or an empty answer, only when re-asking is on
good = json.dumps([{"requirement": "Submit as PDF", "source_quote": "Submit as a PDF"}])
long_brief = "Submit as a PDF. " + "Filler words about the course. " * 12
with mock.patch("markr.extract.ask_gemini", side_effect=["not json {", good]) as m:
    kept, _ = run_eval.extract_requirements(long_brief)
    assert len(kept) == 1 and m.call_count == 2
with mock.patch("markr.extract.ask_gemini", side_effect=["[]", good]) as m:
    kept, _ = run_eval.extract_requirements(long_brief)
    assert len(kept) == 1 and m.call_count == 2
with mock.patch("markr.extract.ask_gemini", side_effect=["[]"]) as m:  # short brief: an empty answer is accepted
    kept, _ = run_eval.extract_requirements("Hello there.")
    assert kept == [] and m.call_count == 1
with mock.patch("markr.extract.ask_gemini", side_effect=["not json {", good]) as m:  # baseline behaviour is unchanged
    try:
        run_eval.extract_requirements(long_brief, reask=False)
        raise AssertionError("should have failed")
    except ValueError:
        assert m.call_count == 1

# --- a 429 reports the reason the API gives
class Quota:
    status_code = 429
    def json(self): return {"error": {"message": "You exceeded your current quota for this model.\nCheck your plan."}}
with mock.patch("markr.llm.requests.post", return_value=Quota()), mock.patch("markr.llm.time.sleep"):
    try:
        llm.ask_gemini("s", "u", model="big-model")
        raise AssertionError("should have failed")
    except llm.LLMUnavailable as e:
        assert "429" in str(e) and "exceeded your current quota for this model. Check your plan." in str(e)

# --- labels on one merged item that expect different answers are all scored, and flagged
merged_case = case.parent / "c3"; merged_case.mkdir()
(merged_case / "brief.txt").write_text("Results must include units and uncertainties. " + "Filler about the lab. " * 10, encoding="utf-8")
(merged_case / "draft.txt").write_text("Mean titre: 22.45 mL, concentration 0.0898 mol/L", encoding="utf-8")
(merged_case / "labels.json").write_text(json.dumps({"source": "real", "requirements": [["units"]],
    "verdicts": [{"keys": ["units"], "status": "met"}, {"keys": ["uncertainties"], "status": "missing"}]}), encoding="utf-8")
one_item = json.dumps([{"requirement": "Results must include units and uncertainties", "source_quote": "Results must include units and uncertainties"}])
with mock.patch("markr.extract.ask_gemini", return_value=one_item), \
     mock.patch("markr.check.ask_gemini", return_value=json.dumps([{"id": 1, "status": "missing", "evidence": ""}])):
    mrec = run_eval.run_case(merged_case, cfg, "m")
assert [v["got"] for v in mrec["verdicts"]] == ["missing", "missing"] and all(v["conflict"] for v in mrec["verdicts"])
msum = run_eval.summarize([mrec], None)
assert msum["verdicts_scored"] == 2 and msum["verdicts_conflicting"] == 2 and msum["verdict_accuracy"] == 0.5
assert "verdict_accuracy_without_conflicts" not in msum
assert len(run_eval.failures([mrec])) == 1   # the label that expected "met" is wrong, nothing is hidden

print("evaluation harness checks passed")
