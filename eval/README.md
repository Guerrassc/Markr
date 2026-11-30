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
