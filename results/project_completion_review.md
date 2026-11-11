# Project completion and predictive-performance review

**Project:** Predicting Human Review Effort in AI-Generated Pull Requests  
**Repository:** ai-pr-review-effort  
**Audit date:** 2026-11-11  
**Checkout:** dev, commit c07f50a (first model development and analysis); source tree clean before audit.  
**Primary evidence:** results/config_v5.json and its explicitly named artifacts. Prior versions are retained runs, not independent experimental replications.

## 1. Overall verdict

**Requested implementation checkpoint: Verified complete for the authorized retrospective structural-baseline fallback.** A temporary clean-kernel execution reproduced the saved v5 OOF table exactly, without credentials, API generation, or held-out evaluation. Labels, split isolation, source preservation, model loading, binary inference, lossless copies and exports pass independent checks. Optional enhancement infrastructure is only partially implemented/verified; recovering approved snapshots and producing paid ratings were not prerequisites for the authorized fallback checkpoint.

**Full research project: Partially complete.** Its central LLM research questions remain unanswered. No approved common observable code snapshots, genuine ratings, enhanced results or performed rating ablations exist. A frozen final methodology, held-out evaluation, and completed academic results/discussion/conclusion remain outstanding. A fairly established negative LLM result would still complete the research; higher accuracy is not a completion requirement.

**Performance verdict:** modest retrospective ranking signal, weak binary classification, and poor raw probability calibration. This is a reproducible research baseline, not a validated PR-creation predictor or deployable calibrated risk model. No arbitrary completion percentage is assigned.

### Evidence labels and audit boundaries

- **Verified findings:** independently recomputed, compared with Git/hashes, or observed in temporary clean-kernel execution.
- **Documented claims:** proposal/source statements not automatically treated as independent verification.
- **Interpretations/hypotheses:** plausible explanations, not established causality or code-quality ground truth.
- **Unverified:** checks or branches not exercised, explicitly distinguished from passed functionality.

Only this new report is written into the project. Existing notebooks, datasets, code, dependencies, models, results and figures remain unchanged. Audit computations and executions were confined to an OS temporary directory. Original notebook inspected as JSON only; never executed. No paid calls or held-out performance were accessed. Stored test labels were checked only for source-label/split consistency, not scored.

## 2. Objective and actual implemented scope

The [five-page progress report](../Documentation/CSE_572.pdf), especially sections 3–5 (pp. 3–5), proposes testing whether three 1–5 LLM judgments—intent alignment, quality risk and over-engineering—improve prediction of high human review effort. It specifies class-weighted logistic regression (LR), random forest (RF), structural/enhanced features, repository-grouped CV, a held-out set, ROC-AUC, PR-ranking metrics, top-20% capture, agent results and rating ablations. Provider/model and token cap remain TBD; manual annotation is tentative and was not required for this checkpoint.

Actual implementation is six fixed reference/structural variants, a binary inference helper, nested training-only threshold diagnostics, saved pipeline, separate datasets/exports, public-input metadata caching, and a disabled optional cache-validation/comparison extension. No regression task or extra effort categories were added. No genuine LLM experiment has occurred.

Sources read: [original notebook](../notebook.ipynb), [modeling notebook](../review_effort_modeling.ipynb), [runner](../run_modeling.py), [validator](../validate_checkpoint.py), [README](../README.md), [checkpoint guide](../README_checkpoint.md), [requirements](../requirements.txt), [manifest](../Data/manifest.json), [prompt](../prompts/reviewer.txt), [ratings schema](../Data/inputs/ratings_cache.schema.json), source CSV, all five derived/prediction/config/metrics/checkpoint/environment versions, saved model bundles, cached parquet inputs and existing figures. Cell numbers are 1-based and include Markdown.

### Documentation inconsistencies

1. Original cells 1–2 and 34 describe 1,200 PRs and a 1,019/181 split; original cells 32/45, PDF and supplied CSV describe 1,139 PRs and 968/171. Implementation correctly follows the supplied CSV.
2. Original cell 41 implies commit timestamps exist; cell 28's saved output reports zero timestamped commit events. The actual algorithm infers ordering from neighboring dated timeline events.
3. Original README says modeling is unimplemented; companion guide documents the implementation but names v4 as latest, while v5 artifacts now exist.
4. The validation note points to v4. The validator chooses newest config and newest standalone executed notebook independently: its current success names v5 config and v4 execution. File existence or this validator alone does not bind a run's code/model/results. The audit independently replayed current code and exactly matched v5 probabilities.
5. Original exported filenames differ from Data/dataset.csv. Cohort values/hashes match current inputs, but a dedicated acquisition/rename history is absent.

## 3. Process walkthrough and preservation audit

1. **Configuration (modeling cells 1–2):** seed 42, prespecified structural LR, API generation/test evaluation false, numbered output paths, original SHA-256 checks.
2. **Environment (3–4):** isolated Python 3.13.1; installed packages satisfy the pinned lock and pip check passes. No fresh installation was attempted during this audit; cross-platform portability remains unverified.
3. **Source/target (5–6):** typed and string-preserving CSV reads. All 1,139 PR IDs unique, 32 source columns, no duplicate rows. Human-action arithmetic validates and reuses existing targets. Low effort means review_effort < 2; high means review_effort >= 2.
4. **Public inputs (7–8):** manifest pins AIDev v5 to b8dc67df93e7c11f6f20c84129db7232eb1ec253. Final title/body and commit metadata cover every cohort PR; cached hashes verified. Historical PR-visible code/intent snapshot is not established; approved inputs = zero. Patch table is 12.45 GB; not downloaded wholesale. Cached HTTP 500 patch-service failure is recorded, not silently passed.
5. **Allowlist/EDA (9–12):** inputs are agent, lines_added_pre, lines_deleted_pre, files_changed_pre, n_commits_pre and desc_length. Outcome labels/counts, first-human timestamp, activity flags, IDs, split/fold fields never enter predictors. EDA uses training data. Direct-target exclusion does not repair temporal leakage.
6. **Pipelines/CV (13–16):** cloned per-fold encoding, imputation, log1p and scaling fit on training-fold data only. LR C=1, balanced loss, max_iter=3000; RF 300 trees, leaf size 5, sqrt features, balanced loss, one worker. Fixed settings, no hyperparameter search. Dummy uses training prior; agent-only LR is a meaningful comparison.
7. **Thresholds (17–18):** pooled training OOF maximizes high-class F1 for deployment; larger threshold breaks ties. Separate grouped 4-fold inner CV selects each outer fold's diagnostic threshold without that validation fold's labels.
8. **Inference (21–22):** prespecified LR refits on training rows only. Helper returns low/high label, high-effort probability, threshold and inference source. Model load and invalid-input rejection work. Inference contract examples are not evaluation evidence.
9. **Optional ratings (23–24):** no cache/provider/model configured. Generation intentionally raises an unconfigured error if enabled. Unique-key, range, hash/provenance checks and matched-row single/all-rating loops exist, but no real-data enhanced run.
10. **Exports (25–28):** original columns retained in modeling copy; transformations remain in pipeline. Prediction copies append four fields, training OOF only and held-out blank. Model/config/environment/figures/hash/checkpoint outputs are separate and versioned.

### Verified original-file preservation

