# Static-Analysis Warning Validation: Paper Artifact

This repository contains the final reproducibility package for 1,027 warnings:
cross-version Heuristic matching, independent code-slice LLM judgments, and
EvoGuidance. Each warning receives one EvoGuidance judgment based on its
attributes, code slice, and cross-version matching facts. DeepSeek-v4-flash and
GPT-6 Luna use their own model-specific requests.

The paper calls the classes **actionable** and **unactionable**. Stored class
labels remain `TP` (actionable) and `FP` (unactionable); actionable is the
positive class. These class codes differ from the TP/FP/FN/TN entries of a
confusion matrix. The naming map changes neither labels nor metrics.

The released ground truth has 54 TP and 973 FP. The selected Heuristic requires
identical tool, project, and nonempty rule IDs and a strictly later version.
Exact and Location use the complete normalized relative path; Snippet and Hash
can match across files. Each later version is searched by strategy in the order
Exact, Location, Snippet, Hash. Location uses the original matcher's nearest
equal-line offsets with threshold 3. Snippet uses two lines of context on each
side and threshold 0.8; Hash uses the original single-line tokenization and up
to 30 tokens at each end. A later match predicts FP; no match predicts TP.
The executable and full parameters are in `02_heuristic/`.

## Directory map

- `01_dataset/`: 1,027-warning benchmark and preprocessing materials.
- `02_heuristic/`: released matching code, configuration, predictions, and audit.
- `03_llm/`: unchanged independent DeepSeek and GPT predictions.
- `04_analysis/`: unchanged GT and generated Overall, SCA, CWE, and RQ2 tables.
- `05_fusion/`: EvoGuidance prompts, matching facts, frozen requests and
  responses, final predictions, and evaluation.
- `ARTIFACT_MANIFEST.json`: hashes of released data and prompt files.

The independent LLM baseline task template is in
`03_llm/prompts/baseline_binary_prompt.py`; released binary predictions and
their offline checks are described in `03_llm/README.md`. The frozen GPT
request texts are retained under `03_llm/gpt/inputs/`.

## Offline validation and rebuild

```powershell
python 03_llm/scripts/gpt/validate_gpt_baseline.py
python 05_fusion/scripts/validate_release.py
python 04_analysis/scripts/build_final_paper_sync.py
python 04_analysis/scripts/build_artifact_manifest.py
python 04_analysis/scripts/verify_artifact_manifest.py
```

The Heuristic can be rerun without an API by passing the complete external
warning pools and project source checkout to `02_heuristic/scripts/tracker.py`;
see `02_heuristic/README.md`. The analysis rebuild reads the one GT and frozen
predictions. Zero-denominator metrics are reported as 0. A warning can belong
to multiple CWE groups, so CWE counts do not sum to Overall.

EvoGuidance validation checks 1,027 IDs, request hashes, model configuration,
frozen labels, and the released confusion matrices. The output audit separately
records responses with an explicit label but incomplete structured output.
Independent LLMs agree on 518 warnings; the released Heuristic disagrees with
their shared label on 141. RQ2 IDs and GT breakdown are in `04_analysis/results/rq2/`.

The final Heuristic and EvoGuidance outputs are stored under stable paths.
Original GT and independent LLM results remain unchanged. The external update
record contains the preceding fusion material and detailed migration mapping.
No API call is needed to inspect or rebuild this release.
