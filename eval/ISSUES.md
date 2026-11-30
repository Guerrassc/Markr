# Issues found and what fixed them

One row per issue. "Found by" is the evaluation case or test user. "Fix" is the commit hash or the
change. Fill "Before / after" from `python eval/compare.py` when the issue can be measured.

| # | Issue | Found by | Fix (commit or change) | Before / after |
|---|---|---|---|---|
| 1 | Corrupt PDF showed a raw error | feedback M3 | `markr/files.py`, commit: | n/a |
| 2 | Wait message said "up to a minute", worst case was 143 s | feedback M3 | `worst_case_seconds` in `markr/llm.py`, commit: | n/a |
| 3 | Draft upload hidden until requirements existed | feedback M3 | tabbed layout in `markr/views.py`, commit: | n/a |
| 4 | Word (.docx) files could not be uploaded | feedback M3 | `markr/files.py`, commit: | n/a |
| 5 | Nothing was saved, no overview of several assignments | feedback M3 | `markr/db.py`, dashboard, commit: | n/a |
| 6 | | | | |
