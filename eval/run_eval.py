"""Run Markr's AI pipeline over every case in eval/cases and score it.

    python eval/run_eval.py eval/configs/m3_baseline.json

Case folder: eval/cases/<id>/
    brief.txt | brief.pdf | brief.docx      the assignment brief
    draft.txt | draft.pdf | draft.docx      optional, a draft to check
    labels.json  {"source": "real" | "synthetic",
                  "requirements": [["1500", "word"], ["pdf"], ...],
                  "verdicts": [{"keys": ["pdf"], "status": "uncertain"}, ...]}

A labelled requirement is FOUND when one extracted requirement (its text or its quote)
contains all of its key strings. A labelled verdict is compared with the verdict for that
matched requirement. Results go to eval/results_private/ (full, git-ignored) and eval/results/ (redacted for
private cases, safe to commit), as <config name>.json and .md.
"""
import json
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import os  # noqa: E402

from markr.check import check_draft  # noqa: E402
from markr.extract import extract_requirements  # noqa: E402
from markr.files import read_upload  # noqa: E402
from markr.llm import LLMUnavailable  # noqa: E402
from markr.validate import norm  # noqa: E402


def find_file(folder, stem):
    for ext in (".txt", ".docx", ".pdf"):
        f = folder / (stem + ext)
        if f.exists():
            return f
    return None


def load_text(path):
    r = read_upload(path.name, path.read_bytes())
    return r.text, r.pages


def matches(item, keys):
    hay = norm(item["requirement"] + " " + item["source_quote"])
    return all(norm(k) in hay for k in keys)


def run_case(folder, cfg, model, ask=None):
    labels = json.loads((folder / "labels.json").read_text(encoding="utf-8"))
    brief, _ = load_text(find_file(folder, "brief"))
    rec = {"case": folder.name, "source": labels.get("source", "real"), "failed": None,
           "private": folder.parent.name == "cases_private"}
    stats = {}
    try:
        kept, rejected = extract_requirements(brief, prompt_path=ROOT / cfg["extract_prompt"],
                                              model=model, stats=stats)
    except (LLMUnavailable, ValueError) as e:
        rec["failed"] = f"extraction: {e}"
        rec["stats"] = stats
        return rec
    found, missed = [], []
    for keys in labels["requirements"]:
        (found if any(matches(i, keys) for i in kept) else missed).append(keys)
    rec.update(items=kept, dropped=len(rejected), found=len(found), labelled=len(labels["requirements"]),
               recall=len(found) / max(1, len(labels["requirements"])), missed=missed,
               brief_excerpt=brief[:1500])

    draft_file = find_file(folder, "draft")
    verdict_rows = []
    if draft_file and labels.get("verdicts"):
        draft, pages = load_text(draft_file)
        try:
            results = check_draft(kept, draft, pages, prompt_path=ROOT / cfg["check_prompt"],
                                  model=model, stats=stats)
        except (LLMUnavailable, ValueError) as e:
            rec["check_failed"] = str(e)
            results = None
        if results is not None:
            rec["downgraded"] = sum(1 for r in results if "No matching quote" in r["note"])
            for v in labels["verdicts"]:
                idx = next((i for i, it in enumerate(kept) if matches(it, v["keys"])), None)
                if idx is None:
                    verdict_rows.append({"keys": v["keys"], "expected": v["status"], "got": "not extracted"})
                else:
                    verdict_rows.append({"keys": v["keys"], "expected": v["status"],
                                         "got": results[idx]["status"], "evidence": results[idx]["evidence"],
                                         "requirement": results[idx]["requirement"]})
            rec["draft_excerpt"] = draft[:1500]
    rec["verdicts"] = verdict_rows
    rec["stats"] = stats
    return rec


def summarize(records, prices):
    ok = [r for r in records if not r["failed"]]
    out = {"cases": len(records), "failed_cases": len(records) - len(ok)}
    for label, group in (("all", ok), ("real", [r for r in ok if r["source"] == "real"]),
                         ("synthetic", [r for r in ok if r["source"] == "synthetic"])):
        if group:
            out[f"recall_{label}"] = round(statistics.mean(r["recall"] for r in group), 3)
            out[f"n_{label}"] = len(group)
    v = [x for r in ok for x in r.get("verdicts", []) if x["got"] != "not extracted"]
    out["verdicts_scored"] = len(v)
    out["verdicts_not_extracted"] = sum(1 for r in ok for x in r.get("verdicts", []) if x["got"] == "not extracted")
    if v:
        out["verdict_accuracy"] = round(sum(x["got"] == x["expected"] for x in v) / len(v), 3)
        out["false_met"] = sum(1 for x in v if x["got"] == "met" and x["expected"] != "met")
        out["false_met_rate"] = round(out["false_met"] / len(v), 3)
    out["items_per_brief"] = round(statistics.mean(len(r["items"]) for r in ok), 1) if ok else 0
    out["dropped_by_quote_check"] = sum(r["dropped"] for r in ok)
    out["downgraded_by_evidence_check"] = sum(r.get("downgraded", 0) for r in ok)
    secs = [r["stats"].get("seconds", 0) / max(1, r["stats"].get("calls", 1)) for r in records if r["stats"].get("calls")]
    if secs:
        out["median_call_seconds"] = round(statistics.median(secs), 1)
        out["worst_call_seconds"] = round(max(secs), 1)
    out["retries"] = sum(max(0, r["stats"].get("tries", 0) - r["stats"].get("calls", 0)) for r in records)
    tin = sum(r["stats"].get("input_tokens", 0) for r in records)
    tout = sum(r["stats"].get("output_tokens", 0) for r in records)
    out["input_tokens_per_case"] = round(tin / max(1, len(records)))
    out["output_tokens_per_case"] = round(tout / max(1, len(records)))
    if prices and prices.get("input") is not None and prices.get("output") is not None:
        out["cost_usd_per_case"] = round((out["input_tokens_per_case"] * prices["input"]
                                          + out["output_tokens_per_case"] * prices["output"]) / 1e6, 5)
    return out


