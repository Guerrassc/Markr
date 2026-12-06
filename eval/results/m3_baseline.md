# Evaluation: m3_baseline

M3 state: small model, extraction prompt v2, check prompt v1

Model: `gemini-3.5-flash-lite`

| metric | value |
|---|---|
| cases | 30 |
| failed_cases | 1 |
| recall_all | 0.864 |
| n_all | 29 |
| recall_real | 0.818 |
| n_real | 19 |
| recall_synthetic | 0.952 |
| n_synthetic | 10 |
| verdicts_scored | 39 |
| verdicts_not_extracted | 0 |
| verdicts_conflicting | 11 |
| verdict_accuracy | 0.821 |
| false_met | 3 |
| false_met_rate | 0.077 |
| verdict_accuracy_without_conflicts | 0.929 |
| items_per_brief | 5.6 |
| dropped_by_quote_check | 0 |
| downgraded_by_evidence_check | 0 |
| median_call_seconds | 1.0 |
| worst_call_seconds | 3.3 |
| retries | 1 |
| input_tokens_per_case | 617 |
| output_tokens_per_case | 369 |
| cost_usd_per_case | 0.00111 |
| split | dev |
| prompt_sha256 | {'extract_prompt': '02de9a40cf72', 'check_prompt': '993522dac6e1'} |

## Failure cases (19)

### syn_email: requirement missed
- **missed**: [["qr"]]
- **input**: "Hi all, quick reminder about the poster for the research methods module. A1 portrait, one per pair, bring it printed to the session on 19 November. Put your names and student IDs at the bottom. No more than 300 words of text. A QR code to your data is a bonus. Please don't email it to me, I won't accept digital copies."
- **output**: ["The poster size must be A1 portrait.", "The poster must be completed as one per pair.", "Bring the printed poster to the session on 19 November.", "Put your names and student IDs at the bottom.", "The poster must have no more than 300 words of text.", "Do not email digital copies of the poster."]

### syn_haskell: requirement missed
- **missed**: [["60%", "correct"]]
- **input**: "Assignment 2 (Haskell). Implement the functions in Assignment2.hs. Do not change the function signatures. No external packages besides base. Submit Assignment2.hs only, no zip. Deadline: 1 December 2026, 23:59. Add a short comment above each function explaining your approach. Marks: 60% correctness (hidden tests), 20% style, 20% comments."
- **output**: ["Implement the functions in the file Assignment2.hs.", "Do not change the function signatures.", "Use no external packages besides base.", "Submit Assignment2.hs only, without using a zip archive.", "Submit by the deadline of 1 December 2026, 23:59.", "Add a short comment above each function explaining your approach."]

### syn_lab: wrong verdict
- **keys**: ["unit"]
- **expected**: "met"
- **got**: "missing"
- **evidence**: ""
- **merged_with_conflicting_label**: true
- **input**: "Aim\nTo determine the concentration of a hydrochloric acid solution by titrating it against a standard sodium hydroxide solution.\n\nMethod\n25.0 mL of the acid was pipetted into a conical flask and two drops of phenolphthalein were added. The standard 0.100 mol/L NaOH solution was added from a burette until the pink colour stayed for 30 seconds. The titration was repeated three times.\n\nResults\nTrial 1: initial reading 0.40 mL, final reading 22.90 mL, titre 22.50 mL\nTrial 2: initial reading 0.20 mL, final reading 22.60 mL, titre 22.40 mL\nTrial 3: initial reading 0.10 mL, final reading 22.55 mL, titre 22.45 mL\nMean titre: 22.45 mL\nConcentration of the acid: 0.0898 mol/L\n\nConclusion\

