# Predicting Human Review Effort in AI-Generated Pull Requests

Repository: `ai-pr-review-effort`. This companion preserves the original README unchanged.

The working checkpoint predicts only low effort (<2 human actions) versus high effort (>=2). It runs without credentials, LLM ratings, or test evaluation. The original `notebook.ipynb` is a preserved data-preparation reference: do not execute it as part of this workflow.

## Setup and launch

From the repository root, with Python 3.13 (tested: 3.13.1):

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run_modeling.py
.venv/bin/python validate_checkpoint.py
.venv/bin/python -m jupyterlab review_effort_modeling.ipynb
```

`run_modeling.py` starts a fresh kernel using the isolated interpreter, executes only the new notebook, and saves an executed copy under `results/` with a versioned filename when needed. It never executes or rewrites the original notebook. The notebook's exports also select new versioned filenames on reruns. Read the executed copy to inspect outputs; the source notebook remains easy to review. Launch Jupyter using the environment's interpreter so the kernel uses these pinned packages. Initial public-data preparation needs network access; cached runs verify input hashes and run offline.

## What runs

The 1,139-row cohort and its original train/test/fold assignments are retained. Human-action arithmetic validates and reuses `review_effort` and `high_review`. Five supplied repository-grouped folds cover 968 training PRs; 171 held-out PRs are not scored. Fixed dummy, agent-only LR, structural LR/RF, and description-free LR/RF produce real OOF results. Structural LR is prespecified for the saved checkpoint; no hyperparameter tuning or winner selection occurs. High-effort F1 selects its deployment threshold using training OOF probabilities. A separate inner-grouped cross-fitting procedure evaluates classification without tuning on each outer validation fold.

Metrics: ROC-AUC, average precision, and top-20% capture = positives in the top ceil(0.20*n) probabilities / all positives. Numeric PR ID ascending resolves ties. OOF threshold-optimized F1 is a development diagnostic, not an independent estimate. Class-weighted probabilities are uncalibrated estimates.

## Data and artifacts

- `Data/dataset.csv`, `notebook.ipynb`, `Documentation/CSE_572.pdf`, README, license and original ignore rules: preserved and SHA-256 verified against `source_hashes_before.json`.
- `Data/derived/dataset_modeling.csv`: separate, lossless source-column copy; no extra target, filtering, or changed splits. Fold-fitted transformations live in the pipeline.
- `results/dataset_with_predictions.csv`: all original rows/columns followed by `predicted_review_effort`, `probability_high_effort`, `prediction_threshold`, `prediction_source`. Training rows use OOF predictions; all four fields are blank for held-out rows by default. Observed targets remain separate. Model identity is in `results/config.json`.
- `results/oof_predictions.csv`: training-only probabilities for every compared model and checkpoint low/high predictions.
- `results/cv_metrics.csv`, `cv_summary.csv`, `oof_ranking_metrics.csv`: fold metrics, mean/SD, and pooled OOF rankings respectively.
- `results/classification_metrics.json`: nested cross-fitted-threshold scores and explicitly labeled deployment-threshold diagnostics.
- `models/structural_logistic.joblib`: trusted local training-fitted pipeline plus configuration. No test training rows included.
- `Data/manifest.json`: immutable AIDev revision, schema audit, cohort coverage, hashes, failed operations, and snapshot limitations. Input parquet files contain only cohort records, although underlying parquet range reads transfer column chunks that may include other rows.
- `prompts/reviewer.txt`, `Data/inputs/ratings_cache.schema.json`: future-rating contract; not predictions.
- `results/checkpoint.md`, `config.json`, `environment.txt`, figures and hash verification: measured status and reproducibility record.

## Snapshot and optional LLM limitations

This is a **retrospective baseline**, not validated PR-creation prediction. Supplied sizes use inferred pre-first-human-action commits for reviewed PRs and all commits for quiet PRs, so observation windows depend on outcomes. Final description length may leak later edits. Removing it does not fix code-window leakage. Cohort exclusions disproportionately removed high-effort PRs.

Public AIDev v5 is pinned to `b8dc67df93e7c11f6f20c84129db7232eb1ec253`. Cached final title/body is quarantined; it must not be used as historically available reviewer input. A common observable code snapshot needs push/head/base and text-history provenance not established by commit dates alone. No reviews, human comments, targets, or post-outcome data are supplied to an LLM. The 12.4 GB patch table is not downloaded wholesale. Coverage and exact request failures are recorded in the manifest.

No provider/model is guessed. `GENERATE_LLM_RATINGS=False` and `FINAL_TEST_EVALUATION=False`. There are no API calls, invented ratings, or enhanced-model claims. A real cache requires approved inputs, model, prompt version, matching input hashes, integer 1–5 scores, and unique PR joins. Cached baseline/enhanced comparisons use identical complete-case training rows and write a separate derived CSV. Unassessable ratings stay unavailable and are never filled with synthetic scores.

## Version control

Version source notebooks, this guide, pinned dependencies, prompt/schema, manifests, source hashes and compact checkpoint results. Keep environments, secrets, temporary caches, fetched text/code, large executed notebooks and model binaries local. `.gitignore.checkpoint` supplies additional portable ignore rules; original `.gitignore` is unchanged. These rules are active locally via `.git/info/exclude`. No commits or pushes are performed by this checkpoint.

Next: establish approved common observable revision and historical intent inputs, then configure an authorized LLM provider separately. Freeze the methodology before enabling final test evaluation.

## Validated checkpoint run

The final implementation passed clean-kernel execution twice with single-worker forest prediction; exact CV metrics and OOF probabilities matched. The latest reviewed execution is `results/review_effort_modeling_executed_v4.ipynb`, with configuration `results/config_v4.json` and summary `results/checkpoint_v4.md`. Earlier unversioned/v2 artifacts are retained rather than overwritten. Use the artifact paths in the latest config for subsequent runs. `validate_checkpoint.py` checks the latest run and compares matching single-worker runs.