Original notebook, dataset, PDF, README, .gitignore and license match both the recorded before-work hashes and independent pre-implementation Git content from commit cccddf1. Thus preservation relative to that historical project checkpoint is verified, not merely inferred from a newly created checksum file. This does not prove upstream collection accuracy.

| Source | Verified SHA-256 |
| --- | --- |
| notebook.ipynb | 040e684056846cd2ee91b9e5c96272207ef860c9c51b9b5aa8ea216926b40451 |
| Data/dataset.csv | 5c83d82710bd719634f0734a7f73a914268f7360ad855bddbabb9b56f99be5e8 |
| Documentation/CSE_572.pdf | d8b95bb74b4ef4bbca0819302a201ee3b8d3dda377699b92fbfa374ac7215f93 |
| README.md | 67bd004a95683e4ffd609592b7486d9112fb4eb2c258174d444986c04950b75d |
| .gitignore | bc931a3a6281dc3f15aa643c21c1419a2b36b91c356cc6d8d23e6947e76bb94e |
| LICENSE | 65ac98aa324ad01c842dd5ad211353539098ba471028c564ed9b53a2b99aea2a |

All five modeling copies and all five prediction copies preserve original identifiers, values, row order and source-column order. Modeling copies have 32 columns; prediction copies 36. Observed review_effort/high_review remain distinct from predicted_review_effort, probability_high_effort, prediction_threshold and prediction_source. No model-stage rows were filtered and no duplicate target was added.

Repository checks: 773 total, 654 training and 119 held-out, with no overlap. Training repository membership is constant within supplied folds. Fold sizes are 195,195,192,194,192; held-out fold=-1. The OOF table has exactly the intended 968 training IDs once, and all variants share those rows. Fresh fold execution also reproduces this coverage.

Only first_human_action has missing source values (668), consistent with no recorded human activity. Predictor columns are finite/nonnegative and complete; imputation is defensive. Added/deleted sums and pre<=total commit checks pass. Cached body lengths exactly match desc_length; 11 bodies and zero titles are empty.

**New metadata warning:** 4,651 commit rows include 29 exact duplicates, leaving 4,622 unique (PR ID,SHA) pairs, without conflicting author/committer values among duplicates. Source timeline-based total commit counts sum to 4,609. These different tables' totals are not interchangeable. Current baseline uses supplied counts, so cached duplicates do not multiply baseline rows. Future code joins must deduplicate and reconcile the 13-key aggregate difference. Exact commit membership cannot be reconstructed from the CSV alone. All has_commit_times flags are true, but the source code sets this from timeline coverage; it does not establish actual timestamps.

## 4. Requirements and completion matrix

Allowed statuses: Verified complete; Implemented but unverified; Partially complete; Missing; Blocked; Not required for this checkpoint. Status applies to each named requirement.

| Requirement | Status | Evidence | Verification performed | Remaining work |
| --- | --- | --- | --- | --- |
| Preserve original files; never execute original | Verified complete | Before hashes; Git cccddf1 | SHA-256/Git comparison; original JSON read only | Continue immutable source handling |
| New notebook, working local dependencies | Verified complete | Modeling notebook, requirements, temp run | Fresh kernel; version checks; pip check | Fresh install/other platforms not re-tested |
| Portable paths and no artifact overwrites | Verified complete | Cell 2 fresh_path; temp numbered exports | All temp outputs confined to copied ROOT | Bind paths to explicit run ID |
| Binary target and human-count arithmetic | Verified complete | CSV, cell 6 | All 1,139 rows checked; existing high_review reused | Keep fixed primary >=2 target |
| Raw-event human/bot labeling and collection completeness | Implemented but unverified | Original cells 12,18,27; PDF | Inspected filters; arithmetic checked, no raw events locally | Audit upstream event types/user labels and coverage |
| Separate datasets; preserve IDs/source columns | Verified complete | Five modeling/prediction copies | String equality/order and blank test checks | New ratings/features only in derived copies |
| Record dataset revision, hashes and coverage | Verified complete | Manifest, cached parquets, source hash records | Revision, cached bytes, ID sets verified | Add immutable code/model/run hashes |
| Fresh public retrieval branch | Implemented but unverified | Cell 8; successful cached metadata | Cache checked; no live retrieval replay | Bounded restoration test when acquiring snapshots |
| Common observable code/intent snapshot | Blocked | Zero approved inputs; patch request HTTP 500 | Source heuristic/schema/provenance reviewed | Recover visible revision/text history or narrow research claim |
| Disclosed retrospective fallback | Verified complete | Cells 1,9; config and guide | Outcome-window, final-text and selection caveats checked | No prospective claim until repaired |
| Repository splits and exactly-once OOF coverage | Verified complete | CSV folds; OOF v5 | Group disjointness, IDs and fresh replay | Keep test closed |
| Allowlist and within-fold preprocessing | Verified complete | Cells 10,14,16; saved model | Code review, scaler checks and fresh CV | Temporal leakage is a separate issue |
| Dummy/agent-only/LR/RF comparisons | Verified complete | Six OOF vectors; 30 fold rows | All fold metrics independently recomputed | Optional modest nested tuning |
| Training-only threshold and binary classification | Verified complete | Cell 18; saved fold thresholds | Nested labels/confusion matrices recomputed | Predeclare operational objective |
| Metrics/plots and separate exports | Verified complete | CV, OOF, classification and figure files | Recalculation and visual review | Final test deliberately pending |
| Saved model loads; inference contract | Verified complete | LR v5 bundle; helper cell 22 | Training-only input/scaler tests; both labels returned | Distribution packaging only if needed |
| Final test disabled and held-out fields blank | Verified complete | All configs and all prediction copies | No test score files; blank fields; fresh flag guards | One frozen final evaluation for full study |
| Missing LLM does not block baseline | Verified complete | Cache=None; flags=false | Entire temp notebook ran without provider/key | Maintain independent baseline run mode |
| Prompt/schema/truncation/provenance validators | Partially complete | Prompt, schema, cell 24 | Read code; rejection/UTF-8 checks in temp run | Approved intent context and token-aware budgeting |
| Real cache joins and enhanced/individual ablation loops | Implemented but unverified | Cell 24 one-to-one matched-row code | Static review; no genuine cache | Execute on real scores; audit missingness/classes |
| Actual ratings and enhancement evidence | Missing | No rating cache or enhanced metrics | Inventory and skipped execution confirmed | Provider/approved data and genuine experiments |
| Provider generation retries/resume | Not required for this checkpoint | Provider unspecified; intentional disabled path | No paid call | Implement once authorized provider is chosen |
| Manual rating collection | Not required for this checkpoint | Task scope; tentative PDF section 5.3 | Requirement comparison | Optional blinded validity study |
| Final held-out evaluation | Not required for this checkpoint | Explicit default false | Confirmed no performance access | Required for full project after freeze |
| Completed RQ1/RQ2 and academic report | Missing | PDF has TBD sections; no enhanced evidence | Full PDF review | Genuine comparison plus finished results/discussion/conclusion |
| Clear run documentation and fresh-clone portability | Partially complete | README stale; guide v4; artifacts v5 | Docs, Git tracking and local cache inventory | Run manifest; portable ignore/cache restoration instructions |

## 5. Verified accuracy and predictive performance

### 5.1 Population, definitions and threshold policy

All performance uses **968 training PRs from 654 repositories, with 192 high effort (19.835%) and 776 low effort (80.165%)**. All scores are outer-fold OOF. No held-out test PR is scored.

