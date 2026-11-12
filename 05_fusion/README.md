# EvoGuidance

EvoGuidance labels each of the 1,027 static analysis warnings in one model call.
The request contains the warning attributes, its warning-related code slice,
and cross-version matching facts. The prompt explains the matching algorithm,
uses the evolution observation to guide an additional code check, and asks the
model to examine both a defect hypothesis and a safety hypothesis. The final
label is `TP` (actionable) or `FP` (unactionable).

A continuing match directs attention to a possible safety explanation; a
checked version with no match directs attention to a possible defect path.
Neither observation determines the label. Incomplete search records supply no
direction. The code evidence and remaining gaps determine the final judgment.

## Released material

- `method/prompts/`: complete model-specific instructions sent with the warning.
- `method/output.schema.json`: expected structured response fields.
- `data/cross_version_matching_1027.json`: the matching facts used in requests.
- `{deepseek_v4_flash,gpt_6_luna}/requests_1027.json`: exact frozen requests,
  including warning attributes, original code slices, and matching facts.
- `{deepseek_v4_flash,gpt_6_luna}/responses_1027.json`: recorded responses and
  attempts, including token usage where the provider returned it.
- `{deepseek_v4_flash,gpt_6_luna}/predictions_1027.json`: frozen binary labels,
  reasons, structured outputs, parse status, and request hashes.
- `run_config.json`, `input_manifest.json`, `release_hashes.json`: model settings,
  input paths, and content hashes.
- `analysis/`: Overall, SCA, overlapping CWE, independent LLM comparison,
  per-warning label transitions, and output-structure audit.

The released DeepSeek model ID is `deepseek-v4-flash`, with thinking disabled,
temperature 0, top-p 1, and JSON object output. The GPT model ID is
`gpt-6-luna`, with low reasoning effort. The exact per-request configuration
is preserved in the request snapshots. Credentials are not included.

## Offline validation

From the repository root:

```powershell
python 05_fusion/scripts/validate_release.py
python 04_analysis/scripts/build_final_paper_sync.py
python 04_analysis/scripts/build_artifact_manifest.py
python 04_analysis/scripts/verify_artifact_manifest.py
```

The released Overall confusion matrices (TP, FP, FN, TN) are DeepSeek
`25, 95, 29, 878` and GPT `44, 493, 10, 480`. Each model has 1,027 explicit
binary labels. A valid explicit label does not imply a complete structured
response: the output audit reports the parse status separately. In particular,
GPT warning 739 has conflicting explicit labels across attempts; the frozen
label follows the recorded final-attempt selection. No label was changed using
ground truth.

Metrics use actionable as the positive class and 0 for a zero denominator.
A warning may belong to multiple CWE groups, so CWE counts do not add to
Overall. The ground truth is used only for offline evaluation.
