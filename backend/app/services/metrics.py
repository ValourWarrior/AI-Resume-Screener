"""
metrics.py — Evaluation metrics for the AI Resume Screener.

Since the screener is a RANKING/SCORING model (not a classifier), we convert
continuous overall_score → binary prediction using a configurable threshold:
    predicted = 1 (shortlisted) if overall_score >= threshold else 0 (rejected)

Ground truth must be provided externally as a dict mapping filename → label (1/0).
"""

from typing import Dict, List, Tuple


# ---------------------------------------------------------------------------
# Core helpers
# ---------------------------------------------------------------------------

def _confusion_matrix(
    y_true: List[int], y_pred: List[int]
) -> Tuple[int, int, int, int]:
    """Return (TP, FP, FN, TN)."""
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    tn = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 0)
    return tp, fp, fn, tn


def compute_metrics(
    ranked_results: List[Dict],
    ground_truth: Dict[str, int],
    threshold: float = 50.0,
) -> Dict:
    """
    Compute Accuracy, Precision, Recall, and F1 Score.

    Parameters
    ----------
    ranked_results : list of dicts
        Output from `rank_resumes()`. Each dict must have keys:
        "filename" and "overall_score" (0-100 scale).
    ground_truth : dict
        Mapping of filename → label (1 = shortlisted, 0 = rejected).
        Only resumes present in both ranked_results AND ground_truth are evaluated.
    threshold : float
        Score cutoff to convert predictions to binary labels. Default = 50.0.

    Returns
    -------
    dict with keys: accuracy, precision, recall, f1, threshold,
                    confusion_matrix, evaluated_count, per_resume
    """
    y_true: List[int] = []
    y_pred: List[int] = []
    per_resume = []

    for res in ranked_results:
        fname = res["filename"]
        if fname not in ground_truth:
            continue  # skip resumes without a ground-truth label

        true_label = int(ground_truth[fname])
        pred_label = 1 if res["overall_score"] >= threshold else 0

        y_true.append(true_label)
        y_pred.append(pred_label)
        per_resume.append({
            "filename": fname,
            "overall_score": res["overall_score"],
            "rank": res.get("rank"),
            "predicted": pred_label,
            "actual": true_label,
            "correct": pred_label == true_label,
        })

    if not y_true:
        return {
            "error": "No matching resumes found between results and ground_truth.",
            "evaluated_count": 0,
        }

    tp, fp, fn, tn = _confusion_matrix(y_true, y_pred)
    n = len(y_true)

    accuracy  = (tp + tn) / n if n > 0 else 0.0
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall    = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1        = (
        2 * precision * recall / (precision + recall)
        if (precision + recall) > 0 else 0.0
    )

    return {
        "threshold": threshold,
        "evaluated_count": n,
        "accuracy":  round(accuracy,  4),
        "precision": round(precision, 4),
        "recall":    round(recall,    4),
        "f1_score":  round(f1,        4),
        "confusion_matrix": {"TP": tp, "FP": fp, "FN": fn, "TN": tn},
        "per_resume": per_resume,
    }


# ---------------------------------------------------------------------------
# Threshold optimisation
# ---------------------------------------------------------------------------

def find_best_threshold(
    ranked_results: List[Dict],
    ground_truth: Dict[str, int],
    optimize_for: str = "f1",          # "f1" | "accuracy" | "precision" | "recall"
    step: float = 0.5,                 # grid resolution between score breakpoints
) -> Dict:
    """
    Sweep every candidate threshold and return the one that maximises
    the chosen metric (default: F1).

    Strategy
    --------
    Candidate thresholds = unique ``overall_score`` values from the
    ranked results  ∪  a uniform grid from 0 to 100 with ``step`` spacing.
    Evaluating at every unique score boundary guarantees we never miss a
    transition point regardless of how the scores are distributed.

    Tie-breaking order
    ------------------
    1. Highest value of ``optimize_for`` metric
    2. Highest accuracy (when optimising for something else)
    3. Lowest threshold (prefer being more selective only when equal)

    Parameters
    ----------
    ranked_results : list[dict]
        Output from ``rank_resumes()``.
    ground_truth : dict[str, int]
        filename → 1 / 0  labels.
    optimize_for : str
        Metric key to maximise. One of "f1", "accuracy", "precision", "recall".
    step : float
        Grid spacing for the uniform sweep (default 0.5 points).

    Returns
    -------
    dict with:
        best_threshold, best_metrics, all_thresholds (full sweep curve)
    """
    valid_metrics = {"f1", "accuracy", "precision", "recall"}
    if optimize_for not in valid_metrics:
        return {"error": f"optimize_for must be one of {sorted(valid_metrics)}."}

    # --- collect candidate thresholds ---
    scores = [
        r["overall_score"]
        for r in ranked_results
        if r.get("filename") in ground_truth
    ]
    if not scores:
        return {"error": "No matching resumes found between results and ground_truth."}

    # unique score values  (boundaries where predictions flip)
    # shift each score down by a tiny epsilon so the breakpoint sits just
    # below the actual score — this captures "score == threshold" correctly.
    score_candidates = set()
    for s in scores:
        score_candidates.add(round(max(0.0, s - 0.01), 4))
        score_candidates.add(round(s, 4))

    # uniform grid
    t = 0.0
    while t <= 100.0:
        score_candidates.add(round(t, 4))
        t = round(t + step, 4)

    # --- sweep ---
    metric_key_map = {
        "f1":        "f1_score",
        "accuracy":  "accuracy",
        "precision": "precision",
        "recall":    "recall",
    }
    key = metric_key_map[optimize_for]

    sweep_results: List[Dict] = []

    for thresh in sorted(score_candidates):
        m = compute_metrics(ranked_results, ground_truth, threshold=thresh)
        if "error" in m:
            continue
        sweep_results.append({
            "threshold":  thresh,
            "f1_score":   m["f1_score"],
            "accuracy":   m["accuracy"],
            "precision":  m["precision"],
            "recall":     m["recall"],
            "confusion_matrix": m["confusion_matrix"],
        })

    if not sweep_results:
        return {"error": "Could not evaluate any threshold."}

    # --- pick best ---
    best = max(
        sweep_results,
        key=lambda r: (r[key], r["accuracy"], -r["threshold"]),
    )

    best_full = compute_metrics(
        ranked_results, ground_truth, threshold=best["threshold"]
    )

    return {
        "optimized_for":  optimize_for,
        "best_threshold": best["threshold"],
        "best_metrics": {
            "accuracy":  best_full["accuracy"],
            "precision": best_full["precision"],
            "recall":    best_full["recall"],
            "f1_score":  best_full["f1_score"],
            "confusion_matrix": best_full["confusion_matrix"],
        },
        "per_resume":     best_full["per_resume"],
        "evaluated_count": best_full["evaluated_count"],
        "sweep_curve":    sweep_results,   # full curve — useful for plotting
    }
