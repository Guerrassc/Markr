"""Run Markr's AI pipeline over every case in eval/cases and score it.

    python eval/run_eval.py eval/configs/m3_baseline.json [--fresh]

Finished cases are cached in eval/results_private/cache/<config>/, so a rerun only calls the AI for
cases that are missing or failed. Use --fresh after you change a prompt or a label.

Case folder: eval/cases/<id>/
    brief.txt | brief.pdf | brief.docx      the assignment brief
    draft.txt | draft.pdf | draft.docx      optional, a draft to check
    labels.json  {"source": "real" | "synthetic",
                  "requirements": [["1500", "word"], ["pdf"], ...],
                  "verdicts": [{"keys": ["pdf"], "status": "uncertain"}, ...]}

A labelled requirement is FOUND when one extracted requirement (its text or its quote)
contains all of its key strings. A labelled verdict is compared with the verdict of the BEST matching
item (see pick_item), not the first one: prompt v3 splits one sentence into several items that share a quote. Results go to eval/results_private/ (full, git-ignored) and eval/results/ (redacted for
private cases, safe to commit), as <config name>.json and .md.
"""
import hashlib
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
from markr.files import FileProblem, read_upload  # noqa: E402
from markr.llm import LLMUnavailable  # noqa: E402
from markr.validate import norm  # noqa: E402


def find_file(folder, stem):
    for ext in (".txt", ".docx", ".pdf"):
        f = folder / (stem + ext)
        if f.exists():
            return f
    return None


def missing_briefs(folders):
    """Names of cases that have no brief file. Private briefs are git-ignored, so a fresh clone has only labels.json."""
    return [f.name for f in folders if find_file(f, "brief") is None]


def load_text(path):
    r = read_upload(path.name, path.read_bytes())
    return r.text, r.pages


def matches(item, keys):
    hay = norm(item["requirement"] + " " + item["source_quote"])
    return all(norm(k) in hay for k in keys)


def pick_item(kept, keys, claimed=(), mode="best"):
    """Index of the checklist item that a labelled verdict should be scored against, or None.

    mode "first" is the old behaviour (first item whose text or quote contains all keys). It is kept only
    to reproduce old numbers: when the prompt splits one sentence into several items that share a quote,
    every label whose keys occur in that quote lands on the first of them.

    mode "best": among the items that match, prefer (1) the one whose own requirement text contains the
    most keys (the quote is shared between siblings, the requirement text is not), then (2) an item that
    no earlier label has taken, then (3) the shortest requirement (the most specific one), then (4) the
    earliest. The verdict is never looked at, so the choice cannot favour the AI.
    """
    cands = [i for i, it in enumerate(kept) if matches(it, keys)]
    if not cands:
        return None
    if mode == "first":
        return cands[0]
    def rank(i):
        req = norm(kept[i]["requirement"])
        return (-sum(norm(k) in req for k in keys), i in claimed, len(req), i)
    return min(cands, key=rank)


def score_verdicts(kept, results, labels, mode="best"):
    """One row per labelled verdict, scored against its best-matching checklist item."""
    rows, claimed = [], set()
    for v in labels["verdicts"]:
        idx = pick_item(kept, v["keys"], claimed, mode)
        if idx is None:
            rows.append({"keys": v["keys"], "expected": v["status"], "got": "not extracted"})
        else:
            claimed.add(idx)
            rows.append({"keys": v["keys"], "expected": v["status"], "got": results[idx]["status"],
                         "evidence": results[idx]["evidence"], "requirement": results[idx]["requirement"],
                         "item": idx})
    return rows


