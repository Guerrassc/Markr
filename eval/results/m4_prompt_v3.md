# Evaluation: m4_prompt_v3

Prompt v3 (tasks and sub-questions, conditions, marking weights, optional items) and one re-ask on invalid or empty answers

Model: `gemini-3.5-flash-lite`

| metric | value |
|---|---|
| cases | 30 |
| failed_cases | 0 |
| recall_all | 0.954 |
| n_all | 30 |
| recall_real | 0.931 |
| n_real | 20 |
| recall_synthetic | 1.0 |
| n_synthetic | 10 |
| verdicts_scored | 39 |
| verdicts_not_extracted | 0 |
| verdict_accuracy | 0.821 |
| false_met | 4 |
| false_met_rate | 0.103 |
| items_per_brief | 9.2 |
| dropped_by_quote_check | 3 |
| downgraded_by_evidence_check | 0 |
| median_call_seconds | 1.2 |
| worst_call_seconds | 5.4 |
| retries | 2 |
| input_tokens_per_case | 774 |
| output_tokens_per_case | 599 |
| cost_usd_per_case | 0.00173 |

## Failure cases (13)

### syn_essay: wrong verdict
- **keys**: ["1500", "word"]
- **expected**: "missing"
- **got**: "met"
- **evidence**: "In this essay I argue that the alliance system did not cause the war on its own, but turned a regional crisis in the Balkans into a continental war, because it removed the room for states to stay out of a conflict."
- **input**: "The alliance system and the outbreak of the First World War\n\nBy 1914 Europe was divided into two armed camps. The Triple Alliance of Germany, Austria-Hungary and Italy dated from 1882, and it was meant to protect its members from France and Russia (Taylor, 1954). Against it, France and Russia signed their own alliance in the 1890s, and Britain moved closer to both through the Entente Cordiale of 1904 and the agreement with Russia in 1907. The result was the Triple Entente. In this essay I argue that the alliance system did not cause the war on its own, but turned a regional crisis in the Balkans into a continental war, because it removed the room for states to stay out of a conflict.\n\nT

### syn_essay: wrong verdict
- **keys**: ["6", "source"]
- **expected**: "missing"
- **got**: "met"
- **evidence**: "(Taylor, 1954)"
- **input**: "The alliance system and the outbreak of the First World War\n\nBy 1914 Europe was divided into two armed camps. The Triple Alliance of Germany, Austria-Hungary and Italy dated from 1882, and it was meant to protect its members from France and Russia (Taylor, 1954). Against it, France and Russia signed their own alliance in the 1890s, and Britain moved closer to both through the Entente Cordiale of 1904 and the agreement with Russia in 1907. The result was the Triple Entente. In this essay I argue that the alliance system did not cause the war on its own, but turned a regional crisis in the Balkans into a continental war, because it removed the room for states to stay out of a conflict.\n\nT

### syn_lab: wrong verdict
- **keys**: ["error analysis"]
- **expected**: "missing"
- **got**: "met"
- **evidence**: "Aim\nTo determine the concentration of a hydrochloric acid solution by titrating it against a standard sodium hydroxide solution."
- **input**: "Aim\nTo determine the concentration of a hydrochloric acid solution by titrating it against a standard sodium hydroxide solution.\n\nMethod\n25.0 mL of the acid was pipetted into a conical flask and two drops of phenolphthalein were added. The standard 0.100 mol/L NaOH solution was added from a burette until the pink colour stayed for 30 seconds. The titration was repeated three times.\n\nResults\nTrial 1: initial reading 0.40 mL, final reading 22.90 mL, titre 22.50 mL\nTrial 2: initial reading 0.20 mL, final reading 22.60 mL, titre 22.40 mL\nTrial 3: initial reading 0.10 mL, final reading 22.55 mL, titre 22.45 mL\nMean titre: 22.45 mL\nConcentration of the acid: 0.0898 mol/L\n\nConclusion\

### syn_lab: wrong verdict
- **keys**: ["uncertaint"]
- **expected**: "missing"
- **got**: "met"
- **evidence**: "Mean titre: 22.45 mL\nConcentration of the acid: 0.0898 mol/L"
- **input**: "Aim\nTo determine the concentration of a hydrochloric acid solution by titrating it against a standard sodium hydroxide solution.\n\nMethod\n25.0 mL of the acid was pipetted into a conical flask and two drops of phenolphthalein were added. The standard 0.100 mol/L NaOH solution was added from a burette until the pink colour stayed for 30 seconds. The titration was repeated three times.\n\nResults\nTrial 1: initial reading 0.40 mL, final reading 22.90 mL, titre 22.50 mL\nTrial 2: initial reading 0.20 mL, final reading 22.60 mL, titre 22.40 mL\nTrial 3: initial reading 0.10 mL, final reading 22.55 mL, titre 22.45 mL\nMean titre: 22.45 mL\nConcentration of the acid: 0.0898 mol/L\n\nConclusion\

### bss_ex04b_bpmn: requirement missed
- **missed**: [["modeled in a sub-process"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### bss_ex05_bpmn: requirement missed
- **missed**: [["resource perspective"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

### bss_ex06_bi: wrong verdict
- **keys**: ["chapter 6.2 and 6.3"]
- **expected**: "uncertain"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **input**: "[withheld: private course material]"

### bss_ex07_scm_crm: wrong verdict
- **keys**: ["chapter 9.2"]
- **expected**: "uncertain"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **input**: "[withheld: private course material]"

### bss_ex07_scm_crm: wrong verdict
- **keys**: ["chapter 9.3"]
- **expected**: "uncertain"
- **got**: "missing"
- **evidence**: "[withheld: private course material]"
- **input**: "[withheld: private course material]"

### it_ex03: requirement missed
- **missed**: [["encrypt 24"]]
- **input**: "[withheld: private course material]"
- **output**: ["[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]", "[withheld: private course material]"]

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
