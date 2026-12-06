# Evaluation: m4_full

Everything: extraction prompt v3 with re-ask, check prompt v2 and the code rules (length counted by code, reading marked uncertain)

Model: `gemini-3.5-flash-lite`

| metric | value |
|---|---|
| cases | 4 |
| failed_cases | 0 |
| recall_all | 0.917 |
| n_all | 4 |
| recall_real | 0.917 |
| n_real | 4 |
| verdicts_scored | 26 |
| verdicts_not_extracted | 4 |
| verdicts_conflicting | 4 |
| verdict_accuracy | 0.577 |
| false_met | 4 |
| false_met_rate | 0.154 |
| verdict_accuracy_without_conflicts | 0.636 |
| items_per_brief | 8.2 |
| dropped_by_quote_check | 2 |
| downgraded_by_evidence_check | 2 |
| median_call_seconds | 1.5 |
| worst_call_seconds | 1.8 |
| retries | 0 |
| input_tokens_per_case | 1890 |
| output_tokens_per_case | 1038 |
| cost_usd_per_case | 0.00316 |
| split | heldout |
| prompt_sha256 | {'extract_prompt': '20fda330bccb', 'check_prompt': '86fc5f52d5e3'} |

## Failure cases (14)

### own_m1: requirement missed
- **missed**: [["150", "words"], ["80", "words"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### own_m1: wrong verdict
- **keys**: ["interview notes", "pdf"]
- **expected**: "met"
- **got**: "uncertain"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: true
- **input**: "[withheld: private course material]"

### own_m2: requirement missed
- **missed**: [["19 october"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### own_m2: wrong verdict
- **keys**: ["output quality"]
- **expected**: "met"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### own_m2: wrong verdict
- **keys**: ["ten cases"]
- **expected**: "missing"
- **got**: "met"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: true
- **input**: "[withheld: private course material]"

### own_m2: wrong verdict
- **keys**: ["instructions to run"]
- **expected**: "uncertain"
- **got**: "met"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: true
- **input**: "[withheld: private course material]"

### own_m2: wrong verdict
- **keys**: ["three limitations"]
- **expected**: "met"
- **got**: "uncertain"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### own_m2: wrong verdict
- **keys**: ["switch"]
- **expected**: "met"
- **got**: "uncertain"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### own_m2: wrong verdict
- **keys**: ["readme skeleton"]
- **expected**: "uncertain"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### own_m3: requirement missed
- **missed**: [["16 november"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### own_m3: wrong verdict
- **keys**: ["real input"]
- **expected**: "missing"
- **got**: "met"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### own_m3: wrong verdict
- **keys**: ["architecture diagram"]
- **expected**: "uncertain"
- **got**: "met"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### own_m3: wrong verdict
- **keys**: ["three known bugs"]
- **expected**: "met"
- **got**: "uncertain"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### own_m3: wrong verdict
- **keys**: ["link to the video"]
- **expected**: "met"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"
