# Evaluation: m4_full

Everything: extraction prompt v3 with re-ask, check prompt v2 and the code rules (length counted by code, reading marked uncertain)

Model: `gemini-3.5-flash-lite`

| metric | value |
|---|---|
| cases | 30 |
| failed_cases | 0 |
| recall_all | 0.939 |
| n_all | 30 |
| recall_real | 0.908 |
| n_real | 20 |
| recall_synthetic | 1.0 |
| n_synthetic | 10 |
| verdicts_scored | 38 |
| verdicts_not_extracted | 1 |
| verdicts_conflicting | 8 |
| verdict_accuracy | 0.868 |
| false_met | 0 |
| false_met_rate | 0.0 |
| verdict_accuracy_without_conflicts | 0.967 |
| items_per_brief | 8.7 |
| dropped_by_quote_check | 4 |
| downgraded_by_evidence_check | 3 |
| median_call_seconds | 1.0 |
| worst_call_seconds | 10.3 |
| retries | 2 |
| input_tokens_per_case | 802 |
| output_tokens_per_case | 587 |
| cost_usd_per_case | 0.00171 |
| split | dev |
| prompt_sha256 | {'extract_prompt': '20fda330bccb', 'check_prompt': '86fc5f52d5e3'} |

## Failure cases (12)

### syn_lab: wrong verdict
- **keys**: ["unit"]
- **expected**: "met"
- **got**: "missing"
- **evidence**: ""
- **merged_with_conflicting_label**: true
- **input**: "Aim\nTo determine the concentration of a hydrochloric acid solution by titrating it against a standard sodium hydroxide solution.\n\nMethod\n25.0 mL of the acid was pipetted into a conical flask and two drops of phenolphthalein were added. The standard 0.100 mol/L NaOH solution was added from a burette until the pink colour stayed for 30 seconds. The titration was repeated three times.\n\nResults\nTrial 1: initial reading 0.40 mL, final reading 22.90 mL, titre 22.50 mL\nTrial 2: initial reading 0.20 mL, final reading 22.60 mL, titre 22.40 mL\nTrial 3: initial reading 0.10 mL, final reading 22.55 mL, titre 22.45 mL\nMean titre: 22.45 mL\nConcentration of the acid: 0.0898 mol/L\n\nConclusion\

### bss_ex01: requirement missed
- **missed**: [["each of the following formal goals"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]

### bss_ex04b_bpmn: requirement missed
- **missed**: [["modeled in a sub-process"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]"]

### bss_ex05_bpmn: requirement missed
- **missed**: [["data objects as input or output"], ["resource perspective"], ["use message flows"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### bss_ex06_bi: wrong verdict
- **keys**: ["page 265/266"]
- **expected**: "missing"
- **got**: "uncertain"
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
- **keys**: ["publicly available material regarding their functionality"]
- **expected**: "met"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: false
- **input**: "[withheld: private course material]"

### bss_ex07_scm_crm: wrong verdict
- **keys**: ["chapter 9.3"]
- **expected**: "uncertain"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: true
- **input**: "[withheld: private course material]"

### it_ex07_firewalls: requirement missed
- **missed**: [["outbound firewall rules"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]

### os2_lab01_paging: requirement missed
- **missed**: [["lru"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### os2_lab04_scheduling: requirement missed
- **missed**: [["10ms time slice"], ["the older process"], ["zero time"], ["smaller priority number"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### uml_project: requirement missed
- **missed**: [["easy to maintain and extend"], ["correct notation"], ["explain your implementation"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]