ROC-AUC is ranking discrimination, not percent classification accuracy. **Average precision (AP)** here uses scikit-learn's recall-step-weighted precision; it is not trapezoidal/interpolated area under a PR curve. Top-20% capture = positives in top ceil(0.20*n) probabilities / all positives, probability descending and numeric PR ID ascending for ties. Pooled k=194; per-fold k=39.

For each model below, classification uses **p>=0.5**, a fixed common audit operating point, not tuned on these labels or on test data. Most compared models have no individually selected saved deployment threshold. Undefined precision when no positives are predicted is set to zero. The always-low rule has no fitted probability estimate.

### 5.2 All-model binary classification

| Model | Threshold | Accuracy | Balanced accuracy | Macro F1 | Weighted F1 |
| --- | --- | --- | --- | --- | --- |
| Dummy (fold prior) | 0.500 | 0.802 | 0.500 | 0.445 | 0.713 |
| Agent-only LR | 0.500 | 0.685 | 0.619 | 0.589 | 0.709 |
| Structural LR | 0.500 | 0.631 | 0.603 | 0.557 | 0.666 |
| Structural RF | 0.500 | 0.691 | 0.605 | 0.584 | 0.711 |
| No-description LR | 0.500 | 0.639 | 0.612 | 0.565 | 0.674 |
| No-description RF | 0.500 | 0.682 | 0.606 | 0.580 | 0.705 |
| Always low effort | constant low | 0.802 | 0.500 | 0.445 | 0.713 |

| Model | Low precision | Low recall | Low F1 | High precision | High recall | High F1 |
| --- | --- | --- | --- | --- | --- | --- |
| Dummy (fold prior) | 0.802 | 1.000 | 0.890 | 0.000 | 0.000 | 0.000 |
| Agent-only LR | 0.857 | 0.728 | 0.787 | 0.317 | 0.510 | 0.391 |
| Structural LR | 0.856 | 0.649 | 0.738 | 0.282 | 0.557 | 0.375 |
| Structural RF | 0.849 | 0.747 | 0.795 | 0.312 | 0.464 | 0.373 |
| No-description LR | 0.860 | 0.657 | 0.745 | 0.291 | 0.568 | 0.384 |
| No-description RF | 0.850 | 0.732 | 0.787 | 0.307 | 0.479 | 0.374 |
| Always low effort | 0.802 | 1.000 | 0.890 | 0.000 | 0.000 | 0.000 |

Confusion matrices: actual rows [low,high], predicted columns [low,high], or [[TN,FP],[FN,TP]]. **FP:** observed low predicted high; **FN:** observed high predicted low.

| Model | Actual low → low (TN) | Actual low → high (FP) | Actual high → low (FN) | Actual high → high (TP) |
| --- | --- | --- | --- | --- |
| Dummy (fold prior) | 776 | 0 | 192 | 0 |
| Agent-only LR | 565 | 211 | 94 | 98 |
| Structural LR | 504 | 272 | 85 | 107 |
| Structural RF | 580 | 196 | 103 | 89 |
| No-description LR | 510 | 266 | 83 | 109 |
| No-description RF | 568 | 208 | 100 | 92 |
| Always low effort | 776 | 0 | 192 | 0 |

Always-low and dummy achieve 80.165% accuracy by missing all 192 high-effort PRs (balanced accuracy .5, high F1 zero). Every nontrivial model sacrifices overall accuracy to detect some high-effort cases. Thus accuracy alone is misleading. At p=.5 agent-only LR beats structural LR on balanced accuracy and high F1: calling structural LR “best” is justified only for selected ranking averages, not all classification measures.

### 5.3 Ranking: pooled OOF versus fold means

These aggregation choices are deliberately separated. Fold SD is not a confidence interval.

| Model | Pooled AUC | Pooled AP | Pooled capture | Fold AUC mean ± SD | Fold AP mean ± SD | Fold capture mean ± SD |
| --- | --- | --- | --- | --- | --- | --- |
| Dummy (fold prior) | 0.471 | 0.188 | 0.156 | 0.500 ± 0.000 | 0.198 ± 0.019 | 0.196 ± 0.097 |
| Agent-only LR | 0.623 | 0.287 | 0.328 | 0.644 ± 0.033 | 0.295 ± 0.024 | 0.356 ± 0.054 |
| Structural LR | 0.655 | 0.330 | 0.349 | 0.660 ± 0.042 | 0.354 ± 0.073 | 0.367 ± 0.043 |
| Structural RF | 0.631 | 0.324 | 0.339 | 0.636 ± 0.078 | 0.339 ± 0.072 | 0.332 ± 0.045 |
| No-description LR | 0.638 | 0.322 | 0.365 | 0.648 ± 0.040 | 0.348 ± 0.061 | 0.367 ± 0.051 |
| No-description RF | 0.611 | 0.309 | 0.339 | 0.619 ± 0.090 | 0.345 ± 0.099 | 0.345 ± 0.080 |

The dummy is constant within each fold (fold AUC .5), but fold training priors differ. Pooling these differing constants yields AUC .471/AP .188; this is a fold-prior artifact, not meaningful inverse discrimination. ID tie-breaking also makes its one capture realization differ from the approximately 20% random expectation.

Structural LR's pooled top 194 includes **67/192 positives: 34.9% capture and 34.5% precision**. Randomly reviewing 194 would find about 38.5 positives in expectation; observed yield is about 1.74 times that reference. It still misses 125 high-effort PRs outside that queue. Mean fold capture is 36.7%, a different aggregation.

Description-free LR pooled capture is 36.5%, versus structural LR 34.9%; mean fold capture is essentially tied at 36.7%. Description length is not essential to the capture benefit here, though removing it does not fix code-window leakage. RF does not outperform LR in these aggregate ranking results. More model complexity is not supported by a measured gain.

![Existing training-only OOF ranking curves](figures/oof_ranking_curves_v5.png)

Existing figure, inspected but not modified. Numerical AP is not trapezoidal PR-curve area.

### 5.4 Saved deployment rule and independently selected fold thresholds

The saved structural LR threshold **0.4416175365** maximizes high-effort F1 on pooled training OOF labels; its diagnostic classification scores therefore contain threshold-selection optimism. A separate 4-fold grouped inner procedure selects thresholds for outer folds 0–4: .549872, .467626, .487500, .491958, .474057. Those outer validation labels were not used to choose their thresholds. This better assesses the selection procedure, but is not the single deployment rule.

| Rule | Threshold | Accuracy | Balanced accuracy | Low P/R/F1 | High P/R/F1 | Macro F1 | Weighted F1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| structural_logistic_deployment | 0.442 | 0.559 | 0.619 | 0.882/0.519/0.654 | 0.270/0.719/0.393 | 0.523 | 0.602 |
| structural_logistic_nested_threshold | fold-specific inner OOF | 0.621 | 0.607 | 0.859/0.630/0.727 | 0.281/0.583/0.379 | 0.553 | 0.658 |

| Rule | TN | FP | FN | TP |
| --- | --- | --- | --- | --- |
| structural_logistic_deployment | 403 | 373 | 54 | 138 |
| structural_logistic_nested_threshold | 489 | 287 | 80 | 112 |

