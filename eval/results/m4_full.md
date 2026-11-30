# Evaluation: m4_full

Everything: extraction prompt v3 with re-ask, check prompt v2 and the code rules (length counted by code, reading marked uncertain)

Model: `gemini-3.5-flash-lite`

| metric | value |
|---|---|
| cases | 30 |
| failed_cases | 0 |
| recall_all | 0.957 |
| n_all | 30 |
| recall_real | 0.936 |
| n_real | 20 |
| recall_synthetic | 1.0 |
| n_synthetic | 10 |
| verdicts_scored | 38 |
| verdicts_not_extracted | 1 |
| verdicts_conflicting | 10 |
| verdict_accuracy | 0.763 |
| false_met | 2 |
| false_met_rate | 0.053 |
| verdict_accuracy_without_conflicts | 0.857 |
| items_per_brief | 9.1 |
| dropped_by_quote_check | 4 |
| downgraded_by_evidence_check | 3 |
| median_call_seconds | 1.3 |
| worst_call_seconds | 3.0 |
| retries | 0 |
| input_tokens_per_case | 810 |
| output_tokens_per_case | 600 |
| cost_usd_per_case | 0.00174 |

## Failure cases (15)

### syn_essay: wrong verdict
- **keys**: ["1500", "word"]
- **expected**: "missing"
- **got**: "met"
- **evidence**: "In this essay I argue that the alliance system did not cause the war on its own"
- **merged_with_conflicting_label**: false
- **input**: "The alliance system and the outbreak of the First World War\n\nBy 1914 Europe was divided into two armed camps. The Triple Alliance of Germany, Austria-Hungary and Italy dated from 1882, and it was meant to protect its members from France and Russia (Taylor, 1954). Against it, France and Russia signed their own alliance in the 1890s, and Britain moved closer to both through the Entente Cordiale of 1904 and the agreement with Russia in 1907. The result was the Triple Entente. In this essay I argue that the alliance system did not cause the war on its own, but turned a regional crisis in the Balkans into a continental war, because it removed the room for states to stay out of a conflict.\n\nT

### syn_essay: wrong verdict
- **keys**: ["6", "source"]
- **expected**: "missing"
- **got**: "met"
- **evidence**: "(Taylor, 1954)"
- **merged_with_conflicting_label**: true
- **input**: "The alliance system and the outbreak of the First World War\n\nBy 1914 Europe was divided into two armed camps. The Triple Alliance of Germany, Austria-Hungary and Italy dated from 1882, and it was meant to protect its members from France and Russia (Taylor, 1954). Against it, France and Russia signed their own alliance in the 1890s, and Britain moved closer to both through the Entente Cordiale of 1904 and the agreement with Russia in 1907. The result was the Triple Entente. In this essay I argue that the alliance system did not cause the war on its own, but turned a regional crisis in the Balkans into a continental war, because it removed the room for states to stay out of a conflict.\n\nT

### syn_lab: wrong verdict
- **keys**: ["error analysis"]
- **expected**: "missing"
- **got**: "uncertain"
- **evidence**: ""
- **merged_with_conflicting_label**: false
- **input**: "Aim\nTo determine the concentration of a hydrochloric acid solution by titrating it against a standard sodium hydroxide solution.\n\nMethod\n25.0 mL of the acid was pipetted into a conical flask and two drops of phenolphthalein were added. The standard 0.100 mol/L NaOH solution was added from a burette until the pink colour stayed for 30 seconds. The titration was repeated three times.\n\nResults\nTrial 1: initial reading 0.40 mL, final reading 22.90 mL, titre 22.50 mL\nTrial 2: initial reading 0.20 mL, final reading 22.60 mL, titre 22.40 mL\nTrial 3: initial reading 0.10 mL, final reading 22.55 mL, titre 22.45 mL\nMean titre: 22.45 mL\nConcentration of the acid: 0.0898 mol/L\n\nConclusion\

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
- **missed**: [["use message flows"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### bss_ex06_bi: wrong verdict
- **keys**: ["chapter 6.2 and 6.3"]
- **expected**: "uncertain"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: true
- **input**: "[withheld: private course material]"

### bss_ex07_scm_crm: wrong verdict
- **keys**: ["page 389/390"]
- **expected**: "missing"
- **got**: "uncertain"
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
- **keys**: ["page 400/401"]
- **expected**: "missing"
- **got**: "uncertain"
- **evidence**: "[withheld: private course material]"
- **merged_with_conflicting_label**: true
- **input**: "[withheld: private course material]"

### it_ex01: wrong verdict
- **keys**: ["example of each security dilemma"]
- **expected**: "met"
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
- **missed**: [["easy to maintain and extend"], ["correct notation"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]