### syn_lab: wrong verdict
- **keys**: ["6", "page"]
- **expected**: "uncertain"
- **got**: "met"
- **evidence**: "Aim\nTo determine the concentration of a hydrochloric acid solution by titrating it against a standard sodium hydroxide solution.\n\nMethod\n25.0 mL of the acid was pipetted into a conical flask and two drops of phenolphthalein were added. The standard 0.100 mol/L NaOH solution was added from a burette until the pink colour stayed for 30 seconds. The titration was repeated three times.\n\nResults\nTrial 1: initial reading 0.40 mL, final reading 22.90 mL, titre 22.50 mL\nTrial 2: initial reading 0.20 mL, final reading 22.60 mL, titre 22.40 mL\nTrial 3: initial reading 0.10 mL, final reading 22.55 mL, titre 22.45 mL\nMean titre: 22.45 mL\nConcentration of the acid: 0.0898 mol/L\n\nConclusion\
- **merged_with_conflicting_label**: false
- **input**: "Aim\nTo determine the concentration of a hydrochloric acid solution by titrating it against a standard sodium hydroxide solution.\n\nMethod\n25.0 mL of the acid was pipetted into a conical flask and two drops of phenolphthalein were added. The standard 0.100 mol/L NaOH solution was added from a burette until the pink colour stayed for 30 seconds. The titration was repeated three times.\n\nResults\nTrial 1: initial reading 0.40 mL, final reading 22.90 mL, titre 22.50 mL\nTrial 2: initial reading 0.20 mL, final reading 22.60 mL, titre 22.40 mL\nTrial 3: initial reading 0.10 mL, final reading 22.55 mL, titre 22.45 mL\nMean titre: 22.45 mL\nConcentration of the acid: 0.0898 mol/L\n\nConclusion\

### syn_problemset: requirement missed
- **missed**: [["latex"]]
- **input**: "Problem Set 4. Solve all 6 problems; show your working, answers without working get zero. Handwritten scans are accepted if legible, otherwise use LaTeX. One PDF. Due Tuesday 11 November before the lecture (10:00). You may discuss with classmates but must write your solutions alone."
- **output**: ["Solve all 6 problems.", "Show your working.", "Submit your work as one PDF.", "Submit by Tuesday 11 November before the lecture (10:00).", "Write your solutions alone."]

### bss_ex01: wrong verdict
- **keys**: ["what academic disciplines"]
- **expected**: "missing"
- **got**: "met"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: true
- **input**: "[withheld: private course material]"

### bss_ex01: wrong verdict
- **keys**: ["each of the following formal goals"]
- **expected**: "missing"
- **got**: "met"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### bss_ex02: call failed
- **detail**: "extraction: Expecting ',' delimiter: line 4 column 122 (char 224)"

### bss_ex04b_bpmn: requirement missed
- **missed**: [["modeled in a sub-process"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]"]

### bss_ex05_bpmn: requirement missed
- **missed**: [["only confirmed if the product is in stock"], ["needs to be manufactured"], ["resource perspective"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### bss_ex06_bi: wrong verdict
- **keys**: ["chapter 6.2 and 6.3"]
- **expected**: "uncertain"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: true
- **input**: "[withheld: private course material]"

### bss_ex07_scm_crm: wrong verdict
- **keys**: ["chapter 9.2"]
- **expected**: "uncertain"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: true
- **input**: "[withheld: private course material]"

### bss_ex07_scm_crm: wrong verdict
- **keys**: ["chapter 9.3"]
- **expected**: "uncertain"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: true
- **input**: "[withheld: private course material]"

### it_ex04: requirement missed
- **missed**: [["choose the one model"], ["briefly justify"], ["how many users have the same salt"], ["preferred salt length"], ["which security dilemmas"], ["number of passwords contained in the class"], ["for each form of passwords"], ["total number of passwords"], ["percentage of passwords"], ["good or bad"], ["filter table t"], ["kirchberg"], ["hash function h3"]]
- **input**: "[withheld: private course material]"
- **output**: []

### it_ex07_firewalls: requirement missed
- **missed**: [["which of the inbound rules"], ["what would you do to fix them"], ["access facebook"], ["blocked from the internet entirely"], ["allow all icmp messages"], ["messages to depaul"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### os2_lab01_paging: requirement missed
- **missed**: [["optimal replacement"], ["lru"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### os2_lab03_threads: requirement missed
- **missed**: [["thread pool"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### os2_lab04_scheduling: requirement missed
- **missed**: [["the older process"], ["zero time"], ["smaller priority number"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### uml_project: requirement missed
- **missed**: [["easy to maintain and extend"], ["correct notation"], ["explain your implementation"], ["register your team"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]
