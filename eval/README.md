# Markr evaluation (M4)

What is measured: for each case, does the AI find the labelled requirements (recall), and when a draft
is given, does it give the right verdict for the labelled ones (accuracy, and above all the false "met"
rate, because telling a student a rule is met when it is not is the harmful mistake).

## Add a case
1. Make a folder `eval/cases/<short-name>/`.
2. Put the brief in it as `brief.pdf`, `brief.docx` or `brief.txt`. Optional: a draft as `draft.docx` etc.
3. Write `labels.json`:
```json
{
  "source": "real",
  "requirements": [["1500", "word"], ["pdf"], ["harvard"]],
  "verdicts": [{"keys": ["1500", "word"], "status": "met"}, {"keys": ["pdf"], "status": "uncertain"}]
}
```
`requirements`: for each rule in the brief that you labelled by hand, the key words that must appear in the extracted rule or its quote.
`verdicts` (needs a draft): what the correct status is for that rule. Use `uncertain` for file format, submission and deadlines.
Label from the brief yourself, before you look at the AI output.

## Run
```
python eval/run_eval.py eval/configs/m3_baseline.json        # before
python eval/run_eval.py eval/configs/<your-new-config>.json   # after a change
python eval/compare.py eval/results/m3_baseline.json eval/results/<your-new-config>.json
```
A config names the model (an environment variable from `.env`) and the two prompt files. Copy
`eval/configs/m3_baseline.json`, change what you changed, and give it a new name.

Briefs that are marked restricted (for example "RESTREINT") or that you may not publish go in `eval/cases_private/` instead of `eval/cases/`. In that folder git ignores the `brief.*` and `draft.*` files but keeps `labels.json` (short key phrases only). The runner reads both folders. Full results with the real inputs and outputs are written to `eval/results_private/` (git-ignored); `eval/results/` holds the same scores with the private text removed, and is the one to commit. The repository is public, so anything in `eval/cases/` is public. Put the failure cases you quote in your one-page report from `eval/results_private/` (the report goes to your lecturers, not on GitHub).

Real briefs and drafts: only add them with the student's permission, and remove names and student IDs.
The `syn_*` cases are the 10 made-up briefs from M2 and are reported separately from real ones.
Prices for the cost figure go in `eval/prices.json`.

## Label corrections
Labels are written from the brief before looking at results. After the first run, two keys in `uml_project` were corrected because they depended on how one tool wrote the text, not on the AI: "4 th december 2026" became "december 2026" (pypdf versions extract "4th" and "4 th" differently), and the label "mention which game you have chosen" was removed because it is part of the class diagram requirement. No other label was changed.

## Drafts (constructed, not real student work)
Six cases have a `draft.txt` with expected verdicts in `labels.json` (`syn_essay`, `syn_lab`, `it_ex01`, `bss_ex01`, `bss_ex06_bi`, `bss_ex07_scm_crm`, 39 verdicts). Claude wrote these drafts as test fixtures, each with known gaps (a missing answer, too few sources, no uncertainties). The expected status of each rule was set from the draft text and the brief, never from the AI's output: `met` when the draft clearly does it, `missing` when it clearly does not, `uncertain` for file format, deadlines and anything the text cannot show. Treat the verdict numbers as a first test of the "wrong met" risk, not as proof on real students' writing. Real drafts, with permission, are still to be collected. Draft files of private cases are git-ignored like the briefs.

A cached case is not recomputed. After adding or changing a draft or a label, delete that case's file in `eval/results_private/cache/<config>/` or run with `--fresh`.

## How verdicts are scored
Every labelled verdict is compared with the verdict of the checklist item it landed on. Nothing is excluded. If the AI merges two rules into one item and my labels for them expect different answers (for example "units" met and "uncertainties" missing), at most one of the two labels can match. Those labels are flagged as conflicting, and the report shows accuracy with and without them, so you can see how much of the error comes from merging.

History, for the report: the first runs scored all 39 labels. One intermediate version excluded the conflicting labels, which made the runs hard to compare, because a coarse checklist merges more labels and so excluded more of its own mistakes. That exclusion was removed. `eval/compare.py` re-scores both files it is given with the current rules, so older result files can be compared fairly. `python eval/show_verdicts.py <result.json>` lists every verdict against the expected one.
