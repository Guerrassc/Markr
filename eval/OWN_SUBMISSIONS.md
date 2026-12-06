# Own submissions M1 to M4 as held-out cases

Briefs: the four milestone texts from Moodle (`eval/cases_private/own_m1` ... `own_m4`, `brief.txt`).
Drafts: your own submitted PDFs, copied in by hand (draft files are git-ignored, so nothing private is published).

| case | copy this file into the folder as `draft.pdf` | pages |
|---|---|---|
| own_m1 | your submitted M1 PDF (with the interview notes page) | 2 |
| own_m2 | your submitted M2 PDF | 2 |
| own_m3 | your submitted M3 PDF | 1 |
| own_m4 | no draft (M4 is a brief-only case: it measures recall) | - |

All four are `"split": "heldout"`. Freeze the prompts and the config (commit them) before the first run, run once with
`python eval/run_eval.py eval/configs/m4_full.json --split heldout`, and do not change a prompt afterwards
(see "Held-out cases" in `eval/README.md`). Add at least one more new real brief so the held-out set has 5 or more cases.

## Check these labels before you run (they were written from the brief and your draft, not from Markr's output)
Change any label you disagree with. Do not change a label after you have seen Markr's answer.

| case | rule (keys) | label | why |
|---|---|---|---|
| own_m1 | at least one interview asks what they spend (`spend`) | missing | the notes record that checking takes extra time, but no answer about what they currently spend |
| own_m1 | problem statement 150 words, why AI 80 words | met | 106 and 53 words (counted) |
| own_m2 | one metric over at least ten cases (`ten cases`) | missing | the chosen model completed 3 of 10; this follows the lecturer's M2 remark |
| own_m2 | one page (`one page`) | missing | the submitted PDF has 2 pages |
| own_m2 | instructions to run (`instructions to run`) | uncertain | the repository cannot be seen from the PDF |
| own_m3 | real input (`real input`) | missing | the summary says the demo used a made-up brief |
| own_m3 | three-minute demo video (`demo video`) | missing | the summary says 5 min |
| own_m3 | architecture diagram (`architecture diagram`) | uncertain | the brief points to section 6, which is not in the text |
| all | due dates, submission rules, files in the repository | uncertain | not visible in a PDF |

## Result of the held-out run (4 cases, prompts frozen: extract `20fda330bccb`, check `86fc5f52d5e3`)
| measure | held-out (4 own cases) | dev (30 cases, old scorer) |
|---|---|---|
| checklist recall | 45 of 49 rules (0.92); missed: 150 and 80 words (M1), 19 October (M2), 16 November (M3) | 0.94 |
| verdict accuracy | 15 of 26 (0.58); 4 labels not extracted; 4 labels share an item with a conflicting label | 0.76 |
| false "met" | 4 of 26 | 2 of 38 |

The four false "met": M2 "ten cases" and M2 "instructions to run" (both on items merged with a rule that has a different label, so one verdict cannot be right for both), M3 "real input" and M3 "architecture diagram" (single items: checker errors).
With 26 verdicts the 95% interval for accuracy is roughly 0.39 to 0.74, so the drop from dev is a warning, not a proven
difference. The set is small, from one student and one course, and M4 has no draft (it measures recall only).

## Lecturer feedback as the reference
Caught = the rule is on the checklist and the verdict is not "met".

| # | remark (short) | brief rule it matches | on checklist? | Markr verdict | caught? |
|---|---|---|---|---|---|
| M2-1 | 3 completed calls out of 10 is not a comparison | M2: metric over at least ten cases | yes, merged into an item with another rule | met | **no (false met on a merged item)** |
| M2-2 | larger model never run, add retries, complete all ten | M2: two approaches compared | yes | not labelled: run `show_evidence.py` | fill in |
| M3-1 | use real briefs, everything was tested on synthetic ones | M3: real input | yes | met | **no (false met)** |
| M3-2 | the diagram leaves out Google Fonts | M3: current architecture diagram | yes | met | **no (false met)** |
| M3-3 to M3-5 | no payer or price; wait message and raw error; product quality | none in M3 | n/a | n/a | not checkable from the brief |
| M2-3 | cost covers only API calls | none | n/a | n/a | not checkable from the brief |
| M1-? | paste the M1 feedback here | | | | |

Extra rules the lecturers did not mention: M2 submitted as 2 pages, brief says one page: caught (missing). M3 states a
5-minute video, brief says three-minute: caught (missing).

Reading: the checklist contains every rule the lecturers enforced (0 of 3 not on the checklist), but all 3 were marked "met"
(2 by the checker on single items, 1 on a merged item). It catches visible, countable gaps (page count, video length) and misses gaps that need reading
the draft carefully (3 of 10 completed, "made-up brief", a diagram that omits a service).

## Protocol note
Do not change a prompt because of these results without saying so: a prompt changed after seeing a held-out result turns
those cases into dev cases, and a new held-out set is needed (see `eval/README.md`).
