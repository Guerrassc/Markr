# Issues found and what fixed them

One row per issue. "Found by" is the evaluation case or test user. "Fix" is the commit hash or the
change. Fill "Before / after" from `python eval/compare.py` when the issue can be measured.

| # | Issue | Found by | Fix (commit or change) | Before / after |
|---|---|---|---|---|
| 1 | Corrupt PDF showed a raw error | feedback M3 | `markr/files.py`, commit 97e8896 | n/a |
| 2 | Wait message said "up to a minute", worst case was 143 s | feedback M3 | `worst_case_seconds` in `markr/llm.py`, commit 97e8896 | n/a |
| 3 | Draft upload hidden until requirements existed | feedback M3 | tabbed layout in `markr/views.py`, commit 97e8896 | n/a |
| 4 | Word (.docx) files could not be uploaded | feedback M3 | `markr/files.py`, commit 97e8896 | n/a |
| 5 | Nothing was saved, no overview of several assignments | feedback M3 | `markr/db.py`, dashboard, commit 97e8896 | n/a |
| 6 | Encrypted (AES) PDFs could not be read: the `cryptography` package was missing, and the message wrongly said the file was damaged | case os2_lab01_paging, first baseline run | `requirements.txt`, error message in `markr/files.py`, commit a0f348f | n/a |
| 7 | One unreadable file crashed the whole evaluation run and lost 25 finished cases | first baseline run | failed cases recorded, finished cases cached in `eval/run_eval.py`, commit a0f348f | n/a |
| 8 | Marking weights (for example 60% correctness) were not extracted | syn_haskell, syn_presentation | prompt v3, commit a0f348f | recall on real briefs 0.68 -> 0.94 (all four fixes together, prompt v3) |
| 9 | Optional and bonus items were dropped | syn_email (QR code), os2_lab03 (thread pool) | prompt v3, commit a0f348f | recall on real briefs 0.68 -> 0.94 (all four fixes together, prompt v3) |
| 10 | Empty answer on clear task sheets: 0 requirements for a 637-word brief | bss_ex05_bpmn, it_ex03 | prompt v3 (tasks count as requirements) and re-ask on an empty answer, commit a0f348f | recall on real briefs 0.68 -> 0.94 (all four fixes together, prompt v3) |
| 11 | Sub-questions merged into one vague item, and conditions dropped (time slice, tie-break rule, output format) | it_ex07_firewalls, os2_lab01, os2_lab04, os2_lab02 | prompt v3, commit a0f348f | recall on real briefs 0.68 -> 0.94 (all four fixes together, prompt v3) |
| 12 | The AI returned invalid JSON and extraction failed | bss_ex02 | re-ask once in `markr/extract.py`, commit a0f348f | bss_ex02: failed -> recall 1.00 |
| 13 | HTTP 429 (free-tier rate limit) after 3 attempts | it_ex04 | evaluation waits 40 s and retries; the free tier is not suitable for production (section 8), commit a0f348f | n/a |
| 14 | The checker said "met" for a 1500-word rule on a 675-word draft, although the word count was given to it | syn_essay (baseline and v3) | length rule in `markr/rules.py`, commit a0f348f | false 'met' 3 -> 2 over 39 labels (too few to be sure) |
| 15 | "Met" for "at least 6 sources" with one citation as the evidence | syn_essay (baseline and v3) | check prompt v2: partial is not met, count what is there, commit a0f348f | false 'met' 3 -> 2 over 39 labels (too few to be sure) |
| 16 | Evidence from an unrelated part of the draft accepted as proof (error analysis, uncertainties, academic disciplines) | syn_lab, bss_ex01 | check prompt v2: evidence must show the very thing, commit a0f348f | false 'met' 3 -> 2 over 39 labels (too few to be sure) |
| 17 | Reading a chapter was marked "missing", which tells the student they did not read it | bss_ex06_bi, bss_ex07_scm_crm (both runs) | "unobservable" rule in `markr/rules.py` and check prompt v2, commit a0f348f | false 'met' 3 -> 2 over 39 labels (too few to be sure) |
