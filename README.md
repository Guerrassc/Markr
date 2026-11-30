# Markr

Markr turns an assignment brief into a checklist, then checks your draft against it so you don't lose marks to something you missed.
Semester project for Digital Transformation (BPINFOR-131), University of Luxembourg, WS2026-27.
Status: **M3 MVP** (tag `m3`) plus the changes made after the M3 feedback (dashboard, saved assignments, .docx upload). It only checks your work, it never writes it.

## 1. What it does

1. **Dashboard**: all your assignments with deadline, progress bar, what is missing and the next action. Everything is saved on your computer.
2. **Add an assignment**: title, optional course and deadline, then upload or paste the brief (PDF, Word .docx or TXT). The assignment is saved even if the AI is down.
3. **Checklist**: Markr lists the requirements. Under each one it shows the sentence of the brief it came from. You can tick "I checked this myself" for things only you can verify (file format, how to submit).
4. **Check a draft** (PDF, .docx, TXT or pasted): each requirement is marked met, missing or uncertain. For "met" it shows the part of your draft that backs it up. Every check is kept in **History**, so you can see your progress across drafts.

The AI suggests the requirements and the verdicts, but plain code checks them. A requirement is dropped if its quote isn't really in the brief. A "met" becomes "uncertain" if its evidence isn't really in the draft. Word and page counts are done by code, never by the AI. Progress, deadlines and the next action are also plain code.

## 2. Users and value proposition

Students who have several assignments at once and are afraid of missing a rule in one of the briefs. Unlike rereading the brief by hand, or pasting it into a general chatbot and hoping, Markr gives a saved checklist and a check against the draft. The M1 interview notes are in the M1 report.

## 3. How to run it

You need Python 3.11 or newer and a Gemini API key (free from Google AI Studio).

1. `git clone https://github.com/Guerrassc/Markr.git` and then `cd Markr`
2. `python -m venv .venv`, then activate it (Windows: `.venv\Scripts\activate`, Mac/Linux: `source .venv/bin/activate`)
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and paste your key after `GEMINI_API_KEY=`
5. `streamlit run app.py`

The app opens in your browser at `localhost:8501`. To check the code without an API key: `python run_tests.py`.

## 4. Architecture

See `docs/architecture.md`.

## 5. AI components

- Model: `gemini-3.5-flash-lite`, set in `.env` (`MARKR_MODEL_SMALL`), called over plain HTTP in `markr/llm.py`.
- Prompts: `prompts/extract_requirements_v2.txt` and `prompts/check_draft_v1.txt`.
- If a call fails (429, 5xx, timeout), Markr waits and tries again up to 3 times (45 second timeout each). The screen shows the attempt number. The worst case is about 2.4 minutes (computed in `markr/llm.py`, `worst_case_seconds`). If it still fails, you get a message on screen and your assignment stays saved.

## 6. Evaluation

**M2 (made up):** `results/m2_results.md`. 10 made-up briefs, and only 3 of the 10 model calls finished.

**M4 (real briefs):** `eval/` holds the evaluation. It runs the whole AI pipeline (extract the requirements, then check a draft) over a set of cases and scores it against labels written by hand from the brief. See `eval/README.md`.

- **Cases:** 20 real briefs from courses at the University of Luxembourg (Introduction to IT security, Business Software Systems, Modelling with UML, Operating Systems 2), plus the 10 made-up M2 briefs, which are reported separately. The real briefs are course material, so the brief files stay out of the public repository (`eval/cases_private/`, git-ignored). The labels (short key phrases) and the scores are in the repository. The failure cases with the real input and output are in `eval/results_private/` and go in the report, not on GitHub.
- **Metrics:** requirement recall (did it find the rules I labelled?), verdict accuracy and the false "met" rate on cases with a draft, how many items the code dropped or downgraded, seconds per call, retries, tokens and cost per case.
- **Runs:** `python eval/run_eval.py eval/configs/m3_baseline.json` (the M3 app: small model, prompt v2), `.../large_model.json` (larger model, same prompts), then one run per change. `python eval/compare.py` prints the before and after table.
- **Issues and fixes:** `eval/ISSUES.md`. **Failure cases** with the real input and output are written to `eval/results/<run>.md` after each run.

Verdicts are scored on 6 drafts that Claude wrote as test fixtures with known gaps (39 labelled verdicts). They are not real student work, and real drafts are still to be collected, so the verdict figures are a first test only.

**Results, small model (`gemini-3.5-flash-lite`), M3 app against the final version:**

| | M3 baseline | final (`m4_full`) |
|---|---|---|
| requirement recall, 20 real briefs (a failed case counts as 0) | 0.681 | 0.936 |
| failed cases | 1 | 0 |
| checklist items per brief | 5.3 | 9.1 |
| verdict accuracy, every label | 0.821 | 0.763 |
| false "met" (of 39 labels) | 3 | 2 |
| cost per case | $0.00098 | $0.00174 |