def failures(records):
    """Every case where something went wrong, with the real input and output."""
    out = []
    for r in records:
        if r["failed"]:
            out.append({"case": r["case"], "kind": "call failed", "detail": r["failed"]})
            continue
        if r["missed"]:
            out.append({"case": r["case"], "kind": "requirement missed", "missed": r["missed"],
                        "input": r["brief_excerpt"], "output": [i["requirement"] for i in r["items"]]})
        for x in r.get("verdicts", []):
            if x["got"] != x["expected"] and x["got"] != "not extracted":
                out.append({"case": r["case"], "kind": "wrong verdict", "keys": x["keys"],
                            "expected": x["expected"], "got": x["got"], "evidence": x.get("evidence", ""),
                            "input": r.get("draft_excerpt", "")})
    return out


def redact(records):
    """Copy of the records with every piece of private course material removed.

    Scores, label keys and statuses stay. Brief and draft text, the AI's quotes from them
    and the evidence it cited are replaced, so the public results do not republish
    restricted material.
    """
    gone = "[withheld: private course material]"
    out = []
    for r in records:
        if not r.get("private"):
            out.append(r)
            continue
        c = dict(r)
        if "items" in c:
            c["items"] = [{"requirement": gone, "source_quote": gone} for _ in c["items"]]
        for key in ("brief_excerpt", "draft_excerpt"):
            if key in c:
                c[key] = gone
        c["verdicts"] = [{**v, **({"evidence": gone, "requirement": gone} if "evidence" in v else {})}
                         for v in c.get("verdicts", [])]
        out.append(c)
    return out


def markdown(cfg, model, summary, fails):
    lines = [f"# Evaluation: {cfg['name']}", "", f"{cfg.get('note', '')}", "", f"Model: `{model}`", "",
             "| metric | value |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in summary.items()]
    lines += ["", f"## Failure cases ({len(fails)})", ""]
    for f in fails:
        lines.append(f"### {f['case']}: {f['kind']}")
        for k, v in f.items():
            if k not in ("case", "kind"):
                lines.append(f"- **{k}**: {json.dumps(v, ensure_ascii=False)[:700]}")
        lines.append("")
    return "\n".join(lines)


def main(config_path):
    cfg = json.loads(Path(config_path).read_text(encoding="utf-8"))
    model = os.environ.get(cfg["model_env"])
    if not model:
        sys.exit(f"{cfg['model_env']} is not set in .env")
    prices_all = json.loads((ROOT / "eval" / "prices.json").read_text(encoding="utf-8")).get("models", {})
    # cases_private/ is git-ignored: briefs the university or a student has not allowed you to publish
    folders = sorted(p for d in ("cases", "cases_private") if (ROOT / "eval" / d).exists()
                     for p in (ROOT / "eval" / d).iterdir() if (p / "labels.json").exists())
    records = []
    for i, folder in enumerate(folders, 1):
        print(f"[{i}/{len(folders)}] {folder.name}", flush=True)
        records.append(run_case(folder, cfg, model))
        time.sleep(1)
    summary = summarize(records, prices_all.get(cfg["model_env"]))
    # Full results (with the real inputs and outputs) stay on this computer in results_private/.
    # The results in eval/results/ are redacted for private cases and are safe to commit.
    for folder_name, recs in (("results_private", records), ("results", redact(records))):
        fails = failures(recs)
        out = ROOT / "eval" / folder_name
        out.mkdir(exist_ok=True)
        (out / f"{cfg['name']}.json").write_text(
            json.dumps({"config": cfg, "model": model, "summary": summary, "failures": fails, "records": recs},
                       indent=1, ensure_ascii=False), encoding="utf-8")
        (out / f"{cfg['name']}.md").write_text(markdown(cfg, model, summary, fails), encoding="utf-8")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python eval/run_eval.py eval/configs/<config>.json")
    main(sys.argv[1])