Nested thresholds detect 112/192 high cases (58.3%) but produce 287 false alarms: 71.9% of high alerts are false positives. They flag 399/968 PRs (41.2%), more than a 20%-capacity queue. The saved threshold detects 71.9% but precision is 27.0%, accuracy 55.9%, and flags 511 PRs (52.8%). Maximizing F1 is not the same as prioritizing a fixed review budget.

FP consumes queue capacity on PRs with fewer recorded actions; FN omits PRs that attracted multiple actions. These errors do not establish defect severity or actual reviewer time because the target is activity count.

![Existing nested-threshold training OOF confusion matrix](figures/oof_confusion_matrix_v5.png)

### 5.5 Calibration

Valid OOF probabilities permit Brier score and natural-log loss; lower is better. The constant full-training prevalence is only a descriptive reference, not a cross-validated new model. The fold-prior dummy is the fair baseline. Ten-bin ECE is a descriptive, bin-dependent weighted absolute reliability gap, not a proper scoring rule.

| Model | Mean predicted high probability | Observed prevalence | Brier | Log loss | 10-bin ECE |
| --- | --- | --- | --- | --- | --- |
| Dummy (fold prior) | 0.198 | 0.198 | 0.159 | 0.499 | 0.019 |
| Agent-only LR | 0.478 | 0.198 | 0.234 | 0.663 | 0.280 |
| Structural LR | 0.468 | 0.198 | 0.229 | 0.651 | 0.271 |
| Structural RF | 0.407 | 0.198 | 0.205 | 0.598 | 0.208 |
| No-description LR | 0.473 | 0.198 | 0.231 | 0.655 | 0.275 |
| No-description RF | 0.417 | 0.198 | 0.213 | 0.618 | 0.226 |
| constant_training_prevalence_reference | 0.198 | 0.198 | 0.159 | 0.498 | not applicable |

Structural LR predicts mean high probability **46.8%**, but observed prevalence is **19.8%**. Brier **.229** and log loss **.651** are worse than dummy **.159/.499**, despite better ranking. Balanced class weighting alters the decision objective; the outputs demonstrably are not calibrated event probabilities. RF also overpredicts on average and fails to beat dummy on either proper score.

Structural LR reliability bins:

| Probability interval | n | High n | Mean predicted | Observed high fraction |
| --- | --- | --- | --- | --- |
| [0.0, 0.1) | 10 | 1 | 0.057 | 0.100 |
| [0.1, 0.2) | 15 | 1 | 0.157 | 0.067 |
| [0.2, 0.3) | 100 | 8 | 0.261 | 0.080 |
| [0.3, 0.4) | 240 | 34 | 0.352 | 0.142 |
| [0.4, 0.5) | 224 | 41 | 0.451 | 0.183 |
| [0.5, 0.6) | 171 | 37 | 0.549 | 0.216 |
| [0.6, 0.7) | 118 | 33 | 0.651 | 0.280 |
| [0.7, 0.8) | 75 | 31 | 0.739 | 0.413 |
| [0.8, 0.9) | 14 | 6 | 0.835 | 0.429 |
| [0.9, 1.0] | 1 | 0 | 0.908 | 0.000 |

Scores in [.6,.7) average .651, whereas 33/118=28.0% are high effort. This is measured miscalibration, not just a theoretical caution. Extreme bins are tiny (top bin n=1). Calibration must be fitted inside grouped training folds and evaluated on separate outer predictions; fitting to current outer OOF labels and assessing on the same labels would be optimistic.

### 5.6 Repository bootstrap and fold consistency

The audit resampled **654 training repositories with replacement, B=2,000, seed 42**, retaining all rows of each selected repository and pairing identical resamples across models. Reported bounds are 2.5th/97.5th percentiles of pooled metrics; ranking and ceil/tie selection were recomputed. Thresholds stayed fixed. These are **conditional descriptive intervals for saved OOF predictions**, not a refit bootstrap. They omit learner/tuning/prompt/snapshot uncertainty and overlapping-CV-training dependence; no multiple-comparison adjustment. They are not final-test intervals.

| Model | Pooled AUC [95% interval] | Pooled AP [95% interval] | Pooled capture [95% interval] | Brier interval |
| --- | --- | --- | --- | --- |
| Dummy (fold prior) | 0.471 [0.422, 0.519] | 0.188 [0.158, 0.221] | 0.156 [0.106, 0.209] | [0.142, 0.177] |
| Agent-only LR | 0.623 [0.572, 0.673] | 0.287 [0.238, 0.349] | 0.328 [0.265, 0.387] | [0.225, 0.244] |
| Structural LR | 0.655 [0.608, 0.699] | 0.330 [0.273, 0.406] | 0.349 [0.292, 0.412] | [0.218, 0.240] |
| Structural RF | 0.631 [0.585, 0.675] | 0.324 [0.265, 0.388] | 0.339 [0.282, 0.401] | [0.194, 0.217] |
| No-description LR | 0.638 [0.587, 0.688] | 0.322 [0.264, 0.394] | 0.365 [0.304, 0.426] | [0.221, 0.241] |
| No-description RF | 0.611 [0.562, 0.661] | 0.309 [0.253, 0.379] | 0.339 [0.275, 0.395] | [0.202, 0.224] |

| Structural LR minus agent-only (pooled) | Observed difference | Paired 95% interval |
| --- | --- | --- |
| roc_auc | 0.032 | [0.004, 0.059] |
| average_precision | 0.043 | [0.009, 0.089] |
| top20_capture | 0.021 | [-0.018, 0.073] |

Conditional paired bounds favor structural LR for AUC/AP, but top-20% capture includes zero difference. This supports a modest exploratory ranking improvement, not blanket statistical significance or deployment readiness. Nested-threshold accuracy interval is [.586,.656], high precision [.232,.331], recall [.500,.663], high F1 [.321,.433].

Fold changes:

| Fold | Structural AUC | Structural AP | Structural capture | Delta AUC vs agent | Delta AP vs agent | Delta capture vs agent |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0.614 | 0.275 | 0.400 | -0.037 | -0.000 | 0.029 |
| 1 | 0.642 | 0.306 | 0.371 | 0.008 | 0.032 | 0.000 |
| 2 | 0.712 | 0.461 | 0.350 | 0.018 | 0.127 | -0.075 |
| 3 | 0.635 | 0.384 | 0.302 | 0.033 | 0.094 | 0.023 |
| 4 | 0.696 | 0.344 | 0.410 | 0.057 | 0.043 | 0.077 |

AUC/AP improve in four folds and decline in fold 0; most AP gain comes from folds 2–3. Capture improves in three folds, ties in one and declines in fold 2. Structural AUC varies .614–.712, AP .275–.461. Five folds are not five independent replications. Repository separation offers limited evidence for unseen repositories inside this selected retrospective population, not future-period, ecosystem-wide or prospective PR-creation generalization.

### 5.7 Optimism and selection

The saved learner and fixed hyperparameters are prespecified in code; no evidence shows hyperparameter tuning or winner selection against test. Fixed-model OOF ranking estimates are genuine development measurements. However, picking future models/features/prompts after examining this comparison and then reporting the same CV as final introduces selection optimism. Pooled-F1 threshold diagnostics are explicitly optimized. Nested thresholds control one selection step, not subsequent feature/model/prompt search. Keep held-out data closed until choices are frozen.

## 6. Training-only error and subgroup analysis

