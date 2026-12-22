# EvoGuidance

This release contains the DeepSeek-v4-flash EvoGuidance judgments for all 1,027 warnings. Each request provides warning attributes, the warning-related code slice, and cross-version matching information in one model call. The model checks the reported operation and related code, then uses the matching record as auxiliary information when forming its final binary label. Matching status does not determine the label.

- `method/prompts/deepseek_v4_flash_prompt.txt`: complete instructions.
- `data/cross_version_matching_1027.json`: cross-version matching information present in the requests.
- `deepseek_v4_flash/requests_1027.json`: exact model requests and configuration.
- `deepseek_v4_flash/responses_1027.json`: one final successful response per warning, with recorded attempts.
- `deepseek_v4_flash/predictions_1027.json`: 1,027 parsed labels and reasons.
- `analysis/`: Overall, SCA and CWE evaluation, and baseline comparison.

`TP` means actionable and `FP` means unactionable. The released confusion matrix is TP=26, FP=87, FN=28, TN=886; Precision=0.230088, Recall=0.481481, F1=0.311377. Ground truth is used only for offline evaluation and is not in the requests. Source files and their hashes are recorded in `release_hashes.json`.

Run `python 05_evoguidance/scripts/validate_release.py` from the repository root to verify IDs, hashes, responses and metrics. No API call is required.
