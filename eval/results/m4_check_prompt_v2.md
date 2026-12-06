# Evaluation: m4_check_prompt_v2

Extraction prompt v3 with re-ask, check prompt v2 (partial is not met, unobservable is uncertain, evidence must show the thing, give a reason)

Model: `gemini-3.5-flash-lite`

| metric | value |
|---|---|
| cases | 30 |
| failed_cases | 0 |
| recall_all | 0.947 |
| n_all | 30 |
| recall_real | 0.921 |
| n_real | 20 |
| recall_synthetic | 1.0 |
| n_synthetic | 10 |
| verdicts_scored | 38 |
| verdicts_not_extracted | 1 |
| verdicts_conflicting | 2 |
| verdict_accuracy | 0.921 |
| false_met | 0 |
| false_met_rate | 0.0 |
| verdict_accuracy_without_conflicts | 0.944 |
| items_per_brief | 9.3 |
| dropped_by_quote_check | 2 |
| downgraded_by_evidence_check | 0 |
| median_call_seconds | 1.2 |
| worst_call_seconds | 7.3 |
| retries | 2 |
| input_tokens_per_case | 812 |
| output_tokens_per_case | 612 |
| cost_usd_per_case | 0.00177 |
| split | dev |
| prompt_sha256 | {'extract_prompt': '20fda330bccb', 'check_prompt': '86fc5f52d5e3'} |

## Failure cases (9)

### bss_ex01: requirement missed
- **missed**: [["each of the following formal goals"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]

### bss_ex04b_bpmn: requirement missed
- **missed**: [["modeled in a sub-process"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### bss_ex05_bpmn: requirement missed
- **missed**: [["resource perspective"], ["use message flows"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### bss_ex06_bi: wrong verdict
- **keys**: ["page 265/266"]
- **expected**: "missing"
- **got**: "uncertain"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: true
- **input**: "[withheld: private course material]"

### bss_ex07_scm_crm: wrong verdict
- **keys**: ["publicly available material regarding their functionality"]
- **expected**: "met"
- **got**: "uncertain"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### it_ex01: wrong verdict
- **keys**: ["example of each security dilemma"]
- **expected**: "met"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### os2_lab01_paging: requirement missed
- **missed**: [["lru"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### os2_lab04_scheduling: requirement missed
- **missed**: [["10ms time slice"], ["the older process"], ["zero time"], ["smaller priority number"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### uml_project: requirement missed
- **missed**: [["easy to maintain and extend"], ["correct notation"], ["register your team"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]