def run_case(folder, cfg, model, ask=None):
    labels = json.loads((folder / "labels.json").read_text(encoding="utf-8"))
    rec = {"case": folder.name, "source": labels.get("source", "real"), "failed": None,
           "private": folder.parent.name == "cases_private"}
    try:
        brief, _ = load_text(find_file(folder, "brief"))
    except FileProblem as e:
        rec["failed"] = f"brief unreadable: {e}"
        rec["stats"] = {}
        return rec
    stats = {}
    try:
        kept, rejected = extract_requirements(brief, prompt_path=ROOT / cfg["extract_prompt"],
                                              model=model, stats=stats,
                                              reask=cfg.get("reask_on_bad_output", False))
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
        try:
            draft, pages = load_text(draft_file)
        except FileProblem as e:
            rec["check_failed"] = f"draft unreadable: {e}"
            rec["verdicts"] = []
            rec["stats"] = stats
            return rec
        try:
            results = check_draft(kept, draft, pages, prompt_path=ROOT / cfg["check_prompt"],
                                  model=model, stats=stats, code_rules=cfg.get("code_rules", False))
        except (LLMUnavailable, ValueError) as e:
            rec["check_failed"] = str(e)
            results = None
        if results is not None:
            rec["downgraded"] = sum(1 for r in results if "No matching quote" in r["note"])
            # every item's verdict is kept, so a case can be re-scored without calling the AI again
            rec["item_verdicts"] = [{"requirement": r["requirement"], "source_quote": it["source_quote"],
                                     "status": r["status"], "evidence": r["evidence"]}
                                    for it, r in zip(kept, results)]
            verdict_rows = score_verdicts(kept, results, labels, cfg.get("verdict_match", "best"))
            rec["draft_excerpt"] = draft[:1500]
    rec["verdicts"] = verdict_rows
    rec["stats"] = stats
    return flag_conflicts(rec)


def flag_conflicts(rec):
    """Flag labels that cannot all be right.

    When the AI merges two rules into one checklist item, that item gets one verdict. If my labels for
    the two rules expect different answers (for example "units" met and "uncertainties" missing), at most one
    of them can match. Every label is still scored, so no result is hidden. The flag only lets the report
    say how much of the error comes from merged items. Also undoes an older scoring that excluded such labels.
    """
    rows = rec.get("verdicts", [])
    for r in rows:
        if r["got"] == "merged item":
            r["got"] = r.pop("actual")
        r.pop("conflict", None)
    groups = {}
    for r in rows:
        if r["got"] != "not extracted" and r.get("requirement"):
            groups.setdefault(r["requirement"], []).append(r)
    for g in groups.values():
        if len({r["expected"] for r in g}) > 1:
            for r in g:
                r["conflict"] = True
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
    out["verdicts_conflicting"] = sum(1 for x in v if x.get("conflict"))
    if v:
        out["verdict_accuracy"] = round(sum(x["got"] == x["expected"] for x in v) / len(v), 3)
        out["false_met"] = sum(1 for x in v if x["got"] == "met" and x["expected"] != "met")
        out["false_met_rate"] = round(out["false_met"] / len(v), 3)
    clean = [x for x in v if not x.get("conflict")]
    if clean:
        out["verdict_accuracy_without_conflicts"] = round(sum(x["got"] == x["expected"] for x in clean) / len(clean), 3)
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
                            "merged_with_conflicting_label": bool(x.get("conflict")),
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
        if "item_verdicts" in c:
            c["item_verdicts"] = [{"requirement": gone, "source_quote": gone, "status": v["status"], "evidence": gone}
                                  for v in c["item_verdicts"]]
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


def run_or_load(folder, cfg, model, cache, fresh):
    """Reuse a finished case from an earlier run, so a crash or a quota error does not cost the AI calls again."""
    cached = cache / f"{folder.name}.json"
    if cached.exists() and not fresh:
        return json.loads(cached.read_text(encoding="utf-8"))
    rec = run_case(folder, cfg, model)
    if rec["failed"] and "429" in rec["failed"]:  # free-tier rate limit: wait out the minute, try once more
        print("   rate limit, waiting 40 s and trying once more", flush=True)
        time.sleep(40)
        rec = run_case(folder, cfg, model)
    if not rec["failed"]:
        cache.mkdir(parents=True, exist_ok=True)
        cached.write_text(json.dumps(rec, ensure_ascii=False), encoding="utf-8")
    return rec