All subgroup results use structural LR OOF scores and nested fold-specific thresholds, n=968 overall. Bins are descriptive audit cuts, not selected predictive inputs. Every table includes n and positive n. These many comparisons have no multiple-comparison adjustment or subgroup intervals; treat differences as exploratory hypotheses, especially small groups.

### 6.1 Coding agent

Supplied agent identity.

| Group | n | High n | High fraction | AUC | AP | High precision | High recall | High F1 | FP | FN |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude_Code | 163 | 27 | 0.166 | 0.558 | 0.185 | 0.152 | 0.259 | 0.192 | 39 | 20 |
| Copilot | 141 | 53 | 0.376 | 0.629 | 0.496 | 0.367 | 0.962 | 0.531 | 88 | 2 |
| Cursor | 166 | 21 | 0.127 | 0.609 | 0.191 | 0.176 | 0.143 | 0.158 | 14 | 18 |
| Devin | 168 | 45 | 0.268 | 0.522 | 0.302 | 0.284 | 0.889 | 0.430 | 101 | 5 |
| Google_Jules | 163 | 28 | 0.172 | 0.546 | 0.252 | 0.208 | 0.357 | 0.263 | 38 | 18 |
| OpenAI_Codex | 167 | 18 | 0.108 | 0.534 | 0.118 | 0.125 | 0.056 | 0.077 | 7 | 17 |

### 6.2 PR size

Fixed bins of supplied lines_changed_pre, which is churn rather than reconstructed net diff.

| Group | n | High n | High fraction | AUC | AP | High precision | High recall | High F1 | FP | FN |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <=30 | 279 | 50 | 0.179 | 0.651 | 0.340 | 0.260 | 0.540 | 0.351 | 77 | 23 |
| 31–100 | 202 | 39 | 0.193 | 0.727 | 0.379 | 0.307 | 0.692 | 0.425 | 61 | 12 |
| 101–500 | 252 | 62 | 0.246 | 0.623 | 0.375 | 0.333 | 0.532 | 0.410 | 66 | 29 |
| >500 | 235 | 41 | 0.174 | 0.642 | 0.309 | 0.231 | 0.610 | 0.336 | 83 | 16 |

### 6.3 Changed-file count

Fixed bins of files_changed_pre.

| Group | n | High n | High fraction | AUC | AP | High precision | High recall | High F1 | FP | FN |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 257 | 43 | 0.167 | 0.713 | 0.322 | 0.299 | 0.605 | 0.400 | 61 | 17 |
| 2–3 | 280 | 47 | 0.168 | 0.563 | 0.242 | 0.196 | 0.383 | 0.259 | 74 | 29 |
| 4–10 | 234 | 54 | 0.231 | 0.706 | 0.453 | 0.363 | 0.685 | 0.474 | 65 | 17 |
| >10 | 197 | 48 | 0.244 | 0.584 | 0.349 | 0.263 | 0.646 | 0.373 | 87 | 17 |

### 6.4 Description availability/length

Character length of final description; not proven available at prediction time.

| Group | n | High n | High fraction | AUC | AP | High precision | High recall | High F1 | FP | FN |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| empty | 11 | 1 | 0.091 | 0.100 | 0.100 | 0.000 | 0.000 | 0.000 | 0 | 1 |
| 1–500 | 269 | 40 | 0.149 | 0.689 | 0.305 | 0.351 | 0.325 | 0.338 | 24 | 27 |
| 501–1500 | 345 | 53 | 0.154 | 0.564 | 0.205 | 0.187 | 0.434 | 0.261 | 100 | 30 |
| >1500 | 343 | 98 | 0.286 | 0.628 | 0.418 | 0.318 | 0.776 | 0.451 | 163 | 22 |

### 6.5 Repository characteristic supported by data

Number of PRs in this cohort per repository. This is not repository stars, total activity, size, language or culture; those metadata are absent.

| Group | n | High n | High fraction | AUC | AP | High precision | High recall | High F1 | FP | FN |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 cohort PR | 493 | 102 | 0.207 | 0.626 | 0.334 | 0.276 | 0.520 | 0.361 | 139 | 49 |
| 2–5 cohort PRs | 475 | 90 | 0.189 | 0.694 | 0.341 | 0.285 | 0.656 | 0.397 | 148 | 31 |

### 6.6 Snapshot-window proxy

Pre-review commits below/equal total. Outcome-influenced diagnostic, not a predictor or actual per-commit uncertainty measurement.

| Group | n | High n | High fraction | AUC | AP | High precision | High recall | High F1 | FP | FN |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pre commits < total | 195 | 144 | 0.738 | 0.521 | 0.773 | 0.733 | 0.611 | 0.667 | 32 | 56 |
| pre commits = total | 773 | 48 | 0.062 | 0.598 | 0.120 | 0.086 | 0.500 | 0.147 | 255 | 24 |

### 6.7 Interpretation and limitations

- Copilot recall is 96.2%, but all 88 low-effort Copilot PRs are false positives. Codex recall is 5.6% (1/18). Devin has recall 88.9% and 101 false positives. Within-agent AUC is approximately .522–.629, below overall .655: between-agent prevalence differences likely account for substantial aggregate signal. Identity does not establish a causal effect.
- Positive fractions by line bin are 17.9%,19.3%,24.6%,17.4%, not monotonic. Large PRs can trigger false alerts. 4–10-file PRs perform better than adjacent groups here; agent mix/timing could confound this. RF's extra nonlinear capacity did not improve aggregate rankings.
- Descriptions >1500 characters have more positives and recall, but 163 false positives. Empty descriptions have n=11 and one positive, missed; this is too small for a strong conclusion. The matched description-free comparison is better evidence about feature necessity.
- Multi-PR cohort repositories have higher AUC than singleton repositories but similar AP. No claims about repository scale/popularity/review culture are supported.
- The snapshot proxy has 144/195=73.8% positives when pre commits < total, versus 48/773=6.2% when equal. Churn shrink shows a similar split, 142/192 versus 50/776. This partly follows mechanically from outcome-dependent construction and must not be added as a feature. It underscores timing validity, not a new predictive discovery.
- Per-PR unclear-commit fractions, push times and excluded commit identities are unavailable, so genuine snapshot-uncertainty sensitivity cannot be computed from this CSV. All has_commit_times flags being true does not resolve this.
- LLM code/ratings coverage is zero; no empirical truncation subgroup or enhancement result exists. A byte-prefix utility alone does not prove patch coverage or semantic sufficiency.

### 6.8 Representative errors

Chosen by highest-probability FP / lowest-probability FN, at most one per agent before retaining four each. Deliberately extreme examples, not a statistical sample. Only training metadata/OOF scores inspected; no raw code/review content was fetched. Links identify source records, not external verification.

