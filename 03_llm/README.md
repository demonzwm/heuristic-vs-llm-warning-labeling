# LLM-based approach baselines

DeepSeek-v4-flash predictions are in `deepseek/results/`. GPT-6 Sol predictions
are in `gpt/results/gpt_6_sol_baseline_predictions_1027.json`. The baseline
task template is `prompts/baseline_binary_prompt.py`. The DeepSeek runner loads
this template and supplies each warning's metadata and warning-related code slice as JSON.
The 1,027 frozen GPT request texts are in `gpt/inputs/baseline_requests_1027.json`.
Both released prediction sets use binary TP/FP labels; neither baseline uses
heuristic labels, evolution evidence, or GT as an inference input.

Run `python 03_llm/scripts/gpt/validate_gpt_baseline.py` to check the GPT
request hashes, prediction IDs, labels, and model identity without contacting
an API. RQ1/RQ2 metrics are rebuilt under `04_analysis/` from the released GT.
