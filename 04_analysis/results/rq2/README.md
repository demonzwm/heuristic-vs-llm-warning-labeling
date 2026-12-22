# RQ2 agreement subset

`shared_llm_517_warning_level.csv` contains the 517 warnings where the
independent DeepSeek-v4-flash and GPT-6 Sol LLM predictions agree. This
selection depends only on those two frozen predictions; ground truth is
joined afterward for evaluation.

With the released Heuristic, 376 of the 517 share its label and 141 disagree:
110 Heuristic FP / shared LLM TP, and 31 Heuristic TP / shared LLM FP.
`shared_llm_517_summary.json` records IDs, GT counts, and correctness for the
groups. `warning_level_agreement.csv`, `prediction_agreement.csv`, and
`disagreement_matrix.csv` cover all 1,027 warnings.

All tables are rebuilt by `04_analysis/scripts/build_final_paper_sync.py`.
