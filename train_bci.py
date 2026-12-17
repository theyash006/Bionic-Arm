from pathlib import Path
import joblib
import numpy as np
from mne.decoding import CSP
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import GroupKFold, StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline


def build_model(n_components=4):
    return Pipeline([
        ("csp", CSP(n_components=n_components, reg="ledoit_wolf",
                    log=True, norm_trace=False)),
        ("lda", LinearDiscriminantAnalysis())
    ])


def train_model(X, y, output_path="models/bci_model.joblib",
                groups=None, n_splits=5):
    X = np.asarray(X, dtype=float)
    y = np.asarray(y)

    if X.ndim != 3:
        raise ValueError("X must have shape (trials, channels, samples).")
    if y.ndim != 1 or len(y) != len(X):
        raise ValueError("y must contain one label per trial.")
    if len(np.unique(y)) < 2:
        raise ValueError("At least two classes are required.")

    model = build_model()

    if groups is not None:
        groups = np.asarray(groups)
        if len(groups) != len(y):
            raise ValueError("groups must contain one group per trial.")
        cv = GroupKFold(n_splits=min(n_splits, len(np.unique(groups))))
        scores = cross_val_score(model, X, y, cv=cv, groups=groups)
    else:
        counts = np.unique(y, return_counts=True)[1]
        folds = min(n_splits, int(counts.min()))
        if folds < 2:
            raise ValueError("Need at least two trials per class for CV.")
        cv = StratifiedKFold(n_splits=folds, shuffle=True, random_state=42)
        scores = cross_val_score(model, X, y, cv=cv)

    model.fit(X, y)
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)

    print(f"CV scores: {np.round(scores, 4)}")
    print(f"Mean CV score: {scores.mean():.4f}")
    print(f"Model saved: {path}")
    return model, scores


if __name__ == "__main__":
    raise SystemExit(
        "Load your real, labelled EEG trials and call train_model(X, y). "
        "Do not use fabricated data or report unmeasured accuracy."
    )