| Error | PR | Agent | Observed actions | OOF p(high) | Fold threshold | Pre lines/files | Final description chars | Pre/total commits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FP | [2905555955](https://github.com/Osly-AI/PocketManus/pull/3) | Devin | 0 | 0.908 | 0.550 | 38705/300 | 1131 | 1/1 |
| FP | [4055770055](https://github.com/github/gh-aw/pull/20469) | Copilot | 0 | 0.872 | 0.468 | 577/7 | 27907 | 2/2 |
| FP | [3692382797](https://github.com/BerriAI/litellm/pull/17450) | Cursor | 1 | 0.783 | 0.550 | 2521/285 | 2606 | 1/2 |
| FP | [3820390380](https://github.com/Colin-XKL/FeedCraft/pull/463) | Google_Jules | 1 | 0.750 | 0.468 | 74/6 | 6235 | 2/2 |
| FN | [4038565859](https://github.com/openai/codex/pull/13857) | OpenAI_Codex | 4 | 0.022 | 0.468 | 616/9 | 0 | 3/4 |
| FN | [3237619354](https://github.com/getsentry/sentry-docs/pull/14392) | Cursor | 13 | 0.134 | 0.468 | 689/7 | 75 | 2/9 |
| FN | [3814169421](https://github.com/firebase/firebase-ios-sdk/pull/15718) | Google_Jules | 4 | 0.304 | 0.550 | 1/1 | 216 | 1/1 |
| FN | [3778660491](https://github.com/vercel/ai/pull/11506) | Claude_Code | 2 | 0.331 | 0.474 | 108/2 | 1361 | 3/4 |

**Hypotheses:** a 38,705-line/300-file Devin PR and a Copilot PR with a 27,907-character final description receive high scores but zero actions. Scale/agent signals can overstate observed attention. An empty-description Codex PR with four actions and a short-description Cursor PR with 13 receive low scores; a one-line Jules PR attracts four actions. Review activity may depend on context beyond churn/description length. These examples do not establish correctness, difficulty, time spent, or why humans responded.

## 7. Methodological risks

| Risk | Evidence/impact | Certainty/limitation |
| --- | --- | --- |
| Outcome-dependent windows | Original cell 28 retains all commits for quiet PRs but inferred pre-human commits for active PRs. Consequences of attention may enter available features. | Confirmed construction; amount of performance distortion unmeasured. |
| Final description | Final body exactly reproduces length; no historical edit timestamps. | Availability limitation confirmed; actual edited-after-review count unknown. |
| Selection/exclusion | Original cell 45/PDF report 61 exclusions including 49 positives; initial 281 positives reduced to 232. Agent-balanced sampling differs from population. | Saved/documented counts, not re-derived from absent 1,200-row cohort; extrapolation unsupported. |
| Target construct | General comments/reviews/inline notes equally weighted; review plus its inline comments can count multiple times; author instructions included. | Action arithmetic verified, not actual reviewer minutes/complexity/defect burden. |
| Bots and collection completeness | user_type excludes labeled bots but automation under user accounts can remain. Commit presence does not prove full review/comment collection. | Raw events unavailable locally; zero attention can also reflect missing capture. |
| Class imbalance/weighting | 192 positives; balanced objective and high mean scores produce many false alerts. | Calibration/threshold tradeoffs verified; raw accuracy is inadequate. |
| Observation dependence | Multiple PRs share repos and CV training sets overlap. | Grouped separation helps; conditional CIs omit refitting/training dependence. |
| Context and learner capacity | Only agent/churn/commits/final length; omitted task/project/reviewer context. | Possible limitation; RF has no measured advantage and complexity is not automatically warranted. |
| Optional branch | No genuine ratings, provider or approved inputs; code-only utility lacks original request. | Cannot claim score compliance, rating validity or enhancement effect. |
| Fresh clone/portability | Models and fetched inputs ignored; companion ignore/local excludes differ from primary ignore. | Cached local replay verified; offline fresh clone and cross-platform install unverified. |
| Run traceability | v4 guidance with v5 results; no immutable notebook/model hash run binding; validator independently picks artifacts. | Present numerical equality verified by replay; documentation/tooling should bind run IDs. |
| Prospective/causal claims | Future observed activity target; same prediction-time features not established; no intervention. | No validated PR-creation, defect-prediction, time-saving or causal claims. |

Closed PRs are observed at collection, not guaranteed never to receive later comments. Complete numeric feature columns do not establish complete historical code/text. The original statement that high commit coverage suggests high comment coverage is an inference, not a collection-quality validation.

## 8. LLM research objective: prepared infrastructure versus experiments

| Component | Actual status | Consequence |
| --- | --- | --- |
| Title/body cache | All 1,139 PRs, hashed, final versions quarantined | Not approved historical intent inputs. |
| Commit metadata | 4,651 rows / 4,622 unique PR–SHA pairs; cached author/committer names have no dates | No first-visible code revision or patch reconstruction. |
| Approved reviewer inputs | Zero; manifest missing list covers cohort | Blocked input provenance. |
| Prompt | reviewer-v1; explicit 1–5 directions, instruction isolation | Rubric prepared, no observed provider compliance. |
| Cache schema/checks | PR ID/input hash/model/prompt key, integer ranges, provenance and duplicate checks | Real generation-to-cache/joins not exercised. |
| Truncation | 24,000-byte UTF-8 prefix, full/payload hashes and byte coverage | Bytes are not model tokens; no real coverage study. |
| Original request context | Prompt allows unavailable/null alignment; helper accepts code only; complete cache rejects null | Integrate approved request/title/body or predeclare missing-aspect handling. |
| Provider/retries/resume | Unconfigured; generation deliberately disabled | Permitted deferral at checkpoint; no API path operational. |
| Matched baseline/single/all-rating loops | Implemented with same complete-case rows and supplied folds | Not performed genuine comparisons. |
| RQ1: ratings improve binary prediction | Unanswered | Structural performance cannot answer this. |
| RQ2: which rating helps | Unanswered | No executed rating ablations. |

No generated payloads exist to prove exclusion of human feedback/post-outcome data in practice. The prompt/validator establish intent, not empirical compliance. Future real request payloads, approved snapshot provenance, input hashes and cache records must be inspected. No synthetic ratings were used as experiments. Manual ratings are optional for this checkpoint; blinded rubric validation could strengthen the full study.

## 9. Prioritized improvements

No fixes were implemented by this audit. Expected benefits below are qualitative unless already measured. Every comparison should use identical eligible rows/folds and keep the held-out set closed. P0 concerns validity and traceability before stronger claims, P1 justified experiments, P2 extensions.

### 9.1 Correctness/validity fixes

| Observed issue/evidence | Proposed improvement | Why it may help | Expected benefit | Effort/dependencies | Validation method | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| Outcome-window dependence; no approved snapshot | Choose one PR-visible prediction point; recover head/base/push and historical intent provenance or explicitly narrow scope | Separates inputs from future response | More defensible validity; metric direction unknown | High; historical revision/text access | Audit timestamps and membership; matched-cohort sensitivity; explicit unavailable rows | P0 |
| Final text leakage; desc-free capture comparable | Remove final description from prospective primary inputs unless history established; retain retrospective sensitivity | Avoids unverifiable future information | Lower leakage risk, no promised performance gain | Low removal/high historical recovery | Freeze primary setting; grouped paired comparisons | P0 |
| 29 duplicate commit keys; metadata/timeline counts differ | Deduplicate exact PR–SHA keys and reconcile patch/timeline membership | Prevents multiplied joins and wrong snapshots | Correct input integrity; baseline currently unaffected | Low–medium; timeline/details membership | Unique-key assertions, mismatch report and examples | P0 |
| Raw scores .468 mean vs .198 prevalence | Label scores uncalibrated and separate saved threshold diagnostics from independent evaluation | Avoids overstating absolute risk | Interpretation correctness | Low; later calibration separate | Reliability/proper scores on outer validation | P0 |
| Stale README/run pointers and independent artifact selection | Immutable run manifest binding data/code/config/model/OOF/execution hashes; explicit run selection and portable cache/ignore docs | Makes evidence reliably reproducible | Traceability, not predictive gain | Low–medium; runner/docs changes | Fresh-copy replay and deliberate mismatch rejection | P0 |

### 9.2 Prediction and decision-quality experiments

| Observed issue/evidence | Proposed improvement | Why it may help | Expected benefit | Effort/dependencies | Validation method | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| F1 threshold flags 52.8%, nested 41.2%; budget metric is 20% | Predeclare reviewer capacity/costs; compare precision/capture/lift at fixed budgets; training-only threshold policy | Aligns errors with actual workload | Potential utility gain; accuracy not guaranteed | Low; decision objective | Outer grouped cost/capacity evaluation; report both error types and queue size | P1 |
| Brier/log loss worse than dummy | Compare unweighted LR and sigmoid calibration inside grouped inner CV; isotonic only if sample supports | Separates class weighting, discrimination and risk estimation | Possible calibration gain; ranking may not improve | Medium; nested grouped calibration | Outer Brier/log loss/bins and ranking versus dummy, no same-label calibration/evaluation | P1 |
| Fixed settings; RF no gain; 192 positives | Small training-only LR C/weight and RF leaf/depth grid; nested search evaluation | Can control under/overfitting without excessive capacity | Uncertain modest gain | Medium; bounded search and chosen primary metric | Same outer folds/rows, inner-only search, paired uncertainty | P1 |
| Instruction/comments mixed; exclusions disproportionately positive | Keep primary binary >=2; raw-event sensitivity excluding author/instruction/bot-like actions and auditing exclusions | Tests proxy validity and tool-interaction signal | Better scientific interpretation; direction unknown | Medium–high; raw events and excluded cohort | Separate derived binary sensitivity targets; no regression/categories; grouped comparisons | P1 |
| RQ1/RQ2 still unanswered | After valid inputs, training-only prompt pilot; freeze provider/model/rubric/token policy; real cache and each/all-rating comparisons | Directly tests proposed semantic information | Research answer, including possible no benefit | High; approved inputs and separately authorized provider/budget or cache | Payload leakage audit; exact joins; matched rows/folds; ablations and paired CIs | P1 |
| Weak within-agent discrimination; sparse context | Add a few genuinely observable repository/code-context features with timing provenance | Could capture task/project context beyond identity | Hypothesized gain | Medium–high; reliable schemas/times | Small predeclared feature sets; grouped CV, agent analysis, no identifier memorization | P1 |

### 9.3 Optional extensions

| Observed issue/evidence | Proposed improvement | Why it may help | Expected benefit | Effort/dependencies | Validation method | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| Few positives in some agents; time shift untested | Independent repositories/later-period cohort or cleaned reserve batch | Tests generalization and population mix | More informative stability estimates | High; new data/group-time controls | Freeze protocol; preserve current test; report cohort shifts | P2 |
| Ratings have no ground truth/stability evidence | Blinded small rubric agreement/repeated-rating study | Tests interpretability and repeatability | Validity evidence, no promised predictive lift | Medium; human effort or separately authorized calls | Ordinal agreement, disagreement analysis; no test-based prompt tuning | P2 |
| Complexity has not helped current baseline | Only consider richer text/code models after valid snapshots and baseline/LLM evidence | Avoids expensive complexity on invalid inputs | Unknown, not first priority | High; compute/data/evaluation budget | Predeclared matched grouped comparison with uncertainty | P2 |

## 10. Ordered remaining work and acceptance criteria

1. **Define setting/population.** One observable snapshot rule; retrospective versus prospective claims explicit; no silent cohort/split changes.
2. **Prepare trustworthy inputs.** Unique PR–SHA keys, timeline/detail reconciliation, net-diff versus churn specification, historical intent/code provenance, per-PR uncertainty and truncation/coverage. Any changed data is a new copy.
3. **Align baseline interpretation and operational policy.** Uncalibrated score labeling, predeclared capacity/cost objective, grouped training-only calibration/threshold evaluation with proper scores and confusion matrices. AUC never represented as percent accuracy.
4. **Bind reproducibility to one run.** Exact source/data/model hashes, run ID and artifact paths; clear guide/cache restoration; fresh-copy replay without modifying originals.
5. **Complete real LLM experiment.** Approved code/request inputs, selected authorized provider/model, frozen rubric/context handling, retries/resumable cache, no-label payload inspection, real score coverage, matched baseline and individual/all-rating ablations. Missing ratings stay missing.
6. **Freeze choices.** Primary metric/hypotheses, bounded tuning, uncertainty plan, model/calibrator/threshold, prompt and snapshot locked before final test.
7. **Final held-out evaluation once authorized.** Same frozen pipeline/ratings/threshold; ranking, both-class classification, calibration, repository uncertainty and agent counts. Preserve OOF/test/inference distinction. If a new scientific setting invalidates the old test population, predeclare a separate evaluation rather than quietly repurposing it.
8. **Finish academic report.** RQ1/RQ2 answered even if negative; methods/results/discussion/conclusion completed, limitations/attribution and reproducible instructions included; no unsupported causal/time-saving claims.

## 11. Verification commands, outcomes and limits

| Check | Operation | Outcome/limitation |
| --- | --- | --- |
| Original preservation | SHA-256 versus before record and git show cccddf1:path | All six originals match. |
| All existing artifacts preserved during audit | Before/after hash of project files excluding .git/.venv | All existing bytes unchanged; only this report added. |
| Dependencies | python -B -m pip check; notebook pinned-version checks | Pass; no fresh install/cross-platform check. |
| Existing validator | python -B validate_checkpoint.py | Pass; reports v4 executed copy with v5 config, so extra run binding needed. |
| Source/derived/OOF checks | Independent pandas calculations across five versions | Labels, order, unique IDs, blank test fields, grouped folds pass. Commit duplicate warning recorded. |
| Saved model/inference | Trusted local joblib load; feature/scaler check; temp helper calls | Pass; training-only scaler means; both labels returned; missing/negative inputs rejected. |
| Metrics | All six saved OOF vectors and all 30 fold rows | Saved ranking values match; classification/calibration tables independently computed. |
| Uncertainty | 2,000 paired repository resamples, seed42 | Conditional percentile intervals; no refits or test access. |
| Temporary clean kernel | Full copied notebook, cached inputs, API/test false, retrieval false | Pass in 4.47s; resulting OOF table exactly equals saved v5. |
| Original notebook execution | Not done | Prohibited; JSON inspection only. |
| Real LLM path | Not done | No real cache/provider/approved inputs; do not mark enhancement passed. |
| Raw-event/full-patch retrieval | Not replayed | Historical snapshot unavailable; arithmetic does not prove collection completeness. |
| Held-out performance | Not computed | Intentionally deferred; not a passed performance check. |

An initial temporary harness failed with NoSuchKernel(audit) before project code ran; an explicit temporary AsyncKernelManager resolved the audit harness. No project code was patched. The successful harness copied files/caches, redirected all notebook outputs to the temporary ROOT, disabled external retrieval/API/test evaluation, and appended temporary inference/evidence checks only. The original runner was not executed in the live project because it would append results.

Notebook replay took 4.47 seconds; bootstrap analysis approximately 18.8 seconds in the existing environment. No GPU was needed. These timings do not estimate fresh downloads, other platforms, full raw-table reconstruction or LLM runtime.

### 11.1 Read-only checks from the project root

~~~bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B -m pip check
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B validate_checkpoint.py
git status --short --branch
git show cccddf1:notebook.ipynb | shasum -a 256
git show cccddf1:Data/dataset.csv | shasum -a 256
shasum -a 256 notebook.ipynb Data/dataset.csv
~~~

Artifact selection for this audit was explicit config_v5.json, not modification time alone.

### 11.2 Temporary clean-kernel reproduction

Equivalent to the successful audit harness; uses existing dependencies/cache and writes only under an OS temporary directory. It does not invoke the live runner, execute the original notebook or inspect test performance.

~~~bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B - <<'PYTHON'
from pathlib import Path
import json, shutil, sys, tempfile, time
import nbformat
from nbclient import NotebookClient
from jupyter_client import AsyncKernelManager
from jupyter_client.kernelspec import KernelSpecManager

root = Path.cwd().resolve()
tmp = Path(tempfile.mkdtemp(prefix="ai-pr-review-verification-"))
copy = tmp / "project"
shutil.copytree(root, copy, ignore=shutil.ignore_patterns(
    ".git", ".venv", "__pycache__", ".ipynb_checkpoints"))
nb = nbformat.read(copy / "review_effort_modeling.ipynb", as_version=4)
for cell in nb.cells:
    if cell.cell_type == "code":
        cell.source = cell.source.replace(
            "RETRIEVE_PUBLIC_INPUTS = True", "RETRIEVE_PUBLIC_INPUTS = False")
        cell.source = cell.source.replace(
            "FINAL_TEST_EVALUATION = True", "FINAL_TEST_EVALUATION = False")
        cell.source = cell.source.replace(
            "GENERATE_LLM_RATINGS = True", "GENERATE_LLM_RATINGS = False")
nb.cells.append(nbformat.v4.new_code_cell(
    "assert FINAL_TEST_EVALUATION is False\n"
    "assert GENERATE_LLM_RATINGS is False and RATINGS_CACHE is None\n"))
kdir = tmp / "kernels" / "audit"
kdir.mkdir(parents=True)
(kdir / "kernel.json").write_text(json.dumps({
    "argv": [sys.executable, "-B", "-m", "ipykernel_launcher",
             "-f", "{connection_file}"],
    "display_name": "Temporary audit", "language": "python"}))
ksm = KernelSpecManager(kernel_dirs=[str(kdir.parent)])
km = AsyncKernelManager(kernel_name="audit", kernel_spec_manager=ksm)
client = NotebookClient(nb, km=km, timeout=180,
    resources={"metadata": {"path": str(copy)}})
start = time.perf_counter()
client.execute(cleanup_kc=True)
nbformat.write(nb, tmp / "verified_execution.ipynb")
print("Temporary outputs:", tmp)
print("Elapsed seconds:", time.perf_counter() - start)
PYTHON
~~~

A fresh environment installation was not performed in this audit. The guide's setup is Python 3.13, then python3 -m venv .venv and .venv/bin/python -m pip install -r requirements.txt; do this in a new copy to preserve the checkout. The lock has 125 package lines including platform-oriented packages. A smaller top-level list plus tested platform locks could improve maintenance; none was edited here.

### 11.3 Exact independent metric reproduction

The following reproduces both-class classification, pooled ranking, calibration losses/bins and nested-threshold labels using saved training OOF only. AP is average_precision_score. The always-low comparator is included; probabilities for it are not interpreted.

~~~bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B - <<'PYTHON'
import json, math
import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score, balanced_accuracy_score,
    precision_recall_fscore_support, f1_score, confusion_matrix,
    roc_auc_score, average_precision_score, brier_score_loss, log_loss)

cfg = json.load(open("results/config_v5.json"))
a = cfg["artifact_paths"]
train = pd.read_csv("Data/dataset.csv").query("split == 'train'")
oof = pd.read_csv(a["results/oof_predictions.csv"])
assert oof.pr_id.is_unique and oof.pr_id.tolist() == train.pr_id.tolist()
y = oof.high_review.astype(int).to_numpy()
ids = oof.pr_id.to_numpy()
def classification(pred):
    return {
        "accuracy": accuracy_score(y, pred),
        "balanced_accuracy": balanced_accuracy_score(y, pred),
        "low_high_precision_recall_f1_support":
            [v.tolist() for v in precision_recall_fscore_support(
                y, pred, labels=[0,1], zero_division=0)],
        "macro_f1": f1_score(y, pred, average="macro", zero_division=0),
        "weighted_f1": f1_score(y, pred, average="weighted", zero_division=0),
        "matrix_actual_rows_predicted_columns_low_high":
            confusion_matrix(y, pred, labels=[0,1]).tolist()}
for col in oof.columns:
    if col.endswith("_probability_high_effort"):
        p = oof[col].to_numpy()
        order = np.lexsort((ids, -p))
        k = math.ceil(.2*len(y))
        print(col, classification(p >= .5), {
            "roc_auc": roc_auc_score(y,p),
            "average_precision": average_precision_score(y,p),
            "top20_capture": y[order[:k]].sum()/y.sum(),
            "brier": brier_score_loss(y,p),
            "log_loss": log_loss(y,p,labels=[0,1])})
        bins = np.minimum((p*10).astype(int),9)
        for b in np.unique(bins):
            m = bins == b
            print("bin", int(b), "n", int(m.sum()),
                  "mean_p", p[m].mean(), "observed", y[m].mean())
print("always_low", classification(np.zeros(len(y), dtype=int)))
p = oof.structural_logistic_probability_high_effort.to_numpy()
print("saved_threshold", cfg["threshold"],
      classification(p >= cfg["threshold"]))
thresholds = pd.read_csv(a["results/fold_thresholds.csv"]).set_index(
    "fold").inner_oof_threshold
print("nested_threshold",
      classification(p >= oof.fold.map(thresholds).to_numpy()))
PYTHON
~~~

Repository-bootstrap reproduction uses these same fixed OOF pairs: group row indices by repo_url sorted ascending; rng=np.random.default_rng(42); repeat 2,000 times, draw 654 group indices uniformly with replacement, concatenate all rows (including duplicates), use the same resample for every model, recompute AUC/AP/capture/Brier and paired structural-minus-agent differences, retain fixed threshold labels, then take empirical .025/.975 quantiles. No fitting or threshold selection takes place inside this descriptive bootstrap. Analysis scripts and intermediate outputs remained temporary; all numerical results needed for review are in this report.

## 12. Criteria for full project completion

Full completion requires: an explicit defensible prediction setting/population and target; provenance-bound inputs; frozen reproducible baseline and operating objective; real LLM ratings with coverage/failure reporting; same-row/same-fold baseline versus each/all ratings with uncertainty and leakage checks; actual answers to RQ1/RQ2 even if negative; frozen final held-out evaluation; and completed methods/results/discussion/conclusion with attribution, calibration/generalization limitations and runnable instructions.

**Next concrete action:** audit a small training-only pilot for a common PR-visible code and original-intent snapshot, recording revision/head/base/push/text provenance. If this cannot be established, narrow the scientific claim to retrospective prediction before spending money on LLM scoring. Retain this baseline checkpoint unchanged as the comparison reference.