Recall rose clearly. The verdict checker did not improve overall, and 39 labels are too few to measure a change. Two runs with the same prompt differ by about plus or minus 0.05 recall per case, so small gaps are noise. The code rules (length counted by code, "read chapter" marked uncertain) fix specific cases, which are listed in `eval/ISSUES.md`. How the verdicts are scored, and how that scoring changed during M4, is in `eval/README.md`. The larger model could not be run on the free tier (HTTP 429 on all 30 cases).

## 7. Limitations, risks, privacy and ethics

- The AI can skip requirements. The quote check catches invented requirements, not missing ones.
- A "met" only proves that the quoted text exists in the draft, not that it really satisfies the rule.
- File format, submission method and deadlines can't be seen in the draft text, so they stay "uncertain".
- Scanned PDFs have no text to read. Paste the text instead. Damaged, password-protected and old `.doc` files give a clear message.
- Page counts are only measured for PDFs. For Word files only the word count is measured.
- The free Gemini tier can be slow or fail (429, 503). Earlier tests had a 31 s median and a 186 s worst latency, longer than the 45 s timeout.
- Your brief and draft are sent to Google. Only use text you are allowed to share, and check Google's free-tier data terms.
- Data is stored in `data/markr.db` on your computer (git-ignored): the brief text, the checklist, and for each check the file name, counts and evidence quotes. The full draft text is not stored. Delete an assignment to remove everything saved for it.
- The page loads its fonts (Inter, Source Serif 4) from Google Fonts, so your browser contacts Google for that.

## 8. Business case

**Decision: students pay, through a free tier and a paid plan. Universities are not the first customer.**

**Who and why.** The user is the student with several assignments at once, so the student is the first payer. A student can try Markr in one semester with no procurement. A university would first need a data-processing agreement, a say over where the data goes and a promise that briefs are not used to train models. That is too much for an MVP, so a university licence is a later step if students use it.

**Price (a hypothesis to test, not a measured fact).**

| Plan | What | Price |
|---|---|---|
| Free | 3 active assignments, 10 draft checks per month | 0 |
| Plus | unlimited assignments, 100 draft checks per month (fair use), history | 2.99 EUR per month, cancel any time |

**Costs.**

- **AI, measured in the M4 evaluation:** about $0.0017 per case-run in the final version (one extraction call of about 810 input and 600 output tokens, plus one check call for 6 of the 30 cases). The M3 app cost $0.00098. The version in M4 is about 78% more expensive because the new prompt lists more items, and it finds far more of the requirements. The M2 estimate was $0.00327 per action, so the measurement is lower. At $0.30 and $2.50 per 1M tokens (Gemini 3.5 Flash-Lite paid tier) the larger model is estimated at about $0.00604 per action (M2 estimate, never measured).
- **Paid tier is required.** On Google's free tier, prompts can be used to improve Google's products, and on the paid tier they are not. A product that handles students' briefs and drafts must use the paid tier, so the figures above are paid-tier prices.
- **Fixed cost:** $9.80 to $16.80 per month for hosting, from the M3 report. I use the high end.
- **Usage assumptions (mine, to check with test users):** a free student does 10 AI actions a month ($0.017), a paying student 40 ($0.07).
- **Payment fee assumption:** 0.25 EUR + 1.5% per charge, so a paying student leaves about 2.63 EUR after fees and AI. Dollars and euros are treated as equal in this rough estimate.

**Break-even.** Fixed cost alone is covered by 7 paying students. With free users included, the AI cost of free users has to be paid for as well:

| 500 users in total | paying | monthly result |
|---|---|---|
| 1% pay | 5 | -12 |
| 2% pay | 10 | +1 |
| 3% pay | 15 | +14 |
| 5% pay | 25 | +41 |
| 10% pay | 50 | +107 |

About 1.9% of users must pay at 500 users (3.8% at 200 users, 1.3% at 1,000). The free-tier limits cap what a free user can cost.

**Price test (M4).** I asked 5 computer science students I did not know, found online, whether they would pay 2.99 EUR per month. Two said yes, one of them only if the product becomes as accurate as possible. One said it has too few features for that price. Two said they manage without software. Five answers cannot set a price, and none of them had used the app, so the price stays a hypothesis.

**What could make this wrong.** Willingness to pay seems to depend on accuracy and on more features, and some students see no need for software at all. If almost nobody would pay, the next option is a licence for a department or course, where the lecturer gives Markr to a class.

## 9. AI tools I used

I used Claude for the M1 and M2 write-ups, the test briefs and the first experiment script. For M3 it suggested the code for the Gemini client, the quote checks and the app, and helped me set up VS Code, git and Python. For M4 it wrote the dashboard, the SQLite storage, the .docx reader, the evaluation harness, a first draft of the labels for the real briefs, and the business case, including the price, which is its proposal. I installed and ran it, and decided what to keep.

## 10. Who did what

Guerras Samy: everything since M2, which means the Streamlit app, the Gemini client with retries, the quote and evidence checks, the two prompts, PDF reading, the tests and the documentation.