def main(config_path, fresh=False, split="dev"):
    cfg = json.loads(Path(config_path).read_text(encoding="utf-8"))
    model = os.environ.get(cfg["model_env"])
    if not model:
        sys.exit(f"{cfg['model_env']} is not set in .env")
    prices_all = json.loads((ROOT / "eval" / "prices.json").read_text(encoding="utf-8")).get("models", {})
    # cases_private/ is git-ignored: briefs the university or a student has not allowed you to publish
    folders = sorted(p for d in ("cases", "cases_private") if (ROOT / "eval" / d).exists()
                     for p in (ROOT / "eval" / d).iterdir() if (p / "labels.json").exists())
    # "dev" cases are the ones prompts are tuned on. "heldout" cases are never looked at while tuning:
    # run them once, with a config that is already frozen (labels.json: "split": "heldout").
    folders = [f for f in folders
               if split == "all" or json.loads((f / "labels.json").read_text(encoding="utf-8")).get("split", "dev") == split]
    if split == "heldout" and not folders:
        sys.exit("No held-out cases found. Add labels.json with \"split\": \"heldout\" (see eval/README.md).")
    gone = missing_briefs(folders)
    if gone:
        sys.exit("No brief file for " + str(len(gone)) + " case(s): " + ", ".join(gone) + ".\n"
                 "Private briefs (brief.*) and drafts (draft.*) are git-ignored, so they are not in a fresh clone or a "
                 "downloaded zip. Copy them from the computer that has them into the same eval/cases_private/<case>/ "
                 "folders. Nothing was run and no AI call was made, so no partial result was written.")
    run_name = cfg["name"] if split == "dev" else f"{cfg['name']}__{split}"
    records = []
    limited = 0
    for i, folder in enumerate(folders, 1):
        print(f"[{i}/{len(folders)}] {folder.name}", flush=True)
        rec = flag_conflicts(run_or_load(folder, cfg, model, ROOT / "eval" / "results_private" / "cache" / run_name, fresh))
        records.append(rec)
        limited = limited + 1 if rec["failed"] and "429" in rec["failed"] else 0
        if limited >= 3:
            sys.exit(f"Stopped: three cases in a row failed with HTTP 429 for {model}.\n"
                     f"Last error: {rec['failed']}\n"
                     "The model's quota looks used up or not available on your plan. Finished cases are saved; "
                     "run the same command again later, or enable billing for the key.")
        time.sleep(1)
    summary = summarize(records, prices_all.get(cfg["model_env"]))
    summary["split"] = split
    # fingerprint of what was run, so a held-out result can show that the prompts were not changed after it
    summary["prompt_sha256"] = {k: hashlib.sha256((ROOT / cfg[k]).read_bytes()).hexdigest()[:12]
                                for k in ("extract_prompt", "check_prompt")}
    # Full results (with the real inputs and outputs) stay on this computer in results_private/.
    # The results in eval/results/ are redacted for private cases and are safe to commit.
    for folder_name, recs in (("results_private", records), ("results", redact(records))):
        fails = failures(recs)
        out = ROOT / "eval" / folder_name
        out.mkdir(exist_ok=True)
        (out / f"{run_name}.json").write_text(
            json.dumps({"config": cfg, "model": model, "summary": summary, "failures": fails, "records": recs},
                       indent=1, ensure_ascii=False), encoding="utf-8")
        (out / f"{run_name}.md").write_text(markdown(cfg, model, summary, fails), encoding="utf-8")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    argv = sys.argv[1:]
    split = "dev"
    if "--split" in argv:
        k = argv.index("--split")
        split = argv[k + 1] if k + 1 < len(argv) else ""
        del argv[k:k + 2]
    args = [a for a in argv if a != "--fresh"]
    if len(args) != 1 or split not in ("dev", "heldout", "all"):
        sys.exit("usage: python eval/run_eval.py eval/configs/<config>.json [--fresh] [--split dev|heldout|all]")
    main(args[0], fresh="--fresh" in sys.argv, split=split)