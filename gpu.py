"""Batched PyTorch companion. Try python gpu.py --device auto --check."""
import argparse
import json
import math
import time

import numpy as np
import torch

import solution as ref

DTYPE = torch.float64


def device_for(name):
    if name == "auto":
        name = "cuda" if torch.cuda.is_available() else "cpu"
    if name == "cpu":
        return torch.device("cpu")
    if name == "cuda":
        name = "cuda:0"
    if not (name.startswith("cuda:") and name[5:].isdigit()):
        raise ValueError("choose auto, cpu, cuda, or cuda:N")
    if not torch.cuda.is_available():
        raise ValueError("CUDA requested but unavailable. Check the driver and PyTorch wheel or select --device cpu.")
    i = int(name[5:])
    if i >= torch.cuda.device_count():
        raise ValueError(f"CUDA device {i} is outside the visible device list")
    return torch.device("cuda", i)


def check_result(result, expected, path="result"):
    """Recurse over the entire NumPy output. Reject missing fields and nonfinite values."""
    if isinstance(expected, dict):
        if not isinstance(result, dict) or result.keys() != expected.keys():
            raise AssertionError(f"field mismatch at {path}")
        return max((check_result(result[k], v, f"{path}.{k}") for k, v in expected.items()), default=0.)
    if isinstance(expected, (list, tuple)):
        if not isinstance(result, (list, tuple)) or len(result) != len(expected):
            raise AssertionError(f"length mismatch at {path}")
        return max((check_result(a, b, f"{path}[{i}]")
                    for i, (a, b) in enumerate(zip(result, expected))), default=0.)
    if isinstance(expected, (float, np.floating)):
        if not math.isfinite(result) or not math.isclose(result, expected, rel_tol=RTOL, abs_tol=ATOL):
            raise AssertionError(f"{path}: torch={result} numpy={expected}")
        return abs(result-expected)
    if result != expected:
        raise AssertionError(f"{path}: torch={result} numpy={expected}")
    return 0.


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", default="auto", help="auto, cpu, cuda or cuda:N")
    parser.add_argument("--batch-size", type=int, default=256, help=BATCH_HELP)
    parser.add_argument("--check", action="store_true", help="also run the independent NumPy experiment")
    args = parser.parse_args()
    if args.batch_size < 1:
        parser.error("--batch-size must be positive")
    try:
        device = device_for(args.device)
    except ValueError as exc:
        parser.error(str(exc))
    torch.set_num_threads(1)
    rows = ref.load()
    cuda = device.type == "cuda"
    if cuda:
        torch.cuda.reset_peak_memory_stats(device)
        torch.cuda.synchronize(device)
    start = time.perf_counter()
    with torch.no_grad():
        result = run(rows, device, args.batch_size)
    if cuda:
        torch.cuda.synchronize(device)
    report = dict(device=str(device), gpu=torch.cuda.get_device_name(device) if cuda else None,
                  torch_version=str(torch.__version__), cuda_build=torch.version.cuda,
                  batch_size=args.batch_size, batch_unit=BATCH_HELP, dtype=str(DTYPE),
                  rows=len(rows), elapsed_seconds=time.perf_counter()-start,
                  peak_allocated_bytes=torch.cuda.max_memory_allocated(device) if cuda else None)
    if args.check:
        error = check_result(result, ref.run(rows.copy()))
        report["check"] = dict(reference="solution.run", passed=True,
                               max_abs_error=error, rtol=RTOL, atol=ATOL)
    print(json.dumps(dict(runtime=report, result=result), ensure_ascii=False, allow_nan=False, indent=2))



RTOL, ATOL = 1e-8, 1e-10
BATCH_HELP = "test states per editing chunk"


def fit(train):
    h, b = train[:, 3:], train[:, 2]
    center = h.mean(0)
    _, _, vt = torch.linalg.svd(h-center, full_matrices=False)
    V = vt[:2].T
    u = (h-center) @ V
    scale = u.std(0, correction=0)
    if (scale <= 0).any().item():
        raise ValueError("constant principal component")
    design = torch.cat([u/scale, torch.ones_like(b[:, None])], dim=1)
    w = torch.linalg.lstsq(design, torch.logit(b, eps=1.e-4)[:, None]).solution[:, 0]
    if w[:-1].square().sum().item() < 1.e-16:
        raise ValueError("zero probe")
    return center, V, scale, w


def arms(test, probe):
    c, V, scale, w = probe
    h, b = test[:, 3:], test[:, 2]
    z = ((h-c) @ V) / scale
    beta = w[:-1]
    eta = z @ beta + w[-1]
    def decode(v):
        return (v * scale) @ V.T + c
    def set_bias(target):
        delta = (torch.logit(target, eps=1.e-4) - eta) / beta.square().sum()
        return decode(z + delta[:, None]*beta)
    rec = decode(z)
    residual = h-rec
    same, flip = set_bias(b), set_bias(1.-b)
    return torch.stack((h, rec, same, flip, same+residual, flip+residual))


def run(rows, device, batch):
    x = torch.as_tensor(rows, dtype=DTYPE, device=device)
    train, test = x[x[:, 1] == 0], x[x[:, 1] == 1]
    probe = fit(train)
    c, V, scale, w = probe
    b = test[:, 2]
    h = torch.cat([arms(piece, probe) for piece in test.split(batch)], dim=1)
    z = ((h-c) @ V) / scale
    y = torch.sigmoid(.75*h[:, :, 0]+4.*h[:, :, 2])
    centered = b-b.mean()
    slope = ((y-y.mean(1, keepdim=True)) @ centered) / centered.square().sum()
    shift = (y-y[:1]).abs().mean(1)
    goal = torch.stack((b, b, b, 1.-b, b, 1.-b))
    err = ((z @ w[:-1])+w[-1]-torch.logit(goal, eps=1.e-4)).abs().amax(1)
    names = ("raw", "pca", "same", "flip", "same_plus_residual", "flip_plus_residual")
    stats = torch.stack([slope, shift, err], dim=1).tolist()
    result = {key: dict(slope=s, mean_absolute_shift=d, max_logit_error=e)
              for key, (s, d, e) in zip(names, stats)}
    # Read the independent published coefficient table, without model inference.
    result["published_slopes"] = ref.paper_check()
    return result


if __name__ == "__main__":
    main()
