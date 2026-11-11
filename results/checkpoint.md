# Working implementation checkpoint

- Binary retrospective structural baseline executed; original cohort and splits preserved.
- 968 training PRs, 171 held-out PRs; held-out performance evaluated: False.
- Fixed structural logistic checkpoint; deployment threshold: 0.441618, selected from training OOF only.
- Main CV wall time: 2.04 seconds; notebook elapsed through summary: 82.10 seconds.
- LLM: Skipped: no configured real ratings cache; no approved common snapshots. No enhanced experiment performed.
- Snapshot: common observable PR code snapshot NOT recovered reliably.
- All original source hashes unchanged. No rows filtered and no original columns modified in copies.
- Predictions: training OOF only; all four held-out prediction fields blank while final evaluation is disabled.
- Numeric log1p, scaling, and imputation are fold-fitted. No observed human actions enter predictors.
- Supplied size windows depend on human activity; final-description length may leak edits. Description-free comparisons do not fix the code-window limitation.
- OOF ranking metrics are development estimates. Threshold-optimized diagnostic F1 is optimistic; a separate nested cross-fitted-threshold report is supplied.
- Class-weighted probabilities are not calibrated. No claims of PR-creation validity or LLM improvement.

## Pooled training OOF ranking metrics
                  model  roc_auc  average_precision  top20_capture  top20_n
                  dummy 0.471482           0.188007       0.156250      194
             agent_only 0.622664           0.287192       0.328125      194
    structural_logistic 0.654814           0.330491       0.348958      194
      structural_forest 0.630692           0.323534       0.338542      194
no_description_logistic 0.638128           0.321924       0.364583      194
  no_description_forest 0.611462           0.309405       0.338542      194

## Continue
1. Resolve common observable PR revision provenance before prospective or LLM-enhanced claims.
2. Configure a real reviewer provider/model, approved input cache, and explicit budget separately; no generation is configured here.
3. Freeze experiments before deliberately enabling the held-out test evaluation.

See Data/manifest.json for remote schemas, coverage, and exact failed requests; results/config.json for settings and artifact paths.
