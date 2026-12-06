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

## Lecturer feedback as the reference
For each remark: is the rule on Markr's checklist, and is the verdict missing or uncertain (not met)?
Fill the last three columns after the held-out run. Count "caught" only when the rule is on the checklist and the
verdict is not "met". Report: share caught, share not on the checklist at all, and every false "met".

| # | remark (short) | brief rule it matches | on checklist? | Markr verdict | caught? |
|---|---|---|---|---|---|
| M2-1 | 3 completed calls out of 10 is not a comparison | M2 rule 2: metric over at least ten cases | | | |
| M2-2 | larger model never run, add retries, complete all ten for both models | M2 rule 1: two approaches compared in a table | | | |
| M2-3 | cost covers only API calls; add where the app runs and what it costs | none (the brief asks for a price list and one action) | | | |
| M3-1 | use real briefs, everything was tested on synthetic ones | M3 rule 2: real input | | | |
| M3-2 | the diagram leaves out Google Fonts | M3 rule 3: current architecture diagram | | | |
| M3-3 | no payer and no price | none in M3 (it is an M1 rule: who would pay) | | | |
| M3-4 | wait message says a minute, worst case is 2.5 minutes; corrupt PDF shows a raw error | none (product defects) | | | |
| M3-5 | long single page, hidden draft upload, no .docx, no dashboard, no product around the AI | none (product quality) | | | |
| M1-? | paste the M1 feedback here | | | | |

Remarks with "none" are not requirements in any brief, so Markr cannot catch them. Report them separately as
"not checkable from the brief"; do not count them as misses.

## Extra rules Markr should catch that the lecturers did not mention
- M2 was submitted as 2 pages; the brief says one page.
- M3 states a 5-minute video; the brief says three-minute.
