"""Separate reconstruction, calibration and reversal in a constructed model."""
from pathlib import Path
import json
import numpy as np

ROOT = Path(__file__).resolve().parent

HEADER = "group,split,bias,h0,h1,h2"


def generate():
    rows = []
    for i, raw in enumerate(np.linspace(-2., 2., 15)):
        bias = 1. / (1. + np.exp(-raw))
        for s in (-1., 1.):
            for t in (-1., 1.):
                # The paired shift in h0 makes the per-row probe imperfect.
                rows.append([i, int(i % 3 == 1), bias, raw + .45*s,
                             1.6*s*t, .18*t])
    return np.array(rows)


def logit(b):
    b = np.clip(b, .0001, .9999)
    return np.log(b / (1. - b))


def fit(h, b):
    """Fit a centered, standardized two-PC linear logit probe on training groups."""
    # TASK 1. Fit on training data only. Put the intercept last in w.
    center = h.mean(0)
    _, _, vt = np.linalg.svd(h - center, full_matrices=False)
    V = vt[:2].T
    u = (h - center) @ V
    scale = u.std(0)
    z = u / scale
    w = np.linalg.lstsq(np.c_[z, np.ones(len(z))], logit(b), rcond=None)[0]
    return center, V, scale, w


def move(z, w, target):
    """Minimum-length update for each row. Target is on the probability scale."""
    # TASK 2. Convert the target to log odds. Guard against a zero normal.
    beta = w[:-1]
    denom = beta @ beta
    if denom < 1.e-16:
        raise ValueError("zero probe")
    residual = logit(target) - (z @ beta + w[-1])
    return z + np.outer(residual / denom, beta)


def arms(h, b, probe):
    """Same rows and fitted coordinates in every arm."""
    # TASK 3. Recover the discarded residual before any edit. Keep both controls.
    c, V, scale, w = probe
    z = ((h - c) @ V) / scale
    reconstruct = lambda x: (x * scale) @ V.T + c
    r = reconstruct(z)
    same, flip = [reconstruct(move(z, w, goal)) for goal in [b, 1. - b]]
    return dict(raw=h, pca=r, same=same, flip=flip,
                same_plus_residual=same + (h-r), flip_plus_residual=flip + (h-r))


def downstream(h):
    return 1. / (1. + np.exp(-(.75*h[:, 0] + 4.*h[:, 2])))


def paper_check():
    """Compare signs in Table 2 of Zhou et al. (EMNLP 2026). No new inference."""
    import csv
    with (ROOT / "table2.csv").open(encoding="utf-8", newline="") as f:
        pairs = list(csv.DictReader(f))
    exceptions = [(int(r["n"]), r["prime"], int(r["layer"])) for r in pairs
                  if float(r["original"]) * float(r["flipped"]) >= 0.]
    return dict(comparisons=len(pairs), exceptions=exceptions)


def run(rows):
    train, test = rows[rows[:,1] == 0], rows[rows[:,1] == 1]
    probe = fit(train[:,3:], train[:,2])
    h, b = test[:,3:], test[:,2]
    edits = arms(h, b, probe)
    c, V, scale, w = probe
    out = {}
    for name, state in edits.items():
        z = ((state - c) @ V) / scale
        y = downstream(state)
        goal = 1. - b if name.startswith("flip") else b
        out[name] = dict(slope=float(np.polyfit(b, y, 1)[0]),
                         mean_absolute_shift=float(np.mean(abs(y - downstream(h)))),
                         max_logit_error=float(np.max(abs(z @ w[:-1] + w[-1] - logit(goal)))))
    out["published_slopes"] = paper_check()
    return out

def load():
    return np.loadtxt(ROOT / "data.csv", delimiter=",", skiprows=1)


if __name__ == "__main__":
    print(json.dumps(run(load()), ensure_ascii=False, indent=2, allow_nan=False))
