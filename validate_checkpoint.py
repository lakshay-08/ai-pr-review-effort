"""Read-only artifact checks for the local retrospective modeling checkpoint."""
from pathlib import Path
import hashlib
import json
import nbformat
import numpy as np
import pandas as pd
import joblib

ROOT = Path(__file__).resolve().parent
expected = json.loads((ROOT / "source_hashes_before.json").read_text())["sha256"]
for name, digest in expected.items():
    assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
source = pd.read_csv(ROOT / "Data/dataset.csv", dtype=str, keep_default_na=False)
configs = sorted((ROOT / "results").glob("config*.json"), key=lambda p: p.stat().st_mtime_ns)
assert configs, "Execute run_modeling.py first"
config = json.loads(configs[-1].read_text())
artifacts = config["artifact_paths"]
assert config["final_test_evaluation"] is False and config["generate_llm_ratings"] is False
copy = pd.read_csv(ROOT / artifacts["Data/derived/dataset_modeling.csv"], dtype=str, keep_default_na=False)
assert copy.equals(source)
predictions = pd.read_csv(ROOT / artifacts["results/dataset_with_predictions.csv"], dtype=str, keep_default_na=False)
fields = ["predicted_review_effort", "probability_high_effort", "prediction_threshold", "prediction_source"]
assert predictions.columns.tolist() == source.columns.tolist() + fields
assert predictions[source.columns].equals(source)
test_mask = source["split"].eq("test")
assert predictions.loc[test_mask, fields].eq("").all().all()
assert predictions.loc[~test_mask, "prediction_source"].eq("out-of-fold").all()
assert predictions.loc[~test_mask, "predicted_review_effort"].isin(["low effort", "high effort"]).all()
probabilities = predictions.loc[~test_mask, "probability_high_effort"].astype(float)
assert probabilities.between(0, 1).all()
assert set(np.where(probabilities >= config["threshold"], "high effort", "low effort") == predictions.loc[~test_mask, "predicted_review_effort"]) == {True}
bundle = joblib.load(ROOT / artifacts["models/structural_logistic.joblib"])
assert bundle["pipeline"].feature_names_in_.tolist() == config["features"]
assert not set(config["features"]) & set(config["forbidden_features"])
metrics = pd.read_csv(ROOT / artifacts["results/cv_metrics.csv"])
assert len(metrics) == 30 and metrics.groupby("model")["fold"].nunique().eq(5).all()
assert metrics[["roc_auc", "average_precision", "top20_capture"]].ge(0).all().all()
assert metrics[["roc_auc", "average_precision", "top20_capture"]].le(1).all().all()
executed = sorted((ROOT / "results").glob("review_effort_modeling_executed*.ipynb"), key=lambda p: p.stat().st_mtime_ns)[-1]
notebook = nbformat.read(executed, as_version=4)
nbformat.validate(notebook)
code = [cell for cell in notebook.cells if cell.cell_type == "code"]
assert [cell.execution_count for cell in code] == list(range(1, len(code)+1))
assert not [output for cell in code for output in cell.outputs if output.output_type == "error"]
# Recent runs with the same single-thread configuration must reproduce exact tabular values.
same_config = [json.loads(p.read_text()) for p in configs if json.loads(p.read_text())["model_hyperparameters"].get("RF_n_jobs") == 1]
if len(same_config) >= 2:
    a, b = same_config[-2:]
    for key in ["results/cv_metrics.csv", "results/oof_predictions.csv"]:
        pd.testing.assert_frame_equal(pd.read_csv(ROOT / a["artifact_paths"][key]), pd.read_csv(ROOT / b["artifact_paths"][key]), check_exact=True)
    print("PASS: exact CV metrics and OOF probabilities reproduced across the last two single-thread runs")
print("PASS: original source hashes, lossless derived copies, blank held-out predictions, binary output contract, model allowlist, grouped-fold metric coverage, and clean executed notebook")
print("Validated:", executed.relative_to(ROOT), configs[-1].relative_to(ROOT))
