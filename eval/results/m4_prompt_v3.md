# Evaluation: m4_prompt_v3

Prompt v3 (tasks and sub-questions, conditions, marking weights, optional items) and one re-ask on invalid or empty answers

Model: `gemini-3.5-flash-lite`

| metric | value |
|---|---|
| cases | 30 |
| failed_cases | 1 |
| recall_all | 0.948 |
| n_all | 29 |
| recall_real | 0.92 |
| n_real | 19 |
| recall_synthetic | 1.0 |
| n_synthetic | 10 |
| verdicts_scored | 38 |
| verdicts_not_extracted | 1 |
| verdicts_conflicting | 2 |
| verdict_accuracy | 0.895 |
| false_met | 1 |
| false_met_rate | 0.026 |
| verdict_accuracy_without_conflicts | 0.917 |
| items_per_brief | 9.6 |
| dropped_by_quote_check | 0 |
| downgraded_by_evidence_check | 0 |
| median_call_seconds | 1.2 |
| worst_call_seconds | 8.0 |
| retries | 4 |
| input_tokens_per_case | 780 |
| output_tokens_per_case | 585 |
| cost_usd_per_case | 0.0017 |
| split | dev |
| prompt_sha256 | {'extract_prompt': '20fda330bccb', 'check_prompt': '993522dac6e1'} |

## Failure cases (11)

### bss_ex01: requirement missed
- **missed**: [["each of the following formal goals"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]

### bss_ex01: wrong verdict
- **keys**: ["at least 4"]
- **expected**: "missing"
- **got**: "met"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### bss_ex02: call failed
- **detail**: "extraction: Expecting ',' delimiter: line 4 column 122 (char 265)"

### bss_ex04b_bpmn: requirement missed
- **missed**: [["modeled in a sub-process"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]"]

### bss_ex05_bpmn: requirement missed
- **missed**: [["resource perspective"], ["use message flows"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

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
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### bss_ex07_scm_crm: wrong verdict
- **keys**: ["chapter 9.3"]
- **expected**: "uncertain"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### os2_lab03_threads: requirement missed
- **missed**: [["attributes for artist, title"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### os2_lab04_scheduling: requirement missed
- **missed**: [["10ms time slice"], ["the older process"], ["zero time"], ["smaller priority number"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### uml_project: requirement missed
- **missed**: [["easy to maintain and extend"], ["correct notation"], ["register your team"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]
